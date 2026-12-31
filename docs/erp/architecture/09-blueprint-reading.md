# 09 2 つのブループリントの読み方 — 段階・工程ごとの担当・道具・物と、用語

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md)から分けた頁。図では、元の文書を太い枠で示す。

<svg viewBox="0 -28 1084 690" class="fit" data-name="14" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠は、この頁の元の文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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

<!-- /diagram:o-01 -->

---

**目的**: 図 A-10（直近）と図 A-24（近い将来）を見ながら、段階・工程ごとの担当・道具・扱う物と、用語の意味を引くための頁だ。

**背景**: 2 枚の図は [AI 駆動開発の将来像](06-ai-driven-future.md) §2 にある。図には短い言葉しか載せていないので、細目をここに分けた。

**伝えること**:

1. 直近の図は 7 段階で、どの段階も人・AI・ソリューションの 3 つで読む
2. 近い将来の図は AI のループの工程で、人に回る条件と一緒に読む（素案）
3. 表は部品が揃ったときの姿だ。いま動いているのは一部で、[AI 駆動開発の将来像](06-ai-driven-future.md)の図 A-36 にある

## どこを見るか

| 見る所 | 知りたいこと |
|---|---|
| §1.1 | 直近の段階ごとに、誰が何をし、どの製品を使うか |
| §1.2 | 直近の段階ごとに、どのファイルを読み書きするか |
| §2.1 | 近い将来の工程ごとに、AI がやることと、人に回る条件 |
| §2.2 | 近い将来に人が受け持つ仕事 |
| §2.3 | 近い将来の知識ベースを、AWS のどこに置くか |
| §3 | 言葉の意味 |

---

## 1. 直近（A-10）の読み方

人が依頼し、AI が案を作り、人が決める。すべての部品が揃う生成の段階 G2 以降の姿だ。同じ骨組み（依頼 → 案 → 検査 → PR → main）は汎用版で動いているが、表に出る `model-gen`・`knowledge/`・検査 V1〜V8 と AWS への反映は、まだ無い（確認事項一覧の AR-06-1）。

### 1.1 段階ごとの担当と道具

| 段階 | 人（決める・承認する） | AI＝Claude Code（読む・作る・確かめる） | ソリューション（置く・つなぐ・守る） |
|---|---|---|---|
| ① 依頼する | PM が案件・要求を Issue に書く | Skill `model-gen` が Issue を読み、`gh` でブランチを切る | **GitHub Issues・Projects**（Issue テンプレート・案件ボード） |
| ② 知識を読む | 業務の担当が用語・業務フローを PR で直す（ふだんの保守） | Skill が読む範囲を決め、**読んだファイルの一覧を記録する**。CLAUDE.md とルールも読む | **リポジトリの `knowledge/`**（main が正本、タグで版）。G3 で **AWS Glue Data Catalog** の検索 API |
| ③ 作る | — | Subagent `data-architect` が台帳差分・ER・DDL を作り、PR を出す。データモデルの承認後に `system-architect` が構成・ADR と **IaC**（環境の定義）を別の PR で作る（理由は [AI 駆動開発の将来像](06-ai-driven-future.md) §7.2） | **ブランチと Pull Request**（`proposals/{案件}/`、本文に前提・未検証事項） |
| ④ 確かめる | 差分・検査結果・未検証事項を読む | Hooks で機械検査を手元で走らせる（V1〜V3 は G1、V4〜V8 は G2 以降）。`claude-code-action` で L2 レビュー | **GitHub Actions**（`validate` = V1〜V8、`review` = L2、IaC の差分） |
| ⑤ 決める | 承認（データはスチュワード、構成はアーキ担当）か差し戻し | 差し戻しを直して同じ PR に push（自動の直しは 1 回まで） | **ルールセット・CODEOWNERS**（承認と検査合格が無いと main に入らない） |
| ⑥ 反映・還流 | 次の案件は還流した知識から始める | task-log・Memory に、読んだ知識の版と未検証事項を残す | **main・GitHub Pages**（知識の更新・台帳と ER の公開）。**AWS の環境**は IaC を Actions が反映する（最初は検証環境から）。G3 で **Amazon Aurora**（DDL 適用）と **Glue Data Catalog**（同期） |
| ⑦ 運用する | 障害の原因を判断し、顧客へ連絡する。環境の操作を 1 件ずつ承認する | **AWS Ops Agent** と Claude Code（AWS の MCP サーバー）が読み取りで環境のデータを読み、障害の原因・対処・予防策を出す。結果を Issue に、直しを IaC・コードの PR にする（次の ①） | **CloudWatch・CloudTrail・AWS Ops Agent**（AWS）、**Issues**（GitHub） |

- **図の破線の箱（AWS）は後で使う。** ソリューションの段の AWS は生成の段階 G3（データ管理の段階 2〜3）、環境と運用の AWS は検証環境（まだ無い。D-12）ができてからだ。未確認の点は [インプリメント設計「クラウド」](../implementation/04-cloud.md) §3 にある
- Claude Code から Glue を引くのは、Skill から検索 API を呼ぶ形を想定している（[データの意味の管理](13-data-meaning.md) §4.3）
- 環境（⑥）と運用（⑦）の考え方は [環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) にある
- 設定の細目は、AI 側が [「AI 駆動開発の環境」](../implementation/01-claude-code.md) と [「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md)、GitHub が [「GitHub」](../implementation/03-github.md) にある（いずれもインプリメント設計）

### 1.2 段階ごとに扱う物

図の最下段「扱うもの」をファイルの名前まで開くと、次の表になる。

| 段階 | 扱うもの |
|---|---|
| ① 依頼する | Issue（ラベル `ai:model-gen`）、Issue テンプレート `case-intake` |
| ② 知識を読む | `knowledge/` の `business/*.yaml`（業務の知識 K1）・`model/entities/*.yaml`（エンティティ台帳 K3）・`rules/` `arch/` `decisions/`（判定ルール・アーキ標準・決定と未決の K4〜K6）、`CLAUDE.md`・`.claude/`。読んだファイルの一覧は PR 本文に載せる |
| ③ 作る | `proposals/{案件}/` の `entities-diff.yaml`（台帳の差分と判定の根拠）・ER 図・**DDL 案**（表・列・制約・RLS。[インプリメント設計「設計チーム」](../implementation/13-design-team.md) §6 の案を採る場合は、台帳の YAML から生成器が作る）、`arch.md`・`adr.md`（別の PR）、**IaC のコード**（インフラのリポジトリ。書き方は N41） |
| ④ 確かめる | 検査のプログラム `tools/validate/`（V1〜V8）、`schemas/`（JSON Schema）、チェック結果、L2 の講評、IaC の差分（反映の前に何が変わるか） |
| ⑤ 決める | `CODEOWNERS`、PR のレビュー（承認の記録） |
| ⑥ 反映・還流 | `knowledge/` とタグ、**`db/migrations/`**（版番号つきの SQL）・`db/reference/`（リファレンス値。どちらも [Aurora と Glue への反映](16-aurora-glue.md) §1・§2）、台帳と ER の HTML、task-log・Memory、環境（IaC で反映した状態） |
| ⑦ 運用する | 環境のデータ（状態・ログ・CloudTrail・費用）、調査の記録（原因・対処・予防策）、Issue（障害・改善） |

**図の「汎用版の輪が作る」は、製品のプログラム（API・画面・テスト）を指す。** 直近の流れが作るのはデータモデルと構成の案までだ。プログラムを作る流れは、汎用版の実装のループ（図 A-36）が受け持ち、設計は [インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md) にある。③ の DDL 案を ⑥ の `db/migrations/` へ移す手順も未定だ（確認事項一覧の AR-06-17）。

---

## 2. 近い将来（A-24）の読み方

中央の輪は、投入口から運用・監視まで回り、見つかった異常と改善の候補を次のチケットとして投入口へ戻す。**レビュー・差し戻し・承認も基本は AI が行い、直らないときと例外に当たるときだけ止めて人を呼ぶ**（素案）。工程の切り方と検査の置き方は案だ。

### 2.1 工程ごとの中身

| 工程 | AI がやること | 次へ流す条件（AI のレビューと承認） | 人に回るとき |
|---|---|---|---|
| 投入口 | 仕様のチケット（Issue）を受け、足りない点を問い返す（監視や定期の起動も受ける） | — | 仕様が曖昧で決められない |
| 設計 | データモデル（台帳の差分）・構成・ADR・画面の仕様と IaC を作る（`model-gen`・`arch-gen`） | 設計の検査（機械検査 V1〜V8・別の AI の講評） | 区分（ゴールデン／個別）の確定、会計・権限に関わる設計 |
| 開発 | API・画面・移行を作り、テストも書く | CI（型・lint・単体テスト）と、コードの AI レビュー | AI の差し戻しで直らない |
| テスト | 結合・E2E を動かし、受け入れの条件で判定する | 受け入れ（証拠で判定。ログ・画面） | 受け入れの条件そのものが合わない |
| リリース | Actions が IaC とアプリを本番 AWS（ECS・Aurora）へ反映する。PoC は Vercel（D-12） | 段階反映（少しずつ出し、AI が判定し、悪ければ戻す） | 戻しても直らない。本番環境に触れる IaC の変更（人へ回す範囲は N42。確認事項一覧の AR-06-46） |
| 打鍵 | **Playwright で画面を操作し、録画・画面・ログを残す**。段階反映で一部に出したあと、全体に広げる前に行う案 | — | **人が後から結果を確認する** |
| 運用・監視 | CloudWatch で見張り、AWS Ops Agent が障害を調べて原因・予防策を出し、異常・改善の候補をチケットにする | — | 障害の原因の判断、本番環境の操作の承認（案。N42） |

- 工程の間の関門は 4 つだ。作るのは Claude Code、レビューするのは作り手と別の AI で、観点表で講評する。基準を満たせば AI が承認して次へ流す
- 打鍵を本番で行うか、検証環境で行うかは未決だ（確認事項一覧の AR-06-37）
- 打鍵の結果の確認は、全体への反映を止めない案だ。おかしければ人が差し戻して反映を戻す（確認事項一覧の AR-06-39）
- 直近の「人の受入」（Gherkin の仕様書から作り E2E まで通した物を、人がエビデンスで受け入れる）は、マージの前に置く別の関門だ（[インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md) §6.4）。近い将来に AI の承認へ移すかは未決だ（N33 の候補、確認事項一覧の AR-06-39）
- チームの構成は [インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) にある

### 2.2 人の仕事（図の上段）

担うのは PM・開発担当者・業務の担当だ。誰が何を受け持つかは決めていない。

| 人の仕事 | 中身 | 図の線 |
|---|---|---|
| 知識ベースを整理する | 過去の受託・SES・自社の案件を、顧客を特定しない形で知識にする（過去の受託・SES の業務知識 K9。使ってよい範囲は N31）。AI が出した改善案をチェックして取り込む | 知識ベースへ |
| 次のアプリの仕様と事業を考える | 何を作るか・順番・価格。意図と受け入れの条件を書く（AI が問い返す。グリル） | 投入口へ |
| ループ中の例外を確認・判断する | ラインが止めて呼んだときだけ見る。決めたことは知識に戻す | 例外の呼び出しから |
| 打鍵の結果を確認する | AI が残した録画・画面・ログを見る。おかしければ差し戻す | 打鍵の工程と行き来 |

何が例外に当たるか（案。N33）は [ソフトウェアファクトリーの検討](10-software-factory.md) §5 にある。

### 2.3 知識ベース（図の左）

知識ベースは AWS に置く案だ（オーナー方針）。置くのは製品・過去の案件・開発の仕方・環境の知識で、中身は [AI 駆動開発の将来像](06-ai-driven-future.md) §3.1 の K1〜K11 だ（K10・K11 は案）。

| AWS のサービス | 置くもの（案） | 根拠・未確認 |
|---|---|---|
| Amazon S3 | 過去案件の資料・知識のファイル（YAML・文書） | 置き方は設計していない |
| AWS Glue | Data Catalog にメタデータ（用語・台帳・業務文脈） | データ管理の段階 2〜3。業務文脈の機能は東京で使える（[データの意味の管理](13-data-meaning.md) §5.1） |
| Amazon Aurora | 実物のスキーマ・リファレンス値 | [Aurora と Glue への反映](16-aurora-glue.md) §1・§2 |

- 図の知識ベースから投入口への線は、ループの各工程が、ハーネス（Skill・ルール）を通して要る知識だけを読むことを表す
- 版と承認は GitHub で持ち、Actions で AWS へ同期する。**知識の正本を AWS 側に移すかは決めていない**（定義の原本を GitHub に置くか（N7）の範囲を知識ベース全体に広げるかも未決。確認事項一覧の AR-06-36）

### 2.4 ラインを直すループと土台（図の下段と右の端）

ラインを直すループは、実行の記録から AI が改善案を出し、人が取り込むかを決める流れだ。手順は [ソフトウェアファクトリーの検討](10-software-factory.md) §3、土台の部品（ハーネス・GitHub・ランナーなど）は同書 §2 にある。

---

## 3. 用語

この 4 頁（将来像・本書・ソフトウェアファクトリー・環境と運用）で使う言葉だ。

| 用語 | 意味 |
|---|---|
| **RLS** | Row Level Security（行レベルセキュリティ）。PostgreSQL の機能。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置き、SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない。本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式は Q-03: マルチテナントの分離水準）。表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（[インフラ構成](03-infrastructure.md) §10、[Aurora と Glue への反映](16-aurora-glue.md) §2） |
| ブループリント | 人・AI（Claude Code）・ソリューション（GitHub・AWS）の役割を段階ごとに並べた全体の型（AI 駆動開発のブループリント。図 A-10） |
| 知識（knowledge/） | Claude Code に渡す、業務・データ・アーキ・判断の構造化された情報 |
| メタモデル | 知識どうしのつながり（何が何を指すか）の型。知識のメタモデル（図 A-11） |
| 提案 | Claude Code が作り、PR で出す差分。承認されるまでは正本ではない |
| 還流 | 承認された差分が知識に戻り、次の案件の入力になること |
| 再現テスト | 仕分け結果を伏せて知識から作り直させ、手で書いたものと比べる確かめ方 |
| ソフトウェアファクトリー | 工場とも。定義は [ソフトウェアファクトリーの検討](10-software-factory.md) §1 |
| ループ | AI が「調べる → 変える → 確かめる」を判定基準まで繰り返すこと。1 回の実行は人を待たずに終わる |
| AI の自動ループ | GrowthNow のソフトウェアファクトリー（図 A-24）の中段。工程を回り、運用の結果が次のチケットとして投入口へ戻る周回。工程の中の「作る → レビュー → 承認／差し戻し」（上の「ループ」）とも、ラインを直すループ（外側のループ）とも別 |
| ハーネス | ループを囲む決まりと仕掛け（ルール・Skill・検査・ツールと権限・隔離） |
| トリガー | 人の代わりに実行を始めるきっかけ（Issue のラベル・cron・アラート・PR） |
| ランナー | 1 回の実行に使う使い捨ての環境。記憶を持たない |
| ライト／ダーク | ライトは人がレビューしてからマージ、ダークは条件を満たせば人を通さず自動でマージ（Addy Osmani の呼び方） |
| バックプレッシャー | 任せる量を、安く確実に確かめられる量までに抑えること |
| 理解負債 | コードの量と、人が理解している量の差。テストが通っていてもたまる |
| 打鍵 | 画面を実際に操作して動きを確かめること。近い将来は AI が Playwright で行い、人は結果を確認する（Sae 氏の記事の「打検」＝缶を叩いて中の異常を聞き分ける検査、に近い） |
| グリル | 作り始める前に AI に質問させ、議論してから意図と判定基準を決める進め方（Matt Pocock の grill-me） |
| ラチェット | 定期的に小さな改善（lint 1 件など）を入れ、品質を後戻りさせない仕組み |
| 外側のループ | ラインを直すループ（§2.4） |
| CODEOWNERS | GitHub で、パスごとにレビューする人を決めるファイル |
| ルールセット | GitHub で、main への変更の条件（PR 必須・検査必須など）を決める設定 |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（AI 駆動開発の将来像から分けた） |
| ドキュメント種別 | 調べる頁（将来像の細目。素案。**決まったものではない**） |
| 文書 ID | **AR-09** |
| 元の文書 | **AR-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 図 A-10・A-24 の段階・工程ごとの担当・道具・扱う物と、用語 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [AI 駆動開発の将来像](06-ai-driven-future.md)（元の頁） / [ソフトウェアファクトリーの検討](10-software-factory.md) / [環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) |
