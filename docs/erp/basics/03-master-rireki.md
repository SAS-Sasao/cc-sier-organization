# 03 — マスタと履歴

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
  <rect x="512.594" y="554" width="106.52" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="521.594" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">マスタと履歴</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

**目的**: ERP を初めて扱う人が、マスタの履歴の持ち方の違いと、足りなくなる場面をつかむ頁である。

**背景**: マスタの履歴の持ち方は、全モジュールが依存する設計で、GrowthNow では人事マスタの履歴の持ち方（Q-05）が未決である。説明は一般論で、一次情報と突き合わせていない（[確認事項一覧](../verification-items.md) の LB-03-1）。

**伝えること**:

1. 「いつ時点の情報か」を持たないマスタは、過去の帳票を再現できない
2. 履歴の持ち方は、現在値のみ・有効期間つき・バイテンポラルの 3 段階で、答えられることが違う
3. 人事マスタの履歴は、現在値のみでは足りない（この頁の結論）。有効期間つきで足りるか、バイテンポラルが要るかは未決である

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2.1・§2.2 | 履歴が無いと困る場面。給与明細の例と、同じ問題が起きる 6 つの場面 |
| §2.3 | 後から過去の日付で直す「遡及訂正」で、答えが 2 つになること |
| §3.1 | 3 段階の持ち方と、それぞれ答えられること |
| §3.2・§3.3 | 有効期間つきの基本形（図 B-16）と、値をコピーして残すか、マスタを参照するか |
| §3.4 | よくある失敗 |
| §4 | GrowthNow で決めること。人事マスタの履歴（Q-05）、アドオンで足した項目の履歴（Q-01） |

---

## 1. ひとことで

**履歴は、後から足せない種類の設計だ。** 全モジュールがマスタを参照するため、
履歴を持たない前提で作ってしまうと、入れ直しは全面改修になる。

---

## 2. 業務の視点

### 2.1 何が困るのか

> **4 月分の給与を、12 月の組織で計算してしまった**

4 月に営業部だった人が、10 月に管理部へ異動したとする。
12 月に 4 月分の給与明細を再発行したら、部署名が「管理部」と印字された。

これは**間違い**だ。4 月時点では営業部だったのだから、4 月の明細は営業部でなければならない。

### 2.2 同じ問題が起きる場面

| 場面 | 何が変わる | 間違えるとどうなる |
|---|---|---|
| 組織改編 | 部署の名称・階層 | 部門別損益が過去に遡って変わる |
| 人事異動 | 所属・職位 | 過去の給与明細・承認経路が変わる |
| 昇給 | 単価 | 過去の人件費が変わる |
| 取引先の社名変更 | 名称 | 過去の請求書の宛名が変わる |
| 税率改定 | 税率 | 過去の請求額が変わる |
| 勘定科目の統廃合 | 科目コード | 過去の試算表が組み替わる |

**「マスタは変わらないもの」ではない。** 更新頻度が低いだけで、必ず変わる。

### 2.3 遡及訂正という厄介な要素

さらに厄介なのは、**「4 月 1 日付けで異動していたことが、6 月に判明する」**ケースである。

| | 発令日（いつから有効か） | 判明日（いつ記録したか） |
|---|---|---|
| 通常の異動 | 10/1 | 9/20 |
| **遡及訂正** | **4/1** | **6/15** |

6 月 15 日より前に出した帳票は「営業部」で正しく、
6 月 15 日以降に出す 4 月分の帳票は「管理部」になる。**同じ 4 月の話で答えが 2 つある。**

---

## 3. エンジニアの視点

### 3.1 履歴の持ち方は 3 段階

| 方式 | 持つもの | 答えられること | 実装コスト |
|---|---|---|---|
| **現在値のみ** | 今の値だけ | 今どうなっているか | 低 |
| **有効期間つき**（valid time） | 値 + 有効開始/終了 | **いつ時点でどうだったか** | 中 |
| **バイテンポラル** | 値 + 有効期間 + 記録期間 | いつ時点か ＋ **いつの記録によるか** | 高 |

§2.3 の遡及訂正に答えられるのは**バイテンポラルだけ**である。

```
有効時間（valid time）  … 現実世界でいつからいつまで真だったか
記録時間（system time） … システムがいつからいつまでそう信じていたか
```

### 3.2 有効期間つきの基本形

社員の所属は「いつからいつまで」を付けた行で持つ。

**図 B-16** 所属の履歴と基準日。10 月 1 日の発令で営業部から管理部へ異動した例で、基準日を渡すと、その日の所属が返る。

<!-- diagram:b-16 -->

<svg viewBox="0 -28 1084 240" class="fit" data-name="14" role="img" aria-label="人事異動の例。10 月 1 日の発令より前は営業部、この日からは管理部。基準日を 4 月にして参照すると営業部が返り、12 月に 4 月分を再発行しても営業部になる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aIA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bIA6" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <line x1="120" y1="166" x2="1070" y2="166" stroke="var(--muted)" stroke-width="1.6"/><path d="M1074 166 L1064 161 L1064 171 Z" fill="var(--muted)"/><line x1="640" y1="148" x2="640" y2="172" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M200 162 V170 M380 162 V170" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M225 52 L225 92" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA6)"/>
  <path d="M774 26 L350 26 L350 92" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aIA6)"/>
  <rect x="120" y="0" width="210" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="225" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">基準日 2026-04-15</text>
  <text x="225" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">この日の所属を聞く</text>
  <rect x="774" y="0" width="300" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="924" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">12 月に 4 月分の明細を再発行</text>
  <text x="924" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">基準日は 4 月のまま</text>
  <rect x="120" y="92" width="520" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="380" y="116" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">営業部</text>
  <text x="380" y="133" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">valid_to = 10/1（この日は含まない）</text>
  <rect x="640" y="92" width="434" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="857" y="116" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">管理部</text>
  <text x="857" y="133" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">valid_from = 10/1。次の発令が無ければ無期限</text>
  <text x="10" y="116" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">社員の</text>
  <text x="10" y="134" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">所属</text>
  <text x="233" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">営業部が返る</text>
  <text x="560" y="19" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">後から出しても営業部</text>
  <text x="290" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">4 月</text>
  <text x="640" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10/1（発令日）</text>
  <text x="1074" y="186" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">時間</text>
  <text x="10" y="204" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 200 L84 200" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aIA6)"/>
  <text x="90" y="204" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">基準日を渡して参照</text>
  <path d="M216.0 200 L250.0 200" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aIA6)"/>
  <text x="256" y="204" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後で出す帳票の参照</text>
</svg>

<!-- /diagram:b-16 -->

行に持つ列は次の 4 つである。

```
employee_assignment
  employee_id
  department_id
  valid_from   -- 発令日
  valid_to     -- 次の発令日（この日は含まない。無ければ無期限）
```

参照するときは**必ず基準日を渡す**。

<details>
<summary>基準日を渡して所属を引く SQL の例</summary>

```sql
-- 2026-04-15 時点の所属
-- valid_to が空の行は、次の発令がまだ無い（無期限の）行
WHERE valid_from <= '2026-04-15'
  AND (valid_to IS NULL OR '2026-04-15' < valid_to)
```

</details>

> **基準日を渡さない参照が 1 つでもあると、そこから履歴が崩れる。**
> 「今の所属を取る」API を安易に作ると、必ず誤用される。

### 3.3 スナップショットか、参照か

帳票に載せる値を**その時点でコピーして保存する**（スナップショット）か、
**マスタを参照し続ける**かも決める必要がある。

| 方式 | 長所 | 短所 |
|---|---|---|
| スナップショット | 再現が確実。マスタ設計に依存しない | 容量が増える。訂正を反映できない |
| 参照 | 容量が小さい。訂正が反映される | **マスタが履歴を持たないと再現できない** |

実務では**併用**になる。請求書の宛名のように「発行時点で確定させるべきもの」は
スナップショット、分析に使う軸は参照、という切り分けである。

### 3.4 よくある失敗

| 失敗 | 結果 |
|---|---|
| 有効期間を後から足す | 既存データに期間が無く、移行で全件を推定することになる |
| 期間の端を決めない | 閉区間か半開区間かが揃わず、1 日だけ重複する／抜ける |
| タイムゾーンを決めない | 日付の境目で所属が変わる |
| マスタごとに方式がバラバラ | 結合すると時点がずれる |

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 Q-05 はここで決める

> **人事マスタの履歴をどう持つか（現在値のみ / 時点指定可能）**（Q-05） — 期限 12/19

結論は、**現在値のみでは成立しない**。理由は次の 2 つ。

1. **給与・勤怠は過去の時点を再計算する**（遡及訂正・年末調整・訂正支給）
2. **部門別の損益を出すなら、会計も組織の履歴を参照する**

残る問いは、「履歴を持つか」ではなく、**有効期間つきとバイテンポラルのどちらで持つか**である。

- **有効期間つき**: 通常の異動・昇給なら足りる。**遡及訂正の前後で出した帳票を両方再現する**には足りない
- **バイテンポラル**: どちらの場面でも足りる

組織・所属・税率など、対象ごとの持ち方の推奨（決定ではない）は、[データの置き場所と管理](../architecture/05-data-future.md) §2.3 にある。

### 4.2 「全データを保有」との関係

ブループリントの「全データを保有」は、**履歴を持つことと同じではない**。

| | 意味 |
|---|---|
| 全データを保有 | 顧客の業務データが GrowthNow の中に揃っている（**横の広がり**） |
| 履歴を持つ | いつ時点でどうだったかが分かる（**時間の深さ**） |

**両方そろって初めて「過去の任意の時点を再現できる」**状態になる。
分析（BI 不要の主張）を支えるのは、横の広がりだけでなく時間の深さだ。

### 4.3 アドオンが履歴を壊す

顧客がアドオンで項目を足したとき、**その項目に履歴があるかは別問題**である。

- 本体のマスタは有効期間つき、アドオン項目は現在値のみ
- → 時点指定で引くと、本体の値は過去、アドオン項目は現在。**混ざった結果が返る**

→ 改修の線引き（**Q-01**）を決めるとき、**「アドオン項目も履歴の仕組みに乗せる」**か
**「アドオン項目は時点指定の対象外と明示する」**かを決める必要がある。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 発令日 | 有効開始日（valid_from） | 入力日と別 |
| 遡及（そきゅう）訂正 | 過去の有効期間を後から変える | バイテンポラルが要る |
| 基準日 | クエリに渡す時点パラメータ | 省略できる API を作らない |
| 現組織 / 旧組織 | 同じマスタの別時点 | 別テーブルにしない |
| 履歴テーブル | 変更履歴の保存先 | 監査ログとは目的が違う |
| スナップショット | 発行時点の値のコピー | 「冗長」ではなく意図的な複製 |

> **「履歴」という言葉が 2 つの意味で使われる。** ①いつ時点で有効だったか（業務の時間）と、
> ②誰がいつ変更したか（監査の記録）。**別物なので会話で区別すること。**

---

## 6. 出典

| 内容 | 出典 |
|---|---|
| バイテンポラル | **外部の一次情報を取得していない**。モデルの知識に基づく記述 |
| 人事マスタの履歴（Q-05）/ 改修の線引き（Q-01） | [未決事項台帳](../open-questions.md) |
| 「全データ保有」の主張 | ブループリント（画像 PDF の目視読み取り） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-03** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ロードマップ](00-curriculum.md) / [会計の基本](02-kaikei.md) |
