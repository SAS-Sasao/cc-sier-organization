# 33 — 生産管理の用語集

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 文書 ID | **LB-33** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | B-6 |
| 対象 | 初学者（業務・エンジニア両方）。製造業の現場を知らない人 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ERP 入門「学習ロードマップ」](00-curriculum.md) / [ERP 入門「生産管理の業務」](30-seisan-gyomu.md) / [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) / [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) / [成果物一覧](../requirements-deliverables.md) / [未決事項台帳](../open-questions.md) |

> **これは一般的な用語の解説だ。** GrowthNow の画面やデータの項目名を決めた用語集（成果物 B-6）ではない（§4.4）。
> 説明は初学者向けに言い換えている。規格や法律の文言そのものではない。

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
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産管理の用語集</text>
  <a href="../basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**渡す物**: 要件定義書へ「B-6 用語集」。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**生産管理の言葉を 159 語、場面ごとに並べた。分からない言葉に出会ったら §5.2 の索引から引く。**

説明には、次の机を例として使う。

| 例に使う製品 | 中身 |
|---|---|
| **机 1 台** | 天板 1 枚・脚 4 本・ねじ 16 本を組み立てて作る |
| 脚 1 本 | パイプ 1 本とキャップ 1 個からできている。塗装は外の会社に頼む |

### 読み方

| 列 | 中身 |
|---|---|
| 用語 | 太字が見出しの語。別の呼び名があれば並べている |
| 読み・英語 | 読みにくい漢字の読みと、略語・英語 |
| 意味と例 | まず意味を 1 文で。続けて机の例や補足 |
| 出典 | 下の印 |

| 印 | 意味 |
|---|---|
| J | JIS Z 8141:2001（生産管理用語）に載っている語。見出し語のほか、定義文や備考に出てくる語を含む。説明はこちらの言い換え |
| D | Microsoft Learn（Dynamics 365）の資料に記述がある語 |
| I | ISA-95 の公式ページに記述がある語 |
| 法 | 法律の条文に基づく |
| — | **外部の一次情報で確かめていない**。モデルの知識による説明 |

---

## 2. 業務の視点 — 現場で使う言葉

### 2.1 基本の言葉

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **生産管理** | せいさんかんり | 決めた品質・費用・期日で物を作れるように、計画を立て、指示を出し、ずれを直す仕事の全体。「机を 100 台、月末までに、決めた費用で、不良なく作る」ための段取りすべて | J |
| **QCD** | キューシーディー | 品質（Quality）・原価（Cost）・納期（Delivery）の頭文字。生産管理の 3 つの目標。急げば費用が増える、安くすれば品質が落ちやすい、というように互いに引っ張り合う | J |
| **納期** | のうき | 顧客に「この日に納める」と約束した日。顧客が希望した日と、こちらが回答した日は別物なので、どちらの話かを確かめる | — |
| **リードタイム** | LT | 始めてから終わるまでにかかる期間。作る物なら着手から完成まで、買う物なら注文してから届くまで。脚が届くのに 2 週間かかるなら、机を作る 2 週間以上前に注文が要る | J |
| **工程** | こうてい | 物を作る作業のひと区切り。「切る → 削る → 塗る → 組み立てる」の 1 つずつが工程 | — |
| **品目** | ひんもく | システムで管理する物の単位。製品も部品も材料も、すべて品目。机・脚・ねじは、それぞれ 1 つの品目 | — |
| **原材料** | げんざいりょう | 加工する前の素材。木の板、鉄のパイプ、塗料など | — |
| **部品** | ぶひん | 製品に組み込む物。脚、ねじ | — |
| **半製品** | はんせいひん | 途中まで作って、いったん倉庫に置いてある物。塗装を終えて組み立てを待つ脚 | — |
| **製品** | せいひん | 売れる状態になった完成品 | — |
| **仕掛品** | しかかりひん / WIP | 作り始めたが、まだ完成していない物。脚を 2 本だけ付けた机。現場で作業の途中にある点が半製品と違う | — |

### 2.2 作り方の種類

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **見込生産** | みこみせいさん / MTS | 注文が来る前に、売れそうな数を予想して作っておく作り方。定番の机を倉庫に置き、注文が来たらすぐ出す。すぐ納められるが、売れ残る危険がある | J |
| **受注生産** | じゅちゅうせいさん / MTO | 注文を受けてから作る作り方。売れ残らないが、顧客を待たせる | J |
| **受注仕様組立** | CTO。ATO とも | 部品までは先に作っておき、注文を受けてから組み合わせる作り方。天板の色と脚の形を選んでもらい、注文後に組む | — |
| **個別受注設計** | ETO | 注文ごとに設計から始める作り方。会議室の寸法に合わせた特注の机 | — |
| **個別生産** | こべつせいさん | 注文ごとに、1 回かぎりで作る形 | J |
| **ロット生産** |  | 同じ物をある数まとめて作り、次に別の物をまとめて作る形。午前に机 A を 50 台、午後に机 B を 30 台 | J |
| **連続生産** | れんぞくせいさん | 同じ物を一定の期間、作り続ける形 | J |
| **ロット** | バッチとも | 同じ条件でまとめて作った（買った・運んだ）ひとかたまり。同じ日に同じ塗料で塗った脚 200 本が 1 ロット。不良が出たとき「どのロットか」で影響の範囲を絞れる | J |
| **ロットサイズ** |  | 1 ロットの数量 | J |
| **組立型** | くみたてがた | 部品を組み合わせて作る製造業。机、機械、電子機器 | — |
| **プロセス型** |  | 材料を混ぜる・反応させる・加熱して作る製造業。塗料、食品、薬品。元の材料には戻せず、1 回の製造で複数の物ができることがある | — |
| **MRP 方式** | エムアールピー | 品目ごとに「全部でいくつ足りないか」をまとめて計算し、手配するやり方。どの注文のための脚かは区別しない | J |
| **製番管理方式** | せいばんかんりほうしき | 注文や製造 1 回ごとに番号（製番）を付け、材料も作業もその番号にひもづけて管理するやり方。「製番 1234 の机のための脚」と区別する | J |
| **製番** | せいばん | 製造番号の略。上の方式で使う番号 | J |
| **押出し方式** | プッシュ | 計画に従って前の工程から作り、後ろへ送っていくやり方 | J |
| **引取り方式** | ひきとり / プル | 後ろの工程が使った分だけ、前の工程が作って補うやり方 | J |
| **かんばん方式** |  | 引取り方式を実現する仕組み。「かんばん」と呼ぶ札を使って、作る指示・運ぶ指示を出す | J |
| **ジャストインタイム** | JIT | 必要な物を、必要なときに、必要な量だけ作るという考え方。作りすぎによる滞留を無くすのが狙い | J |
| **平準化** | へいじゅんか | 日ごとの作業量と、作る物の種類の偏りをならすこと。月曜に 100 台・火曜に 0 台ではなく、毎日 20 台ずつにする | J |
| **ライン生産** | 流れ作業とも | 作業の場所を順番に並べ、物がそこを移動するにつれて加工が進む作り方 | J |
| **多能工** | たのうこう | 複数の種類の作業を 1 人でこなせる人 | J |

### 2.3 計画する

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **需要予測** | じゅようよそく | 過去の売れ方や商談の状況から、これから売れる数を見積もること | — |
| **内示** | ないじ | 顧客が正式な注文の前に知らせてくる、おおよその数量と時期。「来月は 100 台くらい頼む予定」。確定のときに数が変わることがある。JIS では、こちらが仕入先へ出す側（内示発注）として出てくる | J |
| **生産計画** | せいさんけいかく | 何を、いくつ、いつまでに作るかを決めた計画 | J |
| **大日程計画** | だいにっていけいかく | いちばん粗い計画。月ごとの生産量を決める | J |
| **中日程計画** | ちゅうにっていけいかく | 大日程をもとに、部門ごとの予定を決める計画 | J |
| **小日程計画** | しょうにっていけいかく | 日々の作業の予定を決める、いちばん細かい計画 | J |
| **基準生産計画** | MPS | 製品ごとに「どの期間にいくつ作るか」を決めた計画。所要量計算（§3.2）の出発点になる | J |
| **手順計画** | てじゅんけいかく | 製品をどんな作業で、どの順に、どんな条件で作るかを決めること | J |
| **工数** | こうすう | 仕事の量を「1 人でやると何時間かかるか」で表したもの。2 人で 3 時間の仕事は 6 人時 | J |
| **負荷** | ふか | 人や機械に割り当てられた仕事の量 | J |
| **能力** | のうりょく | その人や機械がこなせる仕事の量。1 日 8 時間動く機械の能力は 8 時間 | — |
| **余力** | よりょく | 能力から負荷を引いた残り。プラスなら余裕があり、マイナスなら足りない | J |
| **負荷計画** | ふかけいかく | 職場ごとに仕事の量を計算して、期間に割り付けること | J |
| **山積み** | やまづみ | 期間ごとに負荷を積み上げて、能力と比べること。棒グラフにすると山に見える | — |
| **山崩し** | やまくずし | 能力を超えた分の仕事を、前後の期間へ移してならすこと | — |
| **ボトルネック** | あい路（あいろ）とも | 仕事の量が能力を超えて、詰まっている工程。全体の速さはここで決まる | J |
| **標準時間** | ひょうじゅんじかん | 慣れた人が、普通の速さで作業したときにかかる時間。休憩などに要る余裕の時間も含める。計画と原価の基準になる | J |
| **段取り** | だんどり | 作り始める前の準備。型の交換、材料や図面の用意、試し加工。**作る数に関係なくかかる**ので、少しずつ何度も作ると段取りばかり増える | J |
| **スケジューリング** |  | どの作業を、どの設備で、いつやるかを決めること | J |

### 2.4 手配する・買う・外に頼む

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **手配** | てはい | 必要な物を「作る」「買う」「外に頼む」のどれにするか決めて、指示や注文を出すこと | — |
| **所要量** | しょようりょう | 必要な数量。机 100 台に対する脚の所要量は 400 本 | — |
| **内製** | ないせい | 自社で作ること。反対は外製（外から買う・外に頼む）。どちらにするかの区分を内外製区分という | J |
| **購買** | こうばい | 材料や部品を買う仕事。仕入先を選ぶ、値段と納期を決める、注文する、までを含む | J |
| **仕入先** | しいれさき | 材料や部品を買う相手の会社 | — |
| **発注** | はっちゅう | 仕入先や外注先へ注文を出すこと | — |
| **発注残** | はっちゅうざん。注文残とも | 注文したが、まだ届いていない数量。脚を 300 本注文して 100 本届いたら、発注残は 200 本 | J |
| **外注** | がいちゅう | 自社が決めた設計・仕様・納期で、加工や組立を外の会社に頼むこと。脚の塗装だけを塗装会社に頼む。物を買う購買とは違い、「作業」を頼む | J |
| **支給** | しきゅう | 外注先に、加工に使う材料をこちらから渡すこと。代金を取らない無償支給と、材料に値段を付けて売り渡す有償支給がある。有償支給では、加工後の品の代金と差し引きして精算することが多い | J |
| **納入** | のうにゅう | 仕入先・外注先が物を届けること | — |
| **分納** | ぶんのう | 注文した数を、何回かに分けて納めること | J |
| **受入** | うけいれ | 届いた物を受け取り、品目と数を注文と照らし合わせること。まだ検査の前 | — |
| **受入検査** | うけいれけんさ | 届いた物が基準を満たしているかを調べる検査 | J |
| **検収** | けんしゅう | 届いた物が注文どおりだと認めること。多くの会社が支払の起点にする。ただし取適法の対象になる取引では、支払期日は検収ではなく受け取った日から数える | — |
| **取適法** | とりてきほう | 外注などで、頼む側が守る法律（2026 年 1 月施行）。内容・金額・支払期日の明示や、受け取った日から 60 日以内の支払を定める | 法 |

取適法の正式名称は「製造委託等に係る中小受託事業者に対する代金の支払の遅延等の防止に関する法律」だ。
対象になるかは、頼む側と頼まれる側の資本金や従業員の数で決まる。詳しくは [ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.6。

### 2.5 製造の現場

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **製造指図** | せいぞうさしず。製造指示・製造オーダとも | 「この品目を、いくつ、いつまでに作る」という社内の指示。机 100 台を 12 月 20 日までに、の 1 件が 1 つの指図 | D |
| **作業票** | さぎょうひょう | 現場へ出す、作業の内容を指示する伝票 | J |
| **現品票** | げんぴんひょう | 作りかけの物に付けて、物と一緒に動かす札。品名・数量・次の工程などを書く。現場で「これは何か」が分かるようにする | J |
| **差立て** | さしたて | ある機械で 1 つの仕事が終わったとき、次にどの仕事をするかを決めて指示すること | J |
| **着手** | ちゃくしゅ | 作り始めること | D |
| **完成** | かんせい。完了とも | 作り終えること。システムへの報告を完了報告という（§3.3） | D |
| **出庫** | しゅっこ。払出しとも | 倉庫から材料を出して、現場へ渡すこと | J |
| **ピッキング** |  | 必要な部品を置き場から集めて揃えること。机 10 台ぶんの天板 10・脚 40・ねじ 160 を集める | J |
| **実績** | じっせき | 実際にやった結果の記録。いつ始めていつ終えたか、いくつできたか、不良はいくつか、材料をいくつ使ったか | — |
| **作業日報** | さぎょうにっぽう | 1 日の作業の実績（品名・作った数・作業時間など）を書く伝票 | J |
| **生産統制** | せいさんとうせい | 計画どおりに進むように、進み具合を見て直す活動の総称。下の 3 つを含む | J |
| **進捗管理** | しんちょくかんり | 仕事の進み具合をつかみ、遅れを調整すること | J |
| **余力管理** | よりょくかんり | 負荷と能力を比べて、仕事を割り振り直すこと | J |
| **現品管理** | げんぴんかんり | 物が、どこに、いくつあるかをつかむこと | J |
| **稼働率** | かどうりつ | 人や機械が使える時間のうち、実際に生産に役立っていた時間の割合。8 時間のうち 6 時間動いていれば 75% | J |
| **特急** | とっきゅう。飛び込みとも | 予定に無かった急ぎの注文や作業。ほかの予定を押しのけることになる | — |

### 2.6 在庫

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **在庫** | ざいこ | これから使う・売るために持っている物。原材料・仕掛品・半製品・製品のどれも在庫 | J |
| **入庫** | にゅうこ | 倉庫に入れること。在庫が増える | — |
| **手持在庫** | てもちざいこ | いま実際に倉庫にある数 | J |
| **引当** | ひきあて | 在庫のうち「この注文・この指図で使う」と予約すること。物はまだ倉庫にあるが、ほかの用途には使えない | J |
| **有効在庫** | ゆうこうざいこ | 実質的に使える数。**手持在庫 − 引当量 ＋ 発注残**。倉庫に脚が 100 本、予約済みが 30 本、届く予定が 50 本なら 120 本 | J |
| **安全在庫** | あんぜんざいこ | 需要のぶれや納入の遅れに備えて、余分に持っておく在庫 | J |
| **発注点** | はっちゅうてん | 「在庫がこの数まで減ったら注文する」という目安の数 | J |
| **定量発注方式** | ていりょうはっちゅう | 在庫が発注点まで減ったら、決まった量を注文するやり方 | J |
| **定期発注方式** | ていきはっちゅう | 決まった間隔（毎週月曜など）で、そのつど必要な量を注文するやり方 | J |
| **棚卸し** | たなおろし | 現物を実際に数えて、帳簿の数と合わせること。合わなければ帳簿を直す | J |
| **在庫回転率** | ざいこかいてんりつ | 一定の期間に使った量 ÷ 平均の在庫量。高いほど、在庫が倉庫で寝ていない | J |
| **欠品** | けっぴん | 必要なときに在庫が無いこと | — |
| **死蔵在庫** | しぞうざいこ | 使う見込みが無いまま残っている在庫 | J |
| **先入れ先出し** | さきいれさきだし / FIFO | 先に入れた物から先に使うこと。古い物が残らないようにする | — |
| **ロケーション** |  | 倉庫の中の置き場所に付けた番地。「A 棚の 3 段目」 | — |

### 2.7 品質

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **検査** | けんさ | 基準と比べて、合格か不合格かを決めること。買った物を調べる受入検査、作る途中の工程内検査、最後の完成品検査がある | — |
| **不良** | ふりょう。不適合とも | 基準を満たさない物 | — |
| **手直し** | てなおし | 不良を直して合格にすること。塗りむらを塗り直す | — |
| **仕損** | しそんじ | 作り損なって、直せず使えなくなった物 | — |
| **歩留り** | ぶどまり | 投入した材料のうち、製品になった割合。板 100 kg から製品 90 kg ができれば 90%。100% にはならない前提で材料を用意する | J |
| **直行率** | ちょっこうりつ | 手直しなしで、一度で合格した割合 | — |
| **トレーサビリティ** | 追跡可能性 | あとからたどれること。「この机はどのロットの脚で、いつ、だれが作ったか」と「このロットの脚はどの机に使われたか」の両方向 | — |

### 2.8 原価

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **原価** | げんか | その製品を作るのにかかった費用 | — |
| **材料費** | ざいりょうひ | 使った材料の費用。机 1 台なら天板・脚・ねじの代金 | — |
| **労務費** | ろうむひ | 作った人の賃金。作業時間 × 賃率で計算する | — |
| **賃率** | ちんりつ | 作業 1 時間あたりの費用 | — |
| **直接費** | ちょくせつひ | どの製品のためにかかったかが分かる費用。机に使った天板の代金 | — |
| **間接費** | かんせつひ | どの製品のためかを直接言えず、複数の製品で分け合う費用。工場の家賃、電気代、監督者の給料 | D |
| **配賦** | はいふ | 間接費を、決めた基準（作業時間など）に従って各製品へ割り振ること。基準の選び方で、製品ごとの儲けの見え方が変わる | — |
| **加工費** | かこうひ | 材料費以外（労務費と間接費）をまとめて呼ぶことが多い | — |
| **標準原価** | ひょうじゅんげんか | 事前に決めておく「このくらいで作れるはず」の原価 | D |
| **実際原価** | じっさいげんか | 実際にかかった原価 | — |
| **原価差異** | げんかさい | 標準原価と実際原価の差。なぜずれたかを調べる | — |
| **売上原価** | うりあげげんか | 売れた製品の原価。作っただけでは費用にならず在庫（資産）として残り、売れたときに費用になる | — |

---

## 3. エンジニアの視点 — システムとデータの言葉

### 3.1 定義するデータ（マスタ）

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **マスタ** |  | 何度も使う、あまり変わらない基本のデータ。品目、部品表、工順、取引先 | — |
| **トランザクション** |  | 日々発生する記録。受注、指図、実績、在庫の移動 | — |
| **部品表** | BOM。部品構成表・構成表とも | 製品 1 つを作るのに、どの部品がいくつ要るかを書いた表。料理のレシピでいう「材料」の欄。机 ＝ 天板 1・脚 4・ねじ 16 | J |
| **親品目・子品目** |  | 部品表の上と下。机が親、脚が子。脚を親と見れば、パイプとキャップが子 | J |
| **員数** | いんずう | 親 1 つに対して、子がいくつ要るか。机に対する脚の員数は 4 | — |
| **多段階の部品表** |  | 子がさらに子を持つ、何段にもなった部品表。机 → 脚 → パイプ | — |
| **E-BOM / M-BOM** | 設計部品表 / 製造部品表 | 同じ製品を、設計の都合（機能ごと）でまとめた表と、作る都合（組む順）でまとめた表 | D |
| **版・有効期間** | はん | 部品表や工順が「いつからいつまで有効か」の区切り。設計が変わると版が増える | D |
| **ファントム** |  | 部品表の上では 1 つのまとまりだが、在庫として持たず、指図も作らない中間の品目 | D |
| **配合表** | フォーミュラ | プロセス型の部品表。個数ではなく割合や重さで書く | D |
| **連産品** | れんさんひん | 1 回の製造で、主な製品と同時にできる別の製品 | D |
| **工順** | こうじゅん / ルーティング。工程表とも | 作業の順序と、それぞれの場所・かかる時間を書いた表。レシピでいう「作り方」の欄。机 ＝ 脚の取り付け 5 分 → 検査 2 分 | D |
| **作業区** | さぎょうく。ワークセンター・資源とも | 作業をする場所・設備・人のまとまり。1 日に何時間使えるかという能力を持つ | D |
| **稼働カレンダー** |  | 働く日と時間の定義。休日には日程を組まない | — |

### 3.2 計算と手配

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **所要量計算** | MRP（資材所要量計画） | 生産計画・部品表・在庫から「何が、いつ、いくつ足りないか」を計算する仕組み | J |
| **部品展開** | ぶひんてんかい | 製品の数から、部品表をたどって必要な部品の数を出すこと。机 100 台 → 脚 400 本 → パイプ 400 本 | J |
| **独立需要** | どくりつじゅよう | 顧客の注文や予測で決まる需要。机が何台要るか | J |
| **従属需要** | じゅうぞくじゅよう | 親の必要数から、計算で決まる需要。脚が何本要るかは机の台数で決まる | J |
| **総所要量** | そうしょようりょう | 部品展開で出た、必要な数の合計 | J |
| **正味所要量** | しょうみしょようりょう | 総所要量から有効在庫を引いた、本当に足りない数。脚が 400 本要り、有効在庫が 150 本なら 250 本 | J |
| **ロットまとめ** | ロットサイジング | 足りない数を、手配しやすい単位にまとめること。250 本足りないが 100 本単位でしか買えなければ 300 本 | J |
| **先行** | リードタイムのさかのぼり | 必要な日から、リードタイムの分だけ前にずらして、着手日や注文日を決めること | — |
| **タイムバケット** |  | 計画を区切る期間の単位。日や週 | J |
| **計画オーダ** |  | 計算が出した「これを作る・買うとよい」という案。人が確定するまでは、再計算のたびに変わる | D |
| **確定** | ファーム | 案を人が認めて、指図や注文にすること。以後は計算で勝手に変わらない | D |
| **ペギング** |  | ある部品の必要数が、どの製品・どの注文のためのものかをたどること | — |
| **能力所要量計画** | CRP | 指図を予定どおり実行するのに、どれだけの能力が要るかを計算すること | J |
| **有限能力** |  | 能力の上限を超えないように日程を組むこと。上限を考えずに組むのは無限能力 | D |

### 3.3 指図と実績

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **状態** | ステータス | 指図が、いまどの段階にあるか。Dynamics 365 では 作成 → 見積 → 日程確定 → リリース → 着手 → 完了報告 → 終了 | D |
| **リリース** |  | 指図を現場へ出すこと。この時点で作業の指示が出る | D |
| **完了報告** | 完成報告とも | できた数をシステムに報告すること。製品の在庫が増える | D |
| **バックフラッシュ** | 後引き | 完成を報告したときに「部品表どおりに材料を使ったはず」として、材料の在庫を自動で減らす方法。入力は楽だが、実際に使った数は記録に残らない | — |
| **在庫移動** | 受払（うけはらい）とも | 在庫が増えた・減った 1 件ずつの記録。入庫・出庫・移動・調整 | — |
| **残高** | ざんだか | いまの数量や金額。在庫移動を全部足すと残高になる | — |
| **締め** | しめ | その月の数字を確定させて、以後は動かさないこと | — |
| **ロット番号** |  | ロットごとに付ける番号。トレーサビリティの手がかり | — |
| **シリアル番号** |  | 製品 1 個ずつに付ける番号 | — |

### 3.4 システムの名前

| 用語 | 読み・英語 | 意味と例 | 出典 |
|---|---|---|---|
| **ERP** | イーアールピー | 販売・生産・購買・会計・人事などの業務を、1 つにつないだシステム | J |
| **MES** | メス。製造実行システム | 現場で、作業の指示・実績の収集・設備の監視を行うシステム。ERP が「何を、いつまでに」を扱い、MES が「いま、どの機械で」を扱う | I |
| **ISA-95** |  | 工場のシステムを階層（レベル 0〜4）で整理した国際規格。ERP はレベル 4、MES はレベル 3 | I |
| **APS** |  | 能力や材料の制約を考えながら、日程を組むシステム | — |
| **SCM** |  | 材料の調達から販売までの流れ全体を、会社をまたいで管理する考え方 | J |
| **EDI** |  | 注文や納品のデータを、会社の間で電子的にやり取りする仕組み | — |

### 3.5 略語の早見表

| 略語 | 元の言葉 | 日本語 |
|---|---|---|
| APS | Advanced Planning and Scheduling | 先進的な計画・日程の仕組み |
| ATO / CTO | Assemble / Configure to Order | 受注仕様組立 |
| BOM | Bill of Materials | 部品表 |
| CRP | Capacity Requirements Planning | 能力所要量計画 |
| EDI | Electronic Data Interchange | 電子データ交換 |
| ETO | Engineer to Order | 個別受注設計 |
| FIFO | First In, First Out | 先入れ先出し |
| JIT | Just In Time | ジャストインタイム |
| LT | Lead Time | リードタイム |
| MES | Manufacturing Execution System | 製造実行システム |
| MPS | Master Production Schedule | 基準生産計画 |
| MRP | Material Requirements Planning | 資材所要量計画（所要量計算） |
| MTO | Make to Order | 受注生産 |
| MTS | Make to Stock | 見込生産 |
| QCD | Quality, Cost, Delivery | 品質・原価・納期 |
| SCM | Supply Chain Management | 供給連鎖の管理 |
| WIP | Work In Process | 仕掛品 |

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 同じ物に、呼び名がいくつもある

生産管理の言葉は、会社・業界・製品によって呼び名が違う。

| この資料の呼び名 | ほかの呼び名 |
|---|---|
| 製造指図 | 製造指示、製造オーダ、作業指示 |
| 部品表 | BOM、部品構成表、構成表 |
| 工順 | 工程表、ルーティング、手順 |
| 発注 | 注文 |
| 外注 | 外作、委託 |
| 出庫 | 払出し |
| 完了報告 | 完成報告、実績報告 |
| 所要量計算 | MRP、資材所要量計画 |

**GrowthNow の画面でどの言葉を使うかは、決まっていない。** 既存の生産管理アプリ（PoC）の画面の言葉は見ていない（既存アプリの中身、Q-29）。
競合の GEN は公式ページで「構成表」「製造指示」を使っている（[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §4.1）。

### 4.2 規格と製品で、意味がずれる言葉がある

| 言葉 | ずれ |
|---|---|
| 差立て と リリース | 差立ては JIS の語で「次にどの仕事をするかを決めて指示する」こと。リリースは Dynamics 365 の語で「指図を現場へ出す」状態。似ているが同じではない |
| 加工費 | 労務費だけを指す人と、労務費と間接費の合計を指す人がいる |
| 半製品 と 仕掛品 | 会社によって線の引き方が違う。本書の区別（倉庫にあるか、現場にあるか）は 1 つの整理 |
| 納期 | 顧客の希望日・回答した日・社内の完成予定日のどれも「納期」と呼ばれる |

**同じ言葉を別の意味で使ったまま話すと、要件がずれる。** 打ち合わせでは「その納期は、どの日のことですか」と確かめる必要がある。

### 4.3 言葉が決まらないと、データの定義が決まらない

GrowthNow は「データを横断して見られること」を特徴にしようとしている。そのためには、**同じ言葉が、どのモジュールでも同じ意味**でなければならない。

| 言葉 | モジュールによって意味が割れうる点（想定） |
|---|---|
| 納期 | 販売管理では顧客に納める日、生産管理では完成させる日 |
| 受入 | 購買では注文に対する納入の確認、在庫では入庫の記録 |
| 原価 | 生産管理では製品 1 つを作る費用、会計では売上原価や期間の費用 |
| 工数 | 生産管理では作業時間、勤怠では労働時間 |

これは指標の定義が決まっていない問題（Q-06）と同じ根だ。上の表は**想定**で、既存モジュールの項目定義を見て確かめたものではない。

### 4.4 これは成果物の用語集（B-6）ではない

要件定義の成果物「用語集（ユビキタス言語）」（B-6）は、GrowthNow の全モジュールの言葉を対象に、画面・データ項目の名前を 1 対 1 で決める。呼び名が複数あれば 1 つを選び、ほかは使わないと決める。
本トピックは初学者向けに言葉の意味を並べて紹介するもので、B-6 の下敷きにはなるが、**どの言葉を選ぶかは決めていない**。

---

## 5. 用語

### 5.1 まぎらわしい言葉の見分け

| まぎらわしい言葉 | 違い |
|---|---|
| 仕掛品 / 半製品 | 仕掛品は現場で作業の途中にある物。半製品は途中まで作って倉庫に置いてある物 |
| 納入・受入・検収・入庫 | 届ける（仕入先）→ 受け取って数を確かめる → 注文どおりと認める → 倉庫に入れる。別々の時点 |
| 手持在庫 / 有効在庫 | いま倉庫にある数 / そこから予約済みを引き、届く予定を足した数 |
| 総所要量 / 正味所要量 | 必要な数の合計 / そこから有効在庫を引いた、足りない数 |
| 計画オーダ / 製造指図 | 計算が出した案（変わる）/ 人が確定した指示（勝手に変わらない） |
| 生産計画 / 製造指図 | いつ・いくつ作るかの見通し / 現場に出す 1 件ずつの指示 |
| 購買 / 外注 | 物を買う / 作業を頼む |
| 不良 / 手直し / 仕損 | 基準を満たさない物 / 直して合格にすること / 直せず使えない物 |
| 歩留り / 直行率 / 稼働率 | 材料がどれだけ製品になったか / 一度で合格した割合 / 時間のうち動いていた割合 |
| ロット / 製番 | まとめて作ったかたまり / 注文や製造 1 回に付けた番号 |
| 段取り / 手配 | 作る前の現場の準備 / 作る・買う・頼むの指示を出すこと |
| 負荷 / 能力 / 余力 | 割り当てられた仕事 / こなせる量 / その差 |
| 標準原価 / 実際原価 | 事前に決めた原価 / 実際にかかった原価 |
| 直接費 / 間接費 | どの製品の費用か分かる / 分からず、分け合う |
| MRP / MES / ERP | 足りない物を計算する仕組み / 現場で指示と実績を扱うシステム / 業務全体をつなぐシステム |
| 独立需要 / 従属需要 | 顧客が決める（机）/ 親の数から計算で決まる（脚） |

### 5.2 索引（五十音順）

| 行 | 用語（載っている節） |
|---|---|
| あ | 安全在庫（2.6）、員数（3.1）、受入（2.4）、受入検査（2.4）、売上原価（2.8）、押出し方式（2.2）、親品目・子品目（3.1） |
| か | 外注（2.4）、確定（3.2）、加工費（2.8）、稼働カレンダー（3.1）、稼働率（2.5）、完成（2.5）、間接費（2.8）、完了報告（3.3）、かんばん方式（2.2）、基準生産計画（2.3）、組立型（2.2）、計画オーダ（3.2）、欠品（2.6）、原価（2.8）、原価差異（2.8）、原材料（2.1）、検査（2.7）、検収（2.4）、現品管理（2.5）、現品票（2.5）、工数（2.3）、工順（3.1）、工程（2.1）、購買（2.4）、個別受注設計（2.2）、個別生産（2.2） |
| さ | 在庫（2.6）、在庫移動（3.3）、在庫回転率（2.6）、材料費（2.8）、先入れ先出し（2.6）、作業区（3.1）、作業日報（2.5）、作業票（2.5）、差立て（2.5）、残高（3.3）、仕入先（2.4）、仕掛品（2.1）、支給（2.4）、仕損（2.7）、死蔵在庫（2.6）、実際原価（2.8）、実績（2.5）、締め（3.3）、ジャストインタイム（2.2）、従属需要（3.2）、需要予測（2.3）、受注仕様組立（2.2）、受注生産（2.2）、出庫（2.5）、小日程計画（2.3）、正味所要量（3.2）、状態（3.3）、所要量（2.4）、所要量計算（3.2）、シリアル番号（3.3）、進捗管理（2.5）、スケジューリング（2.3）、製造指図（2.5）、生産管理（2.1）、生産計画（2.3）、生産統制（2.5）、製番（2.2）、製番管理方式（2.2）、製品（2.1）、先行（3.2）、総所要量（3.2） |
| た | 大日程計画（2.3）、タイムバケット（3.2）、多段階の部品表（3.1）、棚卸し（2.6）、多能工（2.2）、段取り（2.3）、着手（2.5）、中日程計画（2.3）、直接費（2.8）、直行率（2.7）、賃率（2.8）、定期発注方式（2.6）、定量発注方式（2.6）、手順計画（2.3）、手直し（2.7）、手配（2.4）、手持在庫（2.6）、特急（2.5）、独立需要（3.2）、トランザクション（3.1）、取適法（2.4）、トレーサビリティ（2.7） |
| な | 内示（2.3）、内製（2.4）、入庫（2.6）、納期（2.1）、納入（2.4）、能力（2.3）、能力所要量計画（3.2） |
| は | 配合表（3.1）、配賦（2.8）、バックフラッシュ（3.3）、発注（2.4）、発注残（2.4）、発注点（2.6）、版・有効期間（3.1）、半製品（2.1）、引当（2.6）、引取り方式（2.2）、ピッキング（2.5）、標準原価（2.8）、標準時間（2.3）、品目（2.1）、ファントム（3.1）、負荷（2.3）、負荷計画（2.3）、歩留り（2.7）、部品（2.1）、部品展開（3.2）、部品表（3.1）、不良（2.7）、プロセス型（2.2）、分納（2.4）、平準化（2.2）、ペギング（3.2）、ボトルネック（2.3） |
| ま | マスタ（3.1）、見込生産（2.2） |
| や | 山崩し（2.3）、山積み（2.3）、有限能力（3.2）、有効在庫（2.6）、余力（2.3）、余力管理（2.5） |
| ら | ライン生産（2.2）、リードタイム（2.1）、リリース（3.3）、連産品（3.1）、連続生産（2.2）、労務費（2.8）、ロケーション（2.6）、ロット（2.2）、ロットサイズ（2.2）、ロット生産（2.2）、ロット番号（3.3）、ロットまとめ（3.2） |
| 英字 | APS（3.4）、E-BOM / M-BOM（3.1）、EDI（3.4）、ERP（3.4）、ISA-95（3.4）、MES（3.4）、MRP 方式（2.2）、QCD（2.1）、SCM（3.4）。ほかの略語は §3.5 |

---

## 6. 出典

| 内容 | 出典 | 取得方法 |
|---|---|---|
| 印「J」の語 | JIS Z 8141:2001 生産管理用語。[kikakurui.com の転載](https://kikakurui.com/z8/Z8141-2001-01.html) | curl で原文取得（46,227 字）。**旧版** |
| 印「D」の語 | Microsoft Learn（英語版）。[Production process overview](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) / [Bills of materials and formulas](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom) / [Routes and operations](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/routes-operations) / [Cost management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/cost-management-home-page) / [Business Central: Manufacturing](https://learn.microsoft.com/en-us/dynamics365/business-central/production-manage-manufacturing) | curl で原文取得 |
| 印「I」の語 | [ISA: ISA-95 Standard](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) | curl で原文取得（14,765 字） |
| 印「法」の語 | [e-Gov 法令検索: 昭和三十一年法律第百二十号](https://laws.e-gov.go.jp/law/331AC0000000120) | 法令 API で条文を取得（11,715 字） |
| GEN の用語（§4.1） | [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §4.1 で確認した内容 | — |
| B-6・Q-06・Q-29 | [成果物一覧](../requirements-deliverables.md) / [未決事項台帳](../open-questions.md) | — |
| 印「—」の語ほか | **外部の一次情報を取得していない**。モデルの知識と、こちらの整理に基づく記述。対象: 印「—」の語（60 語）、すべての語の言い換えと机の例、§3.5 の日本語訳、§4.2、§4.3、§5.1 | — |

出典の原文は [ERP 入門「生産管理の業務」](30-seisan-gyomu.md)・[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) と同じだ。
