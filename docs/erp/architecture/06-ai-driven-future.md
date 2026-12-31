# 06 AI 駆動開発の将来像 — いまの形と、将来の形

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
  <text x="392" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">事前整理</text>
  <text x="859.5" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">要件定義</text>
  <text x="1012" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">概要設計</text>
  <text x="218" y="64" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">事前整理で作る設計の文書</text>
  <text x="228" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">ERP 製品</text>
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
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="../system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">AI 駆動開発の将来像</text>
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
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="../pre-project-plan.html"><title>事前整理の計画を開く</title>
  <rect x="10" y="317" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="339" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">事前整理の計画</text>
  </a>
  <text x="808" y="219" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">要件定義から先の文書</text>
  <rect x="806" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="815" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">要件定義書</text>
  <rect x="958" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="967" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">概要設計書</text>
  <text x="808" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どちらも 2 月の PJ 開始の後に書く</text>
  <text x="12" y="513" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">PJ 運営</text>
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
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">学習</text>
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

**渡す物**: [知識からデータモデル・アプリ構成を作る](../implementation/02-knowledge-generation.md)。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

---

**目的**: オーナー・PM・開発に入る人が、AI で作る仕組みのいまの形と、将来変わる所をつかむための頁だ。

**背景**: AI で作る仕組みは、案件によらず使う**汎用版のリポジトリ**（[growthnow-harness](https://github.com/SAS-Sasao/growthnow-harness)）にまとめ、案件で分かったことを汎用版へ戻している。本書が表すのは形だけだ。実装の詳細は、[汎用版のリポジトリの文書](https://sas-sasao.github.io/growthnow-harness/)にある。GrowthNow の製品そのもの（2 つの HUB・アプリどうしの連携・検証環境）は、別の頁で扱う。

**伝えること**:

1. いまの形は、3 つの輪が回るソフトウェアファクトリーだ。内の輪が 1 つの機能を作り、中の輪が機能を 1 つずつ main へ入れ、外の輪が工場そのものを良くする（§2）
2. 将来も、輪の形は変わらない。いちばん変わるのは知識の置き場所で、GitHub から AWS の知識ベースへ寄せる案だ（§2・§3.4）
3. 人は、仕様を決め、PR を承認し、例外を判断する（§1.2）

## 全体の見取り図

まず、[2 章の図](#h3)で、いまの形と将来の形を見比べる。ほかの章は、その図の一部を詳しくした物だ。

| 見る所 | 分かること |
|---|---|
| §2 ブループリント（図 A-36・A-38） | いまの形と、将来変わる所 |
| §3 Claude Code に渡す知識（図 A-11・A-37） | 渡す知識の種類と、知識を AWS へ渡す仕組み |
| §4 生成の流れ（図 A-12） | 知識から、案件のデータモデルと構成の案を作る手順 |
| §6 段階 | 作る順と、先に決めること |
| [2 つのブループリントの読み方](09-blueprint-reading.md)（図 A-10・A-24） | GrowthNow 専用の部品を作る流れ（案）と、ラインの素案 |

## 0. 先に結論

冒頭の 3 つのほかに、次の点がある。

1. **品質は知識の形と機械検査で守る。** 判定基準などを検査 V1〜V8 にして PR ごとに走らせ、LLM の判断だけには頼らない（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5）
2. **最初の検証は GrowthNow 自身で行う。** 知識から[データモデル](04-data.md)の仕分けを作り直させ、手で書いた仕分けと比べて、知識の書き漏れを見つける（再現テスト。インプリメント設計「知識からデータモデル・アプリ構成を作る」 §8）
3. **生成の段階 G1・G2 の流れは、GitHub と Claude Code だけで始められる。** 知識の置き場所に AWS を使うのは G3 からだ（§6）
4. **環境のコード化（IaC）と、運用保守の AI との協業は、生成の段階 G1 から入れる案だ**（[環境のコード化と、運用保守の AI との協業](11-env-and-operation.md)）。AWS 側は検証環境ができたときからで、時期は未決だ（確認事項一覧の AR-06-45）。IaC の書き方（N41）と、運用で AI に任せる範囲（N42）も未決だ
5. **先に決めるのは、定義の原本を GitHub に置くか（N7）だ。** ほかに決めることは、§6 の「先に決めること」にある

---

## 1. 何をしたいか

### 1.1 いまの作り方と、目指す作り方

GrowthNow の設計は、人が Claude Code と対話して書いている。汎用版の形を足がかりに、知識を読んだ Claude Code の提案に変える。

| | いまの GrowthNow の設計 | 汎用版の形 | 目指す形 |
|---|---|---|---|
| 入力 | 人の頭の中と、既存のアーキテクチャ文書（アーキテクチャ全体像〜データの置き場所と管理） | 依頼・RFP・議事録から作った要件（番号つき） | **knowledge/ の構造化された知識** + 案件の入力（Issue） |
| データモデル | 人と Claude Code が対話で書く（[エンティティの一覧](14-entity-list.md)） | 設計チームが要件から YAML を作り、ER 図と DDL を出す | Claude Code が台帳の差分として**提案**する |
| 判定の根拠 | 文書の本文に書く | 決定の台帳と、要件から試験までの番号のつながり | 台帳の項目（使うアプリ・処理中か）に書き、**検査が読む** |
| 確かめ方 | L2 の独立レビュー | 機械の検査 + 別の担当のレビュー + PR | 機械検査 V1〜V8 + L2 + 人の承認 |
| 次の案件 | 文書を読み直す | 直した決まりと検査が、同期で届く | **承認済みの知識をそのまま読む** |

全行を判定基準に当てる確認は、人が書くと漏れる（例: 2 つ以上のアプリが関わるのに、理由なく個別にした行。理由の表は[データモデル](04-data.md) §3.2）。目指す形では、個別なのに複数のアプリが処理中に使う行には理由を必須にし、検査 V3 の (b) で止める（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5）。

### 1.2 AI に任せること・任せないこと

AI に任せるのは提案までで、確定は人だ。ラインの素案（[2 つのブループリントの読み方](09-blueprint-reading.md) §2 の図 A-24）には、人へ回す例外以外を、人を通さずに流してマージする案もある（[ソフトウェアファクトリーの検討](10-software-factory.md) §5。範囲は N33）。

次の表の左右の行は対応しない。

| 任せる（提案まで） | 任せない（人が決める） |
|---|---|
| 業務とエンティティの対応づけの候補 | 区分（ゴールデン／個別）の**確定**（データスチュワード） |
| 区分の判定案と根拠（使うアプリ・処理中か） | 未決事項（Q-NN）の決定（台帳の「決める人」） |
| ER 図・DDL の案と、アプリ構成案（どのスキーマに置くか・イベント・API） | main へのマージ、知識の削除 |
| ADR の下書き（採った案・捨てた案） | 顧客の業務データ（値）を読むこと。AI には**読ませない**（§3.3） |
| 検査結果の要約と、未検証事項の列挙 | — |

---

## 2. ブループリント（全体図）— いまの形と将来の形

**図 A-36・図 A-38** いまの形と、将来の形（案）。図の上のボタンで切り替える（ボタンが出ないときと印刷では、2 枚が続けて並ぶ）

<!-- diagram:a-36 -->

<!-- fig-switch: いまの形 | 将来の形 -->

<svg viewBox="0 0 1866 772" class="fit" data-name="16.4" role="img" aria-label="いまの汎用版の形。内の輪は、シナリオの赤、単体の赤、実装の緑、別の担当のレビューと進み、不合格なら指摘を試験にして戻る。中の輪は、機能を 1 つずつ main へ入れる。外の輪は、案件の教訓で汎用版を直し、案件へ同期する。知識は GitHub に置く。人は仕様の確定・承認・例外で、輪の外から関わる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aAL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAL" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M233 92 A155 311.5 0 0 0 233 715 H1633 A155 311.5 0 0 0 1633 92 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="24" stroke-linejoin="round"/>
  <path transform="translate(113.5,205.0) rotate(112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(108.9,590.0) rotate(69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1757.1,590.0) rotate(-69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1752.5,205.0) rotate(-112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <rect x="236" y="36" width="1394" height="106" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="246.0" y="42.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(248.8,44.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="182" y="170" width="1502" height="466" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="192.0" y="176.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.8,178.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M652 300 A85 98.0 0 0 0 652 496 H1418 V398.0 A85 98.0 0 0 0 1333 300 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(760.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <path transform="translate(1000.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <rect x="672" y="346" width="656" height="280" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <path d="M846 406 A84 90.0 0 0 0 846 586 H1150 A84 90.0 0 0 0 1150 406 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="11" stroke-linejoin="round"/>
  <path d="M672 496 H700 M1300 496 H1328" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(930.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1080.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1005.0,586.0) rotate(0)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(776.2,546.0) rotate(58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(1219.8,546.0) rotate(-58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(781.8,438.0) rotate(128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1214.2,438.0) rotate(-128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1334.0,496.0) rotate(0)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1418.0,434.0) rotate(-90)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(600.5,476.0) rotate(41.2497)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(611.2,312.0) rotate(147.791)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1390.7,326.0) rotate(-133.208)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <rect x="1518" y="256" width="158" height="250" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="440" y="660" width="1190" height="108" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <path transform="translate(424.0,715.0) rotate(0)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <g><title>GitHub</title><rect x="450.0" y="666.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(452.8,668.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M328 244 L354 244" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 272 L416 293" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 349 L416 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M478 398 L500 398" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M1210 264 L1210 236 L1597 236 L1597 256" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 536 L416 426" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M672 592 L478 592" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAL)"/>
  <path d="M1518 578 L1505 578 L1505 385 L1492 385" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M930 142 L930 170" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M800 660 L800 636" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M1100 636 L1100 660" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <text x="1762" y="21" text-anchor="end" font-size="13.6" font-weight="400" fill="var(--muted)">GrowthNow の製品そのもの（2 つの HUB・アプリの連携・検証環境）は、この図に入れていない</text>
  <text x="1" y="62" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">外の輪:</text>
  <text x="1" y="85" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">工場を良くする周り</text>
  <text x="272" y="57" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">設備 = 汎用版のリポジトリ</text>
  <text x="516" y="57" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">輪を回す道具を 1 か所で持ち、直し、案件へ配る</text>
  <rect x="244" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(251.0,92.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="368.667" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Skill</text>
  <text x="368.667" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件・設計・実装の手順</text>
  <rect x="475.333" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="481.3" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(484.4,94.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="600" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">担当</text>
  <text x="600" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">役割ごとのエージェント</text>
  <rect x="706.667" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(713.7,92.0)"><circle cx="5.83" cy="10.00" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00 10.00 H19.17 M15.83 10.00 V14.17 M19.17 10.00 V13.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="831.333" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">hooks</text>
  <text x="831.333" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">危ない操作を止める</text>
  <rect x="938" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(945.0,92.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1062.67" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">機械の検査</text>
  <text x="1062.67" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">ID・古さ・見た目・赤と緑</text>
  <rect x="1169.33" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1176.3,92.0)"><path d="M3.33 1.33 H12.67 L17.33 6.00 V18.67 H3.33 Z M12.67 1.33 V6.00 H17.33 M6.33 10.00 H14.33 M6.33 14.00 H14.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1294" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">文書の様式と道具</text>
  <text x="1294" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">原本から文書を書き出す</text>
  <rect x="1400.67" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="1406.7" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1409.7,94.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="1525.33" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">GitHub Actions</text>
  <text x="1525.33" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">起動・検査・公開</text>
  <text x="218" y="192" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">案件のリポジトリ</text>
  <text x="376" y="192" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">案件ごとに 1 つ</text>
  <rect x="196" y="216" width="132" height="210" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="262" y="290.3" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">入るもの</text>
  <text x="262" y="310.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">依頼</text>
  <text x="262" y="328.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">RFP・議事録</text>
  <text x="262" y="347.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件の問いへの</text>
  <text x="262" y="366.1" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">回答</text>
  <rect x="354" y="216" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="241.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">要件</text>
  <text x="416" y="261.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">文書を作る</text>
  <rect x="354" y="293" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="318.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計</text>
  <text x="416" y="338.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の仕様まで</text>
  <rect x="354" y="370" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="395.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">仕様の確定</text>
  <text x="416" y="415.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が確定する</text>
  <rect x="500" y="340" width="146" height="116" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="573" y="375.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">起動・機能を</text>
  <text x="573" y="396.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">1 つ取る</text>
  <text x="573" y="416.4" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人の起動か、</text>
  <text x="573" y="435" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Issue から始まる</text>
  <rect x="1180" y="264" width="150" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="1186.0" y="289.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1189.1,292.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1269" y="297.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">main に入る</text>
  <text x="1269" y="317.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">1 機能ずつ</text>
  <rect x="1344" y="352" width="148" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="382.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人の承認</text>
  <text x="1418" y="402.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">入れてよいかを決める</text>
  <rect x="1344" y="450" width="148" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="483.6" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">PR と自動の検査</text>
  <text x="1418" y="503" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">内の輪の合格の後。</text>
  <text x="1418" y="521.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">証跡を付ける</text>
  <text x="700" y="262" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">中の輪: 1 機能の周り</text>
  <text x="898" y="262" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">機能を 1 つずつ main へ入れる</text>
  <text x="700" y="328" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--text)">次の機能へ</text>
  <text x="686" y="370" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">内の輪: 実装のループ</text>
  <text x="884" y="370" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">合格するまで回す</text>
  <rect x="688" y="460" width="148" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="762" y="493.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">シナリオの赤</text>
  <text x="762" y="513.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">受け入れの試験が先</text>
  <rect x="854" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="925" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">単体の赤</text>
  <text x="925" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">部品の試験も先</text>
  <rect x="1014" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1085" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">実装の緑</text>
  <text x="1085" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験を通すコード</text>
  <rect x="1160" y="460" width="160" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1240" y="492.9" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">別の担当のレビュー</text>
  <text x="1240" y="512.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様・安全・保守性</text>
  <text x="998" y="434" text-anchor="middle" font-size="13.6" font-weight="700" fill="var(--text)">不合格: 指摘を試験にして戻る</text>
  <text x="1597" y="279" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)">出るもの</text>
  <rect x="1526" y="292" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="319.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">動くアプリ</text>
  <text x="1597" y="339.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">画面・API・DB</text>
  <rect x="1526" y="362" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="389.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計書</text>
  <text x="1597" y="409.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Web と Office の形</text>
  <rect x="1526" y="432" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="459.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">証跡</text>
  <text x="1597" y="479.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の結果</text>
  <rect x="196" y="536" width="282" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(203.0,566.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="351" y="563.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 仕様と例外を決める</text>
  <text x="351" y="583.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様の食い違いは、輪を止めて</text>
  <text x="351" y="602.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人に問い、答えを仕様へ戻す</text>
  <text x="424" y="486" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定する</text>
  <text x="575" y="583" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">例外で止めて呼ぶ</text>
  <rect x="1518" y="544" width="158" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1525.0,568.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1611" y="575.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 承認</text>
  <text x="1611" y="595.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">PR を見る</text>
  <rect x="3" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="78" y="391.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">案件へ同期</text>
  <text x="78" y="411.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備を、</text>
  <text x="78" y="430.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">案件へ写す</text>
  <rect x="1713" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1788" y="382.6" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">汎用版を直す</text>
  <text x="1788" y="402.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">教訓から、決まり・</text>
  <text x="1788" y="421.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">検査・Skill を直し、</text>
  <text x="1788" y="439.8" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が取り込む</text>
  <rect x="236" y="676" width="170" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="321" y="712.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">次の案件</text>
  <text x="321" y="732.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備で始める</text>
  <text x="940" y="161" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">輪を回す</text>
  <text x="476" y="682" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">知識の置き場所 = GitHub</text>
  <text x="722" y="682" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">輪が読み、書き戻す</text>
  <rect x="448" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(455.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="605" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">案件の決定と記録</text>
  <text x="605" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">決めたことと、実行の記録</text>
  <rect x="744" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(751.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="901" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">気づき・要望</text>
  <text x="901" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">案件から汎用版へ返す物</text>
  <rect x="1040" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1047.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1197" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">過去の指摘と教訓</text>
  <text x="1197" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">知見集と、方法の台帳</text>
  <rect x="1336" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1343.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1493" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">知見の索引</text>
  <text x="1493" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">集めた知見を引く目次</text>
  <text x="810" y="653" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="1110" y="653" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">記録・気づき・教訓を残す</text>
</svg>

<svg viewBox="0 0 1866 874" class="fit" data-name="16.4" role="img" aria-label="将来の形（案）。いまの形と同じ配置・同じ 3 つの輪のまま、知識の置き場所を AWS の知識ベース（Glue Data Catalog・S3・Aurora）へ寄せる。複数の案件が同じ知識を言葉の意味で探し、結果を返す。渡す前に自動の検査と、人の PR の承認を通す。版と承認は GitHub に残す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aAN" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAN" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="5" width="30" height="20" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <path d="M233 92 A155 311.5 0 0 0 233 715 H1633 A155 311.5 0 0 0 1633 92 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="24" stroke-linejoin="round"/>
  <path transform="translate(113.5,205.0) rotate(112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(108.9,590.0) rotate(69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1757.1,590.0) rotate(-69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1752.5,205.0) rotate(-112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <rect x="236" y="36" width="1394" height="106" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="246.0" y="42.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(248.8,44.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="194" y="158" width="1502" height="466" rx="4" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/>
  <rect x="188" y="164" width="1502" height="466" rx="4" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/>
  <rect x="182" y="170" width="1502" height="466" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="192.0" y="176.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.8,178.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M652 300 A85 98.0 0 0 0 652 496 H1418 V398.0 A85 98.0 0 0 0 1333 300 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(760.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <path transform="translate(1000.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <rect x="672" y="346" width="656" height="280" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <path d="M846 406 A84 90.0 0 0 0 846 586 H1150 A84 90.0 0 0 0 1150 406 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="11" stroke-linejoin="round"/>
  <path d="M672 496 H700 M1300 496 H1328" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(930.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1080.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1005.0,586.0) rotate(0)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(776.2,546.0) rotate(58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(1219.8,546.0) rotate(-58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(781.8,438.0) rotate(128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1214.2,438.0) rotate(-128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1334.0,496.0) rotate(0)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1418.0,434.0) rotate(-90)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(600.5,476.0) rotate(41.2497)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(611.2,312.0) rotate(147.791)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1390.7,326.0) rotate(-133.208)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <rect x="1518" y="256" width="158" height="250" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="440" y="660" width="1190" height="108" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <path transform="translate(424.0,715.0) rotate(0)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <rect x="440" y="660" width="1190" height="108" rx="4" fill="none" stroke="var(--info)" stroke-width="4"/>
  <g><title>AWS</title><rect x="450.0" y="666.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(452.8,668.8) scale(0.36) translate(-0,-0)"><g id="ANi0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="ANi0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="ANi0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="236" y="782" width="1450" height="90" rx="4" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/>
  <g><title>GitHub</title><rect x="246.0" y="786.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(248.8,788.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M328 244 L354 244" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M416 272 L416 293" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M416 349 L416 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M478 398 L500 398" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M1210 264 L1210 236 L1597 236 L1597 256" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M416 536 L416 426" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M672 592 L478 592" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAN)"/>
  <path d="M1518 578 L1505 578 L1505 385 L1492 385" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M930 142 L930 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M800 660 L800 636" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M1342 841 L1312 841" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M976 841 L946 841" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M610 841 L580 841" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M1657 636 L1657 816" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <path d="M467 816 L467 768" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAN)"/>
  <text x="39" y="21" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--text)">いまの形から変わる所</text>
  <text x="1762" y="21" text-anchor="end" font-size="17" font-weight="700" fill="var(--text)">将来の形（案）</text>
  <text x="1" y="62" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">外の輪:</text>
  <text x="1" y="85" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">工場を良くする周り</text>
  <text x="272" y="57" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">設備 = 汎用版のリポジトリ</text>
  <text x="516" y="57" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">輪を回す道具を 1 か所で持ち、直し、案件へ配る</text>
  <rect x="244" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(251.0,92.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="368.667" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Skill</text>
  <text x="368.667" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件・設計・実装の手順</text>
  <rect x="475.333" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="481.3" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(484.4,94.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="600" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">担当</text>
  <text x="600" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">役割ごとのエージェント</text>
  <rect x="706.667" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(713.7,92.0)"><circle cx="5.83" cy="10.00" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00 10.00 H19.17 M15.83 10.00 V14.17 M19.17 10.00 V13.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="831.333" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">hooks</text>
  <text x="831.333" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">危ない操作を止める</text>
  <rect x="938" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(945.0,92.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1062.67" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">機械の検査</text>
  <text x="1062.67" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">ID・古さ・見た目・赤と緑</text>
  <rect x="1169.33" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1176.3,92.0)"><path d="M3.33 1.33 H12.67 L17.33 6.00 V18.67 H3.33 Z M12.67 1.33 V6.00 H17.33 M6.33 10.00 H14.33 M6.33 14.00 H14.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1294" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">文書の様式と道具</text>
  <text x="1294" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">原本から文書を書き出す</text>
  <rect x="1400.67" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="1406.7" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1409.7,94.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="1525.33" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">GitHub Actions</text>
  <text x="1525.33" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">起動・検査・公開</text>
  <text x="218" y="192" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">案件のリポジトリ</text>
  <text x="376" y="192" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--info)">複数の案件が、同じ知識を引き、結果を返す</text>
  <rect x="196" y="216" width="132" height="210" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="262" y="290.3" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">入るもの</text>
  <text x="262" y="310.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">依頼</text>
  <text x="262" y="328.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">RFP・議事録</text>
  <text x="262" y="347.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件の問いへの</text>
  <text x="262" y="366.1" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">回答</text>
  <rect x="354" y="216" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="241.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">要件</text>
  <text x="416" y="261.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">文書を作る</text>
  <rect x="354" y="293" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="318.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計</text>
  <text x="416" y="338.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の仕様まで</text>
  <rect x="354" y="370" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="395.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">仕様の確定</text>
  <text x="416" y="415.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が確定する</text>
  <rect x="500" y="340" width="146" height="116" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="573" y="375.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">起動・機能を</text>
  <text x="573" y="396.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">1 つ取る</text>
  <text x="573" y="416.4" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人の起動か、</text>
  <text x="573" y="435" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Issue から始まる</text>
  <rect x="1180" y="264" width="150" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="1186.0" y="289.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1189.1,292.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1269" y="297.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">main に入る</text>
  <text x="1269" y="317.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">1 機能ずつ</text>
  <rect x="1344" y="352" width="148" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="382.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人の承認</text>
  <text x="1418" y="402.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">入れてよいかを決める</text>
  <rect x="1344" y="450" width="148" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="483.6" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">PR と自動の検査</text>
  <text x="1418" y="503" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">内の輪の合格の後。</text>
  <text x="1418" y="521.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">証跡を付ける</text>
  <text x="700" y="262" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">中の輪: 1 機能の周り</text>
  <text x="898" y="262" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">機能を 1 つずつ main へ入れる</text>
  <text x="700" y="328" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--text)">次の機能へ</text>
  <text x="686" y="370" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">内の輪: 実装のループ</text>
  <text x="884" y="370" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">合格するまで回す</text>
  <rect x="688" y="460" width="148" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="762" y="493.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">シナリオの赤</text>
  <text x="762" y="513.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">受け入れの試験が先</text>
  <rect x="854" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="925" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">単体の赤</text>
  <text x="925" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">部品の試験も先</text>
  <rect x="1014" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1085" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">実装の緑</text>
  <text x="1085" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験を通すコード</text>
  <rect x="1160" y="460" width="160" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1240" y="492.9" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">別の担当のレビュー</text>
  <text x="1240" y="512.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様・安全・保守性</text>
  <text x="998" y="434" text-anchor="middle" font-size="13.6" font-weight="700" fill="var(--text)">不合格: 指摘を試験にして戻る</text>
  <text x="1597" y="279" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)">出るもの</text>
  <rect x="1526" y="292" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="319.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">動くアプリ</text>
  <text x="1597" y="339.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">画面・API・DB</text>
  <rect x="1526" y="362" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="389.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計書</text>
  <text x="1597" y="409.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Web と Office の形</text>
  <rect x="1526" y="432" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="459.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">証跡</text>
  <text x="1597" y="479.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の結果</text>
  <rect x="196" y="536" width="282" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(203.0,566.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="351" y="563.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 仕様と例外を決める</text>
  <text x="351" y="583.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様の食い違いは、輪を止めて</text>
  <text x="351" y="602.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人に問い、答えを仕様へ戻す</text>
  <text x="424" y="486" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定する</text>
  <text x="575" y="583" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">例外で止めて呼ぶ</text>
  <rect x="1518" y="544" width="158" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1525.0,568.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1611" y="575.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 承認</text>
  <text x="1611" y="595.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">PR を見る</text>
  <rect x="3" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="78" y="391.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">案件へ同期</text>
  <text x="78" y="411.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備を、</text>
  <text x="78" y="430.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">案件へ写す</text>
  <rect x="1713" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1788" y="382.6" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">汎用版を直す</text>
  <text x="1788" y="402.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">教訓から、決まり・</text>
  <text x="1788" y="421.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">検査・Skill を直し、</text>
  <text x="1788" y="439.8" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が取り込む</text>
  <rect x="236" y="676" width="170" height="78" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <text x="321" y="702.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">次の案件</text>
  <text x="321" y="722.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">たまった知識と、</text>
  <text x="321" y="741.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備で始める</text>
  <text x="940" y="154" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">輪を回す</text>
  <text x="476" y="682" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">知識の置き場所 = AWS の知識ベース</text>
  <text x="806" y="682" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">どの案件からも引ける 1 つの場所</text>
  <rect x="448" y="696" width="286" height="64" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g><title>AWS Glue</title><rect x="454.0" y="717.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(457.1,720.1) scale(0.24688) translate(-0,-0)"><g id="ANi1Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ANi1Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="ANi1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="ANi1AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="605" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Glue Data Catalog</text>
  <text x="605" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">意味で探せる目録</text>
  <rect x="744" y="696" width="286" height="64" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g><title>Amazon S3</title><rect x="750.0" y="717.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(753.1,720.1) scale(0.24688) translate(-0,-0)"><g id="ANi2Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ANi2Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="ANi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="ANi2Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="ANi2Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="901" y="715.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Amazon S3</text>
  <text x="901" y="735.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">過去の案件の資料と、</text>
  <text x="901" y="754.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">AWS から引く知識の本文</text>
  <rect x="1040" y="696" width="286" height="64" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g><title>Amazon Aurora</title><rect x="1046.0" y="717.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1049.1,720.1) scale(0.24688) translate(-0,-0)"><g id="ANi3Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ANi3Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="ANi3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="ANi3Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1197" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Amazon Aurora</text>
  <text x="1197" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">表の構造と、決まった値</text>
  <rect x="1336" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1343.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1493" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">置く知識</text>
  <text x="1493" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">決定・気づき・教訓・構成・用語</text>
  <text x="810" y="653" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--info)">担当が、言葉の意味で探す</text>
  <text x="272" y="802" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">知識を渡す流れ</text>
  <text x="484" y="802" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">右の 1 から左の 4 へ。版と承認は GitHub に残す</text>
  <rect x="1342" y="816" width="336" height="50" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g><title>GitHub</title><rect x="1348.0" y="830.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1351.1,833.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1524" y="838.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">記録・気づき・教訓を残す</text>
  <text x="1524" y="858.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">どの案件も、同じ所へ返す</text>
  <circle cx="1348" cy="812" r="9" fill="var(--text)"/>
  <text x="1348" y="816.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="976" y="816" width="336" height="50" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g transform="translate(983.0,831.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1158" y="838.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">自動の検査</text>
  <text x="1158" y="858.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">形・用語・顧客名の残り</text>
  <circle cx="982" cy="812" r="9" fill="var(--text)"/>
  <text x="982" y="816.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="610" y="816" width="336" height="50" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g transform="translate(617.0,831.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="792" y="838.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人が PR で承認</text>
  <text x="792" y="858.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">ほかの案件へ渡してよいかも見る</text>
  <circle cx="616" cy="812" r="9" fill="var(--text)"/>
  <text x="616" y="816.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="244" y="816" width="336" height="50" rx="4" fill="color-mix(in srgb,var(--info) 16%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/>
  <g><title>GitHub Actions</title><rect x="250.0" y="830.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(253.1,833.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="426" y="838.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">変換して登録</text>
  <text x="426" y="858.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Actions。鍵は置かない</text>
  <circle cx="250" cy="812" r="9" fill="var(--text)"/>
  <text x="250" y="816.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <text x="1649" y="653" text-anchor="end" font-size="13.6" font-weight="700" fill="var(--info)">残す</text>
</svg>

<!-- /fig-switch -->

<!-- /diagram:a-36 -->

**変わらない所**: 3 つの輪の形、人が仕様を決めること、試験を先に書くこと、検査と承認を通してから main に入れること。どこまでを人が見るかは未決（N33）で、6 章に書く。

**変わる所**（将来の形は案）:

| 変わる所 | いまの形 | 将来の形 |
|---|---|---|
| **知識の置き場所** | GitHub | **AWS の知識ベース**。Glue Data Catalog（目録）・S3（過去の案件の資料と、AWS から引く知識の本文）・Aurora（表の構造と、決まった値）。原本は、置き場所が決まるまで GitHub（定義の分は N7）。版と承認は GitHub に残す |
| 案件どうしの共有 | 案件の教訓を汎用版に取り込み、同期で各案件へ配る | 複数の案件が同じ知識ベースを引き、結果を返す |
| 知識の引き方 | 担当が、GitHub のファイルと索引を読む | 担当が、言葉が違っても意味の近い知識を探す |
| 知識の守り方 | 案件のリポジトリの中で、PR の検査と承認を通す | 案件の外へ渡す前に、自動の検査（形・用語・顧客名の残り）と、人の PR の承認を通す |

知識の原本を GitHub と AWS のどちらに置くかは未決である（定義の分は [未決事項台帳](../open-questions.md) の N7）。作る順は 6 章に、GrowthNow 専用の部品を作る流れの案と、ラインの素案は [2 つのブループリントの読み方](09-blueprint-reading.md) に置く。

実装の詳細は、[汎用版のリポジトリの文書](https://sas-sasao.github.io/growthnow-harness/) にある。

---

## 3. Claude Code に渡す知識

渡すのは K1〜K11（K10・K11 は案）の知識で、業務データの値と秘密情報は渡さない。

### 3.1 知識の一覧

| # | 知識 | 中身 | 元になる物 | 目標の形（案） | 持ち主 |
|---|---|---|---|---|---|
| K1 | 業務 | 業務プロセス・業務用語 | [ビジネスアーキテクチャ](01-business.md)、[ERP 入門](../basics/00-curriculum.md)の用語集 | `knowledge/business/*.yaml` | 業務の担当 |
| K2 | データの型 | 5 層 × 4 主題、ゴールデンの共通の型 | [データモデル](04-data.md) §1・§2.2 | `knowledge/model/metamodel.yaml` | アーキ担当 |
| K3 | エンティティ台帳 | 1 行に 1 エンティティ（区分・決める人・正本・履歴・範囲） | [エンティティの一覧](14-entity-list.md) §2 | `knowledge/model/entities/*.yaml`（1 件 1 ファイル） | データスチュワード |
| K4 | 判定ルール | ゴールデンの条件、命名、テナント | [データモデル](04-data.md) §3.2・§1.3 | `knowledge/rules/*.yaml` + 検査（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5） | アーキ担当 |
| K5 | アーキ標準 | アプリ・スキーマ・イベント・API の決まり | [システム構成](02-system.md)、[インフラ構成](03-infrastructure.md) | `knowledge/arch/` | アーキ担当 |
| K6 | 決定と未決 | D-NN・Q-NN・ADR | [未決事項台帳](../open-questions.md) | `knowledge/decisions/` | PM |
| K7 | 案件の入力 | 対象業務・規模・既存システム・期限 | 汎用版の Issue の様式 | Issue テンプレート | PM |
| K8 | 実物の形 | 動いている DB のスキーマ | — | マイグレーションのファイル。G3 で Glue Data Catalog | 開発 |
| **K9** | **過去の受託・SES の業務知識** | 過去の受託開発・SES で得た業務の流れ・用語・判定の決まり・つまずいた点 | 人の記憶と、各案件の手元の資料 | `knowledge/past/*.yaml`（案）。顧客を特定できない形で | 未決（起票していない） |
| **K10（案）** | **開発の仕方の知識**（[ソフトウェアファクトリーの検討](10-software-factory.md) §3） | 工程の Skill・観点表・品質ゲート・繰り返す失敗の型 | 汎用版の Skill・決まり・検査・知見集。前からの物は cc-sier の Skill・rules・quality-gates・Case Bank（本リポジトリ） | Skill は汎用版のリポジトリから案件へ写して同期し（D-20）、観点表とゲートは `knowledge/method/`（案） | 未決（起票していない）。案件をまたいだ共有は N34 の候補 |
| **K11（案）** | **環境の知識**（[環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) §1） | IaC のコード・反映の記録・実際の状態・運用の記録 | — | IaC のリポジトリ + AWS から読み取りで引く | 開発（インフラ） |

**K1〜K6 の元は、Markdown の文章だ。** 機械検査（V1〜V8）が読めるのは項目に分かれた形だけなので、エンティティ台帳（K3）と判定ルール（K4）から YAML にする（生成の段階 G1）。

**K9** は過去の受託開発や SES の業務知識を Claude Code で使うものだ（オーナー方針）。取り込むもの・取り込まないもの（案）は [システムインプリメント設計](../system-implementation-design.md) §2.3 にある。**どこまで使ってよいかは契約ごとに違うはずで、確かめていない（N31 の候補）。** GrowthNow 専用の部品を作る流れ（図 A-10）には描いていない。

### 3.2 知識のつながり（メタモデル）

区分の判定を決めるのは「利用」（どのアプリがエンティティをどう使うか）で、「関連」と「ビジネスルール」がデータモデルの骨格を決める。図の線の端の記号は多重度（何件と何件が対応するか）、線の上の言葉は関係だ。項目は例で、形式は N10（知識の形式）で決める（案は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §3）。

<!-- diagram:a-11 -->

<svg viewBox="0 -28 1084 530" class="fit" data-name="14" role="img" aria-label="Claude Code に渡す知識のメタモデルの ER 図。知識は 13 個で、業務（案件・要求・業務プロセス・業務用語）、データ（分類・利用・エンティティ・属性・ビジネスルール・関連）、アーキ（アプリ）、判断（決定・未決、ADR）。1 対 多は、案件と要求、分類とエンティティ、業務用語と属性、アプリと利用、エンティティと利用・属性・関連（元と先）、決定と ADR。多対多は、要求と業務プロセス、業務プロセスと業務用語、案件とアプリ、アプリと決定・未決、エンティティと決定・未決・ビジネスルール、決定・未決とビジネスルール。利用はゴールデンマスタかどうかの判定に使う。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA11" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M175 52 L227 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M402 52 L454 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M629 52 L681 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M175 206 L227 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M402 206 L454 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M629 206 L681 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M175 390 L227 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 91 L87.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M629 231 L651 231 L651 262 L995.5 262 L995.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M768.5 154 L768.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 245 L87.5 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M150 338 L150 292 L484 292 L484 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M541.5 338 L541.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M726 338 L726 312 L574 312 L574 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M766 338 L766 288 L604 288 L604 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 429 L87.5 455 L541.5 455 L541.5 429" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="0" y1="26" x2="175" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">案件</text>
  <text x="167" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="9" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件 ID・顧客（テナント）</text>
  <text x="9" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">規模・既存システム</text>
  <text x="9" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">対象の業務</text>
  <rect x="227" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="228.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="227" y1="26" x2="402" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">要求</text>
  <text x="394" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="236" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要求 ID・内容</text>
  <text x="236" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">優先度</text>
  <text x="236" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件 ID</text>
  <rect x="454" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="454" y1="26" x2="629" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務プロセス</text>
  <text x="621" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="463" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">プロセス ID・名前</text>
  <text x="463" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">部門・頻度</text>
  <text x="463" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入力と出力</text>
  <rect x="681" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="681" y1="26" x2="856" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務用語</text>
  <text x="848" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="690" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語・定義</text>
  <text x="690" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同義語・使う部門</text>
  <text x="690" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">出典</text>
  <rect x="908" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="909.5" y="1.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="908" y1="26" x2="1083" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="917" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">分類</text>
  <text x="1075" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="917" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">層（5）・主題（4）</text>
  <text x="917" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">区分（ゴールデン等）</text>
  <text x="917" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データモデル §1・§3.1</text>
  <rect x="0" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))"/><line x1="0" y1="180" x2="175" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">アプリ</text>
  <text x="167" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">アーキ</text>
  <text x="9" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ ID・スキーマ</text>
  <text x="9" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">持ち主の部門</text>
  <text x="9" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売・生産・HCM…</text>
  <rect x="227" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/><rect x="228.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="227" y1="180" x2="402" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">利用</text>
  <text x="394" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="236" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ × エンティティ</text>
  <text x="236" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">読む・書く・正本</text>
  <text x="236" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">処理中か・同じ値か</text>
  <rect x="454" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="454" y1="180" x2="629" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">エンティティ</text>
  <text x="621" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="463" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ ID・名前</text>
  <text x="463" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分類・決める人</text>
  <text x="463" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">正本・履歴・範囲</text>
  <rect x="681" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="681" y1="180" x2="856" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">属性</text>
  <text x="848" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="690" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">属性名・型・必須</text>
  <text x="690" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語</text>
  <text x="690" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個人情報か</text>
  <rect x="0" y="338" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="339.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="0" y1="364" x2="175" y2="364" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">決定・未決</text>
  <text x="167" y="356" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">判断</text>
  <text x="9" y="382" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">D-NN・Q-NN・N-NN</text>
  <text x="9" y="401" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">決める人・期限</text>
  <text x="9" y="420" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">状態</text>
  <rect x="227" y="338" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="228.5" y="339.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="227" y1="364" x2="402" y2="364" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ADR</text>
  <text x="394" y="356" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">判断</text>
  <text x="236" y="382" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">採った案</text>
  <text x="236" y="401" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">捨てた案と理由</text>
  <text x="236" y="420" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">決定 ID</text>
  <rect x="454" y="338" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="339.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="454" y1="364" x2="629" y2="364" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ビジネスルール</text>
  <text x="621" y="356" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="463" y="382" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ルール ID・条件・値</text>
  <text x="463" y="401" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間</text>
  <text x="463" y="420" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">対象のエンティティ</text>
  <rect x="681" y="338" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="339.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="681" y1="364" x2="856" y2="364" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">関連</text>
  <text x="848" y="356" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="690" y="382" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">元・先のエンティティ</text>
  <text x="690" y="401" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多重度</text>
  <text x="690" y="420" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間の有無</text>
  <path d="M182 58 L182 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 46 L217 52 L227 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="428" y="43" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">対象</text>
  <path d="M402 58 L412 52 L402 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M454 46 L444 52 L454 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="655" y="43" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">使う</text>
  <path d="M629 58 L639 52 L629 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M681 46 L671 52 L681 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M182 212 L182 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 200 L217 206 L227 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M402 212 L412 206 L402 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M447 200 L447 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M636 212 L636 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M681 200 L671 206 L681 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M182 396 L182 384" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 384 L217 390 L227 396" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="95.5" y="128" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">導入する</text>
  <path d="M81.5 91 L87.5 101 L93.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M93.5 154 L87.5 144 L81.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="1003.5" y="128" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">分類される</text>
  <path d="M629 237 L639 231 L629 225" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M989.5 98 L1001.5 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="776.5" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">表す</text>
  <path d="M774.5 154 L768.5 144 L762.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M762.5 98 L774.5 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="95.5" y="310" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">決める</text>
  <path d="M81.5 245 L87.5 255 L93.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M93.5 338 L87.5 328 L81.5 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="340" y="286" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">依存する</text>
  <path d="M156 338 L150 328 L144 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M478 245 L484 255 L490 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="533.5" y="318" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">制約する</text>
  <path d="M547.5 338 L541.5 328 L535.5 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M535.5 245 L541.5 255 L547.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="660" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">元</text>
  <path d="M732 338 L726 328 L720 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M568 252 L580 252" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="660" y="282" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">先</text>
  <path d="M772 338 L766 328 L760 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M598 252 L610 252" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="315" y="449" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">決める</text>
  <path d="M81.5 429 L87.5 439 L93.5 429" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M535.5 429 L541.5 439 L547.5 429" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="0" y="486" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M40 482 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M64 476 L54 482 L64 488" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="70" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多</text>
  <path d="M98 482 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M115 476 L115 488" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="128" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1</text>
  <rect x="150.96" y="474" width="26" height="16" rx="3" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="182.96" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務</text>
  <rect x="222.96" y="474" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="254.96" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データ</text>
  <rect x="306.96" y="474" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="338.96" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アーキ</text>
  <rect x="390.96" y="474" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="422.96" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">判断</text>
  <rect x="462.96" y="474" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="494.96" y="486" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">区分の判定に一番効く</text>
  <text x="1084" y="486" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">項目は例。形式は N10 で決める</text>
</svg>

<!-- /diagram:a-11 -->

| 知識 | 中身 | 生成で何を決めるか |
|---|---|---|
| **利用** | アプリ × エンティティ。読む・書く・正本・処理中か・同じ値か | ゴールデンマスタか個別アプリか（[データモデル](04-data.md) §3.2 の判定基準） |
| **関連** | 元・先・多重度・有効期間 | 外部キーと、関係テーブルの形 |
| **ビジネスルール** | — | アプリに残す処理と、表の形（[データモデル](04-data.md) §6.3 で汎用の表にしないと推奨） |
| **決定・未決** | — | 仮置きにする箇所。未決に依存する列や表に印を付ける |
| **業務用語** | — | テーブル名・列名。用語集に無い名前は使わない（検査 V7） |
| **分類** | 層・主題・区分 | 履歴の型、置くスキーマ（履歴は [データの置き場所と管理](05-data-future.md) §2.3、スキーマは[同書](05-data-future.md) §2.1） |

**「利用」が一番効く。** データモデルの判定は「2 つ以上のアプリが、業務の処理中に**同じ値を**使うか」が中心で、「書くか」「同じものだと識別する必要があるか」も問う（[データモデル](04-data.md) §3.2）。この項目が無いと、生成は名前の印象で区分を決める。

### 3.3 渡さないもの

| 渡さない | 理由 |
|---|---|
| 業務データの値 | 顧客の取引・個人情報。生成に要るのは形（メタデータ）だけ。マルチテナントの製品で、顧客のデータを他の顧客の設計に使わないため（[データモデル](04-data.md) §1.3） |
| 秘密情報 | 接続文字列・鍵（[システムインプリメント設計](../system-implementation-design.md) X-06） |
| 未決を決定と書いた文書 | 生成が確定扱いで広げる。未決は K6 で印を付けて渡す |

例が要るときは、作ったサンプルデータを使う（想定。**作り方は決めていない**）。

### 3.4 知識を AWS Glue へ渡す仕組み（将来の形。A-37）

**決まっているのは「将来は AWS Glue へ寄せる予定」だけで、ほかは案だ。** 時期も決めていない。図 A-38 の「知識を渡す流れ」を詳しくした物に当たる。定義の原本を GitHub に置くかは未決で（N7）、過去の案件の知見などまで N7 に含めるかも決めていない。図は「原本は GitHub、Glue は反映先」の案で描いた。この案は [Aurora と Glue への反映](16-aurora-glue.md) §1 の「③ 意味」と同じ経路だ。

左から右へ、GitHub で検査と承認を通った知識を Actions が登録し、次の案件が検索して読む。使った結果は、下の線を通って原本を直す PR になる。

**図 A-37** 知識を AWS Glue へ渡す仕組み（将来の形。案）

<!-- diagram:a-37 -->

<svg viewBox="0 0 1866 854" class="fit" data-name="15.5" role="img" aria-label="知識を AWS Glue へ渡す仕組みの将来の形で、案。案件のリポジトリの知識を、自動の検査を通し、人が PR で承認し、GitHub Actions が鍵を置かずに AWS へ入り、変換して Glue Data Catalog に登録する。原本は GitHub に残し、AWS から引く本文は S3 に置き、カタログには名前・説明・用語・参照リンクを載せる。次の案件の Claude Code と担当が意味で検索し、参照リンクから本文を読む。使った結果は知識を直す PR として戻る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aAM" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAM" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="44" width="700" height="640" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="11.0" y="52.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(13.8,54.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="8" y="106" width="252" height="552" rx="4" fill="none" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="745" y="44" width="640" height="640" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="755.0" y="52.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(757.8,54.8) scale(0.36) translate(-0,-0)"><g id="AMi0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="AMi0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="AMi0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="760" y="106" width="610" height="262" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Glue</title><rect x="770.0" y="114.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(772.8,116.8) scale(0.225) translate(-0,-0)"><g id="AMi1Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi1Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="AMi1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="AMi1AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="950" y="384" width="420" height="288" rx="4" fill="none" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1429" y="44" width="436" height="640" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="1439.0" y="52.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1441.8,54.8) scale(0.6) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <path d="M1647.0 684 V728 A40 40 0 0 1 1607.0 768 H174 A40 40 0 0 1 134 728 V684" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="20" stroke-linejoin="round"/>
  <path transform="translate(1500.0,768.0) rotate(180)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <path transform="translate(1040.0,768.0) rotate(180)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <path transform="translate(610.0,768.0) rotate(180)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <path transform="translate(196.0,768.0) rotate(180)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <path transform="translate(1647.0,706.0) rotate(90)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <path transform="translate(134.0,712.0) rotate(-90)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <path d="M260 186 L330 186" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M500 234 L500 270" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M500 366 L500 402" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M500 498 L500 534" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M670 582 L760 582" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M820 552 L820 368" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M922 552 L922 450 L962 450" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M1370 186 L1445 186" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M1647 234 L1647 270" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M1647 366 L1647 402" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <path d="M1647 498 L1647 534" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAM)"/>
  <text x="1" y="22" text-anchor="start" font-size="17" font-weight="700" fill="var(--text)">将来の形（案）</text>
  <text x="150" y="21" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">決まっているのは「将来は AWS Glue へ寄せる予定」だけ。ほかは案で、原本は GitHub、Glue は反映先の形で描いた（原本の置き場所は未決。定義の分は N7）</text>
  <text x="37" y="68" text-anchor="start" font-size="17" font-weight="700" fill="var(--text)">1 GitHub: 知識の原本</text>
  <text x="11" y="90" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">版と承認の記録ごと、ここに残す</text>
  <text x="16" y="126" text-anchor="start" font-size="15.5" font-weight="700" fill="var(--text)">渡す知識</text>
  <rect x="16" y="138" width="236" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(23.0,184.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="148" y="182.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">過去の案件の知見</text>
  <text x="148" y="201.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">うまくいった型、</text>
  <text x="148" y="218.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">失敗と打った対策</text>
  <rect x="16" y="270" width="236" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(23.0,316.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="148" y="314.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">アーキテクチャ</text>
  <text x="148" y="333.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成と、選んだ理由・</text>
  <text x="148" y="350.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">採らなかった案</text>
  <rect x="16" y="402" width="236" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(23.0,448.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="148" y="446.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">用語</text>
  <text x="148" y="465.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の言葉と意味。</text>
  <text x="148" y="482.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使ってよい言い換え</text>
  <rect x="16" y="534" width="236" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(23.0,580.0)"><path d="M3.33 1.33 H12.67 L17.33 6.00 V18.67 H3.33 Z M12.67 1.33 V6.00 H17.33 M6.33 10.00 H14.33 M6.33 14.00 H14.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="148" y="578.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">データの定義</text>
  <text x="148" y="597.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">表と列の意味・決める人・</text>
  <text x="148" y="614.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本・履歴の持ち方</text>
  <rect x="330" y="270" width="340" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(337.0,308.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="514" y="306.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">人が PR で承認</text>
  <text x="514" y="325.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">中身が正しいか、ほかの案件へ</text>
  <text x="514" y="342.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">渡してよいかを見る</text>
  <rect x="330" y="138" width="340" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(337.0,176.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="514" y="174.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">自動の検査</text>
  <text x="514" y="193.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決めた形か・用語が重なっていないか・</text>
  <text x="514" y="210.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客名が残っていないか</text>
  <rect x="330" y="402" width="340" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>GitHub Actions</title><rect x="336.0" y="439.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(339.1,442.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="514" y="438.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">カタログの形へ変換（GitHub Actions）</text>
  <text x="514" y="457.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">main に入ったら動く。YAML と Markdown</text>
  <text x="514" y="474.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">から、載せる項目を作る</text>
  <rect x="330" y="534" width="340" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>OpenID Connect</title><rect x="336.0" y="571.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(339.1,574.1) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="514" y="570.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">鍵を置かずに入る（OIDC）</text>
  <text x="514" y="589.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実行ごとの身分証を見せて、</text>
  <text x="514" y="606.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">短い時間だけ使える権限をもらう</text>
  <text x="781" y="68" text-anchor="start" font-size="17" font-weight="700" fill="var(--text)">2 AWS（東京）: 意味で探せる目録</text>
  <text x="755" y="90" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">カタログに載せるのは、名前・短い説明・用語・決めた項目・本文の場所まで</text>
  <rect x="760" y="552" width="180" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS IAM</title><rect x="766.0" y="580.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(769.1,583.1) scale(0.24688) translate(-0,-0)"><g id="AMi2Icon-Architecture/48/Arch_AWS-Identity-and-Access-Management_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi2Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="AMi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M12,47 L52,47 L52,18 L12,18 L12,47 Z M54,17 L54,48 C54,48.552 53.553,49 53,49 L11,49 C10.447,49 10,48.552 10,48 L10,17 C10,16.448 10.447,16 11,16 L53,16 C53.553,16 54,16.448 54,17 L54,17 Z M35,39 L47,39 L47,37 L35,37 L35,39 Z M45,35 L49,35 L49,33 L45,33 L45,35 Z M35,35 L41,35 L41,33 L35,33 L35,35 Z M22.5,37.5 C22.5,37.776 22.725,38 23,38 C23.275,38 23.5,37.776 23.5,37.5 C23.5,37.224 23.275,37 23,37 C22.725,37 22.5,37.224 22.5,37.5 L22.5,37.5 Z M25.5,37.5 C25.5,38.522 24.882,39.401 24,39.788 L24,42 L22,42 L22,39.788 C21.118,39.401 20.5,38.522 20.5,37.5 C20.5,36.122 21.621,35 23,35 C24.379,35 25.5,36.122 25.5,37.5 L25.5,37.5 Z M16,42.995 L29.995,43 L29.996,41 L27,41 L27,39 L29.997,39 L29.998,37 L27,37 L27,35 L29.999,35 L30,33.005 L16.005,33 L16,42.995 Z M18,31.001 L28.001,31.004 L28.002,26 C28.002,24.976 27.2,24.273 26.722,23.945 C25.847,23.345 24.174,23 23.002,23 L23,23 C20.873,23 18.003,24.232 18.002,26 L18,31.001 Z M14.293,44.701 C14.105,44.513 14,44.259 14,43.994 L14.005,32 C14.005,31.447 14.453,31 15.005,31 L16,31 L16.002,26 C16.003,22.911 19.876,21 23,21 L23.002,21 C24.567,21 26.653,21.473 27.854,22.295 C29.239,23.246 30.003,24.562 30.002,26 L30.001,31.005 L31,31.006 C31.266,31.006 31.52,31.111 31.707,31.299 C31.895,31.487 32,31.741 32,32.006 L31.995,44 C31.995,44.553 31.547,45 30.995,45 L15,44.994 C14.734,44.994 14.48,44.889 14.293,44.701 L14.293,44.701 Z M47,30 L49,30 L49,28 L47,28 L47,30 Z M35,30 L44,30 L44,28 L35,28 L35,30 Z" id="AMi2AWS-Identity-and-Access-Management_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="864" y="588.25" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">登録用のロール</text>
  <text x="864" y="606.75" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IAM。登録だけに許す</text>
  <text x="796" y="130" text-anchor="start" font-size="17" font-weight="700" fill="var(--text)">Glue Data Catalog</text>
  <text x="984" y="129" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務の文脈を持てる目録</text>
  <rect x="772" y="146" width="288" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="916" y="182.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">資産</text>
  <text x="916" y="201.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識 1 件を 1 件として載せる。</text>
  <text x="916" y="218.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">名前と短い説明</text>
  <rect x="1070" y="146" width="288" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1214" y="182.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">用語集</text>
  <text x="1214" y="201.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">用語と意味。</text>
  <text x="1214" y="218.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">資産や列に結ぶ</text>
  <rect x="772" y="254" width="288" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="916" y="290.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">フォーム</text>
  <text x="916" y="309.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決めた項目。業種・工程・</text>
  <text x="916" y="326.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決める人・見直す日など</text>
  <rect x="1070" y="254" width="288" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1214" y="290.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">参照リンク</text>
  <text x="1214" y="309.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本文の場所。</text>
  <text x="1214" y="326.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GitHub か S3 を指す</text>
  <text x="830" y="420" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">目録に書き込む</text>
  <text x="960" y="402" text-anchor="start" font-size="15.5" font-weight="700" fill="var(--text)">目録のほかに使う物</text>
  <rect x="962" y="410" width="396" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon S3</title><rect x="968.0" y="439.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(971.1,442.1) scale(0.24688) translate(-0,-0)"><g id="AMi3Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi3Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="AMi3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="AMi3Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="AMi3Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="1174" y="438.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">Amazon S3</text>
  <text x="1174" y="457.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去の案件の資料と、AWS から引く知識の本文</text>
  <text x="1174" y="474.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（原本は、置き場所が決まるまで GitHub）</text>
  <text x="914" y="500" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">本文を置く</text>
  <rect x="962" y="497" width="396" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon Athena</title><rect x="968.0" y="526.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(971.1,529.1) scale(0.24688) translate(-0,-0)"><g id="AMi4Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi4Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="AMi4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="AMi4Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1174" y="534.25" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">Iceberg の表と Athena</text>
  <text x="1174" y="552.75" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知見を数えて、傾向を見るとき</text>
  <rect x="962" y="584" width="396" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon Aurora</title><rect x="968.0" y="600.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(971.1,603.6) scale(0.24688) translate(-0,-0)"><g id="AMi5Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi5Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="AMi5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="AMi5Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS Glue</title><rect x="968.0" y="625.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(971.1,628.6) scale(0.24688) translate(-0,-0)"><g id="AMi6Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi6Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="AMi6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="AMi6AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1174" y="612.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">Amazon Aurora</text>
  <text x="1174" y="631.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">表の構造と、決まった値。</text>
  <text x="1174" y="648.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構造は Glue が自分で見つける（試用版）</text>
  <text x="1465" y="68" text-anchor="start" font-size="17" font-weight="700" fill="var(--text)">3 次の案件: 検索して読む</text>
  <text x="1439" y="90" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">探す・読む・使う</text>
  <rect x="1445" y="138" width="404" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS Glue</title><rect x="1451.0" y="175.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1454.1,178.1) scale(0.24688) translate(-0,-0)"><g id="AMi7Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="AMi7Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="AMi7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="AMi7AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1661" y="174.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">意味で探す</text>
  <text x="1661" y="193.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill から、Glue の検索の API を呼ぶ。</text>
  <text x="1661" y="210.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言葉が違っても近い物が出る</text>
  <rect x="1445" y="270" width="404" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>GitHub</title><rect x="1451.0" y="307.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1454.1,310.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1661" y="306.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">本文を読む</text>
  <text x="1661" y="325.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">参照リンクの先を開く。</text>
  <text x="1661" y="342.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む権限は案件ごとに渡す</text>
  <rect x="1445" y="402" width="404" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Claude</title><rect x="1451.0" y="439.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1454.1,442.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="1661" y="438.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">Claude Code と担当が使う</text>
  <text x="1661" y="457.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件・設計・実装の手がかりにする。</text>
  <text x="1661" y="474.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読んだ知識の版を残す</text>
  <rect x="1445" y="534" width="404" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(1452.0,572.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1661" y="579.25" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">人が確かめる</text>
  <text x="1661" y="597.75" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">その案件に当てはまるかを決める</text>
  <rect x="1090" y="722" width="330" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(1097.0,758.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1269" y="756.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">使った結果を残す</text>
  <text x="1269" y="775.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">役に立ったか・古くなかったか・</text>
  <text x="1269" y="792.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">足りなかったこと</text>
  <rect x="660" y="722" width="330" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Claude</title><rect x="666.0" y="757.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(669.1,760.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="839" y="756.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">直す案を PR で出す</text>
  <text x="839" y="775.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code が案を作り、</text>
  <text x="839" y="792.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が見る</text>
  <rect x="230" y="722" width="330" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>GitHub</title><rect x="236.0" y="757.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(239.1,760.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="409" y="756.75" text-anchor="middle" font-size="15.5" font-weight="700" fill="var(--text)" class="nm">原本を直す</text>
  <text x="409" y="775.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">直すのは GitHub の側だけ。</text>
  <text x="409" y="792.25" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カタログは次の登録で変わる</text>
  <text x="1" y="842" text-anchor="start" font-size="17" font-weight="700" fill="var(--accent)">戻りの流れ:</text>
  <text x="110" y="841" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">使うほど知識が良くなる周り。図 A-36 の外の輪とつながる</text>
</svg>

<!-- /diagram:a-37 -->

**Glue に載るのは目録で、文章の本文は載らない。** 知見や設計の文書は、参照リンクで置き場所を指す（[公式文書](https://docs.aws.amazon.com/glue/latest/dg/catalog-reference-links.html)）。文書の知識は「参照リンク」という種類の資産として載せる。本文を直しても目録は変わらないので、直した後の登録を Actions で回す。

**検索が当たるのは、資産の名前・説明と、付けた用語などまでだ**（[公式文書](https://docs.aws.amazon.com/glue/latest/dg/catalog-semantic-search.html)）。リンクの先の本文を検索するとは書かれていないので、短い説明の書き方で見つかるかが決まる。日本語でどこまで当たるかは未確認だ。

| 知識 | Glue に載せる物（案） | 本文として残す物（原本は、置き場所が決まるまで GitHub。AWS から引く分は S3） |
|---|---|---|
| 過去の案件の知見 | 名前・短い説明・業種や工程の項目・本文への参照リンク | 経緯・失敗と対策の文章。顧客を特定できない形にした物だけ |
| アーキテクチャ | 名前・短い説明・使う技術・決定の番号・参照リンク | 構成図・選んだ理由・採らなかった案 |
| 用語 | 用語集の用語と説明。資産や列に結ぶ | 用語の原本（YAML）と、決めた経緯 |
| データの定義 | 表と列の意味・決める人・正本・履歴の持ち方（フォーム） | 台帳の YAML・DDL・判定の根拠 |
| 業務データの値・秘密情報 | 載せない | 残さない（§3.3） |

使う技術は次のとおりだ。東京で使えるかは、2027-01-01 に AWS の公式文書で確かめた。**確かめたのは文書の上だけだ。**

| 技術 | 役目 | 東京で使えるか | 決まっているか |
|---|---|---|---|
| GitHub（PR） | 知識の原本と、承認の記録 | 対象外（AWS の外） | 原本にするかは未決（定義の分は N7） |
| GitHub Actions | 検査・変換・登録 | 対象外（AWS の外） | 案 |
| OIDC と IAM のロール | 鍵を置かずに AWS へ入る（[手順](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)） | IAM は地域を選ばない | 案 |
| Glue Data Catalog の業務文脈（用語集・フォーム・参照リンク） | 意味で探せる目録 | **使える**（[対応する地域](https://docs.aws.amazon.com/glue/latest/dg/catalog-supported-regions.html)） | 寄せる先は予定。載せ方は案 |
| Glue の意味の検索 | 次の案件の Claude Code が、近い知識を探す | **使える**（同じ表） | 案 |
| Amazon S3 | 過去の案件の資料と、AWS から引く知識の本文。原本は、置き場所が決まるまで GitHub（定義の分は N7） | [使える](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 案 |
| Iceberg の表と Athena | 知見を数えて傾向を見る | [Athena は使える](https://docs.aws.amazon.com/general/latest/gr/athena.html)。組み合わせは未確認 | 案（要るときだけ） |
| Amazon Aurora | 表の構造と、決まった値。構造は Glue が自動で見つける | [Aurora は使える](https://docs.aws.amazon.com/general/latest/gr/rds.html)。自動で見つける機能は試用版（[データの意味の管理](13-data-meaning.md) §5.1） | 案 |
| Claude Code の Skill | 検索の API を呼び、本文を開く | 対象外（手元か Actions で動く） | 案 |

本文を読む権限を案件ごとにどう渡すかと、登録にかかる費用は未確認だ（[確認事項一覧](../verification-items.md)）。

---

## 4. 生成の流れ

案件 1 件を、Issue の起票から main へのマージと生成の段階 G3 の反映まで 9 手順で通す。AI が書くのは手順 2〜5、決めるのは手順 7 の人だ。図の丸の番号は、下の表の番号だ。

<!-- diagram:a-12 -->

<svg viewBox="0 -28 1084 512" class="fit" data-name="14" role="img" aria-label="AI でデータモデルとアプリ構成を作る 9 手順の業務フロー。横の帯は人、GitHub、Claude Code、Actions。1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、5 PR を作る、6 Actions が検査 V1〜V8 と L2、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。6 の不合格や 7 の差し戻しは 3 に戻る（自動の直しは 1 回まで）。8 でマージした知識は次の案件の 2 で読まれる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA12" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="110" y="0" width="974" height="88" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="110" y="92" width="974" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="110" y="184" width="974" height="88" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="110" y="276" width="974" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="0" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(46.0,16.0)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="92" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="184" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="276" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M132 44 L144 44" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M208 77 L208 195" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M272 228 L290 228" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M418 228 L436 228" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M564 228 L646 228 L646 169" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M680 169 L680 287" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M710 320 L784 320 L784 77" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M844 44 L859 44" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M921 44 L986 44 L986 103" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M986 169 L986 287" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <path d="M1042 136 L1057 136" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M646 353 L646 382 L354 382 L354 261" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <path d="M890 69 L890 382 L646 382" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M930 136 L910 136 L910 422 L208 422 L208 261" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <text x="55" y="51" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="55" y="68" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM・スチュワード</text>
  <g><title>GitHub</title><rect x="45.0" y="116.5" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,119.3) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="55" y="151.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <g><title>Claude</title><rect x="45.0" y="208.5" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,211.3) scale(0.6) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="55" y="243.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <g><title>GitHub Actions</title><rect x="45.0" y="292.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,294.8) scale(0.6) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="55" y="327" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="55" y="344" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査・反映</text>
  <rect x="144" y="11" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="208" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Issue を起票</text>
  <text x="208" y="57" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件・要求</text>
  <circle cx="150" cy="7" r="9" fill="var(--text)"/>
  <text x="150" y="11.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="144" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="208" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">知識を選ぶ</text>
  <text x="208" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill が読む範囲</text>
  <text x="208" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を決める</text>
  <circle cx="150" cy="191" r="9" fill="var(--text)"/>
  <text x="150" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="290" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="354" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">データモデル案</text>
  <text x="354" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">data-architect</text>
  <text x="354" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳差分・ER・DDL</text>
  <circle cx="296" cy="191" r="9" fill="var(--text)"/>
  <text x="296" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="436" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="500" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">アプリ構成案</text>
  <text x="500" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">system-architect</text>
  <text x="500" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スキーマ・イベント</text>
  <circle cx="442" cy="191" r="9" fill="var(--text)"/>
  <text x="442" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="582" y="103" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">PR を作る</text>
  <text x="646" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分・検証結果と</text>
  <text x="646" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">理由を添える</text>
  <circle cx="588" cy="99" r="9" fill="var(--text)"/>
  <text x="588" y="103.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="582" y="287" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査</text>
  <text x="646" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L0（V1〜V8）</text>
  <text x="646" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 独立レビュー</text>
  <circle cx="588" cy="283" r="9" fill="var(--text)"/>
  <text x="588" y="287.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="724" y="11" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="784" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レビュー・承認</text>
  <text x="784" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS の</text>
  <text x="784" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">担当が判断</text>
  <circle cx="730" cy="7" r="9" fill="var(--text)"/>
  <text x="730" y="11.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="930" y="103" width="112" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="986" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">main へマージ</text>
  <text x="986" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">knowledge/ と</text>
  <text x="986" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品のコード</text>
  <circle cx="936" cy="99" r="9" fill="var(--text)"/>
  <text x="936" y="103.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <rect x="930" y="287" width="112" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="986" y="316" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">反映（G3）</text>
  <text x="986" y="333" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DDL・カタログ</text>
  <circle cx="936" cy="283" r="9" fill="var(--text)"/>
  <text x="936" y="287.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">9</text>
  <path d="M890 19 L921 44 L890 69 L859 44 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="890" y="48.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <circle cx="124" cy="44" r="8" fill="var(--text)"/>
  <text x="943" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <circle cx="1066" cy="136" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1066" cy="136" r="5" fill="var(--text)"/>
  <text x="882" y="162" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">差し戻し</text>
  <text x="540" y="398" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）</text>
  <text x="216" y="416" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">還流: 次の案件の 2 は、承認済みの知識から読む</text>
  <text x="10" y="464" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="460" r="9.5" fill="var(--text)"/><text x="59" y="464.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">下の表の番号</text>
  <circle cx="173.0" cy="460" r="8" fill="var(--text)"/>
  <text x="188" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="251.0" cy="460" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="251.0" cy="460" r="5" fill="var(--text)"/>
  <text x="266" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <path d="M334.0 451 L348.0 460 L334.0 469 L320.0 460 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="354" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分かれ道</text>
  <rect x="420.0" y="452" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="452" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">G3 で足す</text>
  <path d="M526.88 460 L560.88 460" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA12)"/>
  <text x="566.88" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M608.88 460 L642.88 460" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <text x="648.88" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻りと、後で（G3）</text>
</svg>

<!-- /diagram:a-12 -->

| # | 誰が | 何をする | 出るもの |
|---|---|---|---|
| 1 | PM | Issue を起票する（対象業務・規模・既存システム・期限） | Issue（ラベル `ai:model-gen`） |
| 2 | Claude Code（Skill） | 案件の業務から 業務の知識（K1）→ エンティティ台帳（K3）→ 判定ルール（K4）・決定と未決（K6）の順に辿り、関係する知識だけ読む | 読んだファイルの一覧 |
| 3 | Claude Code（data-architect） | 台帳の差分（追加・変更・区分の判定と根拠）、ER、DDL 案 | `proposals/{案件}/entities-diff.yaml` ほか |
| 4 | Claude Code（system-architect） | どのアプリ・スキーマに置くか、イベント、API | `arch.md`・`adr.md` |
| 5 | Claude Code | 手元で検査を走らせ、ブランチに置いて PR を出す | PR（読んだ知識・前提・未検証事項つき） |
| 6 | Actions | 機械検査 V1〜V8 と L2 の独立レビュー | PR のチェック結果とコメント |
| 7 | 人 | レビューして承認、または差し戻す | 承認（CODEOWNERS） |
| 8 | GitHub | main へマージする | knowledge/ の更新（次の案件の入力になる。還流） |
| 9 | Actions（生成の段階 G3） | DDL の適用、カタログへの同期 | — |

**手順 3（データモデル案）と手順 4（アプリ構成案）は、別々の PR にする案を推す**（§7.2）。図は 2 つを 1 回の流れに縮めて描いている。

---

## 5. インプリメント設計

本書は「どういう形で、どこへ向かうか」を持ち、どの仕組みを使って次に何を作るかは [システムインプリメント設計](../system-implementation-design.md)のサブ設計に書く。

| 中身 | 置き場所（インプリメント設計） |
|---|---|
| リポジトリの構成・エンティティ台帳の項目・Skill と Subagent・機械検査 V1〜V8・人の役割・再現テスト | [「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) の順に §2・§3・§4・§5・§7・§8 |
| GitHub の設定 | [「GitHub」](../implementation/03-github.md) §3 |
| AWS を使うところ（生成の段階 G3） | [「クラウド」](../implementation/04-cloud.md) §3 |

---

## 6. 段階（G1〜G3）

**生成の段階 G1 の終わりは、台帳をデータの形にして検査できることである（D-23）。** 1 機能を通しで動かす試しは G1 に数えず、「通しの試し」と呼んで手元で回す（[BDD のループ](../implementation/09-bdd-loop.md) §8）。

G1 はデータ管理の段階 1 と同じ作業で、台帳の YAML は管理にも生成にも使う。ただし生成の段階 G1〜G3 と、データ管理の段階 1〜3（[データの意味の管理](13-data-meaning.md) §3）は別の数え方だ。

| 生成の段階 | 時期（案） | やること | 前提 | データ管理の段階との対応 |
|---|---|---|---|---|
| **G1** | 事前整理の間。任意の試行（事前整理の計画 3-3） | データモデルの表を YAML 台帳にする（`knowledge-import`）。機械検査 V1〜V3 を Actions で動かす。CODEOWNERS とルールセットを仮の承認者で試す（正式な承認者は N14） | **N7**（定義の原本を GitHub に置くか）、N10（知識の形式）、N11（知識のリポジトリ） | 段階 1 と同じ作業（台帳の YAML 化・CODEOWNERS・Actions の検査） |
| **G2** | 要件定義の後半〜概要設計 | `model-gen` を作り、再現テスト（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §8）。L2 を Actions で。検査 V4〜V8 | G1、N13（再現テストの合格基準）、N14（データスチュワード） | 時期は段階 1 の後。知識の置き場所に AWS を使わない点は段階 1 と同じ（環境（IaC）と運用の AWS は検証環境ができたときから） |
| **G3** | 概要設計以降 | 他の案件・顧客の導入へ（ハーネスは汎用版のリポジトリから案件のリポジトリを作って配る。D-20）。DDL の適用、Glue Data Catalog への同期 | AWS の検証環境（D-12 で本番 AWS と決定。データ管理の段階 2 の前提）、N12（顧客ごとの知識の置き方） | 段階 2〜3（Glue Data Catalog。AWS Context は東京に無く、使うかは N9（メタデータや照会を東京の外で扱ってよいか）次第） |

### 先に決めること

中身と選択肢は[未決事項台帳](../open-questions.md)にある。

| 段階 | 先に決めること |
|---|---|
| **G1〜G2** | N7（定義の原本）・N10（知識の形式）・N11（知識のリポジトリ）・N13（再現テストの合格基準）・N14（データスチュワード）・N41（IaC の書き方）・N42（運用で AI に任せる範囲） |
| **G3 以降** | 上に加えて、N12（顧客ごとの知識の置き方）・N31（過去の案件の知識を使ってよい範囲）・N32（ラインの置き場所）・N33（人へ回す範囲）・N34（知識と記録の共有） |

知識ベース全体の原本をどちらに置くかを、N7 の範囲に含めるかも決めていない。

**将来の形へは一度に移らない。** 信頼が先、並列は後だ（[ソフトウェアファクトリーの検討](10-software-factory.md) §6）。G3 の入り口では、全部の変更を人が見るところから始め、自動の検査で足りると分かった種類から人の確認を外していく。

---

## 7. 選択肢と、採らなかった案

推すのは、ファイルと Skill で知識を選ぶ、データモデルの承認を挟んで分けて作る、YAML 台帳を正本にする、の 3 つだ。**判断の列は案だ。**

### 7.1 知識をどう渡すか

| 案 | 中身 | 判断（案） |
|---|---|---|
| **A** | **ファイル + Skill で選ぶ**。Skill が案件から辿って、読むファイルを決める | **推す**。読んだものを PR に記録でき、レビューと再現ができる |
| B | ベクトル検索（RAG）。知識を細切れにして、似た文を検索する | 採らない。台帳の行や判定ルールは、似た文でなく**決まった項目**で引くほうが確実。何を読んだかも追いにくい |
| C | Glue Data Catalog の業務文脈を検索する | 生成の段階 G3。流れは §3.4（図 A-37） |

### 7.2 1 度に作るか、分けるか

| 案 | 中身 | 判断（案） |
|---|---|---|
| A | データモデルとアプリ構成を 1 度に作る | 採らない。差し戻しのたびに両方を作り直す |
| **B** | **データモデル → 承認 → アプリ構成** | **推す**。人の判断を間に挟む |

### 7.3 何を正本にするか

| 案 | 中身 | 判断（案） |
|---|---|---|
| **A** | **YAML 台帳を正本にし、DDL は台帳から作る** | **推す**。判定の根拠（利用・例外の理由）は DDL に書けない |
| B | DDL を正本にし、台帳を後から作る | 採らない。区分や決める人が DDL から読み取れない |

### 7.4 知識をどのリポジトリに置くか（N11）

| 案 | 置き場所 | 良い点 | 弱い点 |
|---|---|---|---|
| A | 製品リポジトリの `knowledge/` | コードと知識が同じ PR で変わる | 業務の担当が触るには、製品のコードが多すぎる |
| B | 知識専用のリポジトリ | 業務の担当・スチュワードが触りやすい。他案件でも使い回せる | 製品のコードとの整合を、リポジトリをまたいで確かめる必要がある |

**こちらからは推さない。** 業務の担当がどれだけ GitHub を触るか（[データの意味の管理](13-data-meaning.md) §3.1 の弱点）で変わるため、オーナーに決めてもらう。

---

## 8. 注意点

もっともらしい誤りと、未決を決定として広げることは、検査と人の承認で止める案だ。

| 注意 | 対策（案） |
|---|---|
| もっともらしい誤り | 機械検査と人の承認。PR 本文に未検証事項を必ず書かせる |
| 版で出力が揺れる | 同じ入力でもモデルや知識の版で出力が変わるため、読んだ知識の版（タグ）とモデル名を PR に記録する |
| 未決を決定として広げる | 未決と決定を突き合わせる検査（V8）。未決に依存する箇所に印を付ける |
| 知識が古くなる | 知識を変える経路を、マージだけにする（§4 の手順 8） |
| 顧客間の混入 | 顧客 A の用語や決まりが顧客 B の生成に混ざらないよう、製品の標準と顧客の追加を分けて置く（N12） |
| AI の実行費用 | **試算していない** |

---

## 9. 詳しい頁

| 頁 | 中身 |
|---|---|
| [2 つのブループリントの読み方](09-blueprint-reading.md) | GrowthNow 専用の部品を作る流れ（図 A-10）とラインの素案（図 A-24）の、段階・工程ごとの担当・道具・物と、用語 |
| [ソフトウェアファクトリーの検討](10-software-factory.md) | ラインの素案の根拠（出典・部品と技術・例外の線引き） |
| [環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) | 環境を IaC で持ち、運用を AI と分担する案（図 A-25） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | いまの形と将来の形（将来の形は案で、**決まったものではない**）。実装は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) |
| 文書 ID | **AR-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | Claude Code に知識を渡し、案件に合ったデータモデルとアプリ構成を作らせる仕組み。GitHub での作業とソース管理を含む |
| 前提 | [データの意味の管理](13-data-meaning.md)（意味の正本を GitHub に置く）、[データモデル](04-data.md)・[エンティティの一覧](14-entity-list.md)（63 エンティティの仕分け） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [システムインプリメント設計](../system-implementation-design.md)（AI 駆動開発の標準化 L-05・L-07・X-03・X-11） / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md)（本書の実装） / [インプリメント設計「GitHub」](../implementation/03-github.md) / [インプリメント設計「クラウド」](../implementation/04-cloud.md) / [システム構成](02-system.md) |

図は `tools/visual/erp_figs_arch_d.py`（A-36〜A-38 は `erp_figs_now.py`）で描き、`tools/visual/gen-erp-diagrams.py` で差し込む。図の AWS のアイコンは AWS Architecture Icons（公式の配布物の 2026 年 7 月 31 日の版）、ほかの製品のアイコンは Simple Icons 16.41.0 だ。出典と使用条件は `tools/visual/harness/templates/icons/NOTICE.md` にある。Playwright のロゴは playwright.dev の物（2026-12-17 取得）で、出どころは `tools/visual/erp_icons.py` にある。その使用条件は確かめていない。
