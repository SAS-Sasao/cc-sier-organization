# 10 ソフトウェアファクトリーの検討 — 近い将来のラインの根拠・部品・例外の線引き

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

**目的**: 近い将来の開発の形を決める人が、AI のループを並べて回すライン（ソフトウェアファクトリー）の根拠と部品を見て、意見を出すための頁だ。

**背景**: [2 つのブループリントの読み方](09-blueprint-reading.md) §2 の図 A-24 は素案で、各社の記事の読み取りと筆者の当てはめから作った。その元をここに置く。

**伝えること**:

1. 工場は、AI のループが検査とゲートを通した差分だけを取り込む仕組みだ
2. 差は、ループが読む知識と、ラインを直す仕組みで付く
3. 人へ回すのは例外だけにする案だ（範囲は N33 で未決）。最初は全部を人が見る

## 全体の見取り図

| 見る所 | 問い | いまの案 |
|---|---|---|
| §1 | 何を工場と呼ぶか | チケットを AI のループが判定基準まで回し、工場そのものも記録から直す |
| §2 | 何で作るか | G1〜G2 は GitHub と Claude Code。G3 以降の置き場所は未決（N32） |
| §3 | どこで差が付くか | 製品・過去の案件・開発の仕方の知識と、外側のループ |
| §4 | 何を回すか | 12 種のタスク |
| §5 | 人はどこを見るか | 会計・権限・本番環境の操作などの例外と、打鍵の結果 |
| §6 | どの順で自動にするか | 段 0〜7。信頼が先で、並列は後 |
| §7 | 出来をどう測るか | 合格率・やり直し・費用など。多くは集計していない |

**この頁が扱うのは、目指す形だ。** 作る役とレビューする役を分け、合格の線まで回る汎用版の形は、[AI 駆動開発の将来像](06-ai-driven-future.md) §2 の図 A-36 にある。この頁が足すのは、トリガーでの起動・段階反映・製品の打鍵・指標の集計と、AI だけでの承認だ。確かめていないことは、確認事項一覧の AR-06-20〜31・34・36・38 にある。

---

## 1. ソフトウェアファクトリーとは

本書では、ソフトウェアファクトリー（工場）を次の意味で使う。**人やトリガーが出したチケットを、ハーネスの中の AI のループが判定基準まで回し、検査とゲートを通った差分だけを取り込む仕組み。工場そのものも、実行の記録から直す。**

### 1.1 記事が共通して言うことと、食い違うところ

ベンダーと論者の記事は、次の 5 つで重なる。

| 共通して言われていること | 言っている記事 |
|---|---|
| 詰まるのは生成ではなく**確かめるところ**（人の注意） | OpenAI・Osmani・Cursor・Anthropic |
| 合否は**機械の検査**で決めさせる（lint・構造テスト・実際に操作する E2E・合格線） | OpenAI・Anthropic・Osmani |
| **状態はコンテキストの外**に残す（進捗ファイル・git・追記だけのログ） | Anthropic・Cursor・OpenAI |
| ハーネスは「モデルにできないこと」の仮説なので、**モデルが進めば剥がす** | Anthropic・Cursor |
| **小さく短いループから始める** | Pocock・Osmani・Anthropic・Cursor |

食い違うのは、人のレビューをどこに残すかだ。

| 立場 | 人のレビュー |
|---|---|
| OpenAI | 必須にせず、エージェント同士でレビューさせる（マージを止める関門は最小） |
| Osmani | 判断の要る所は人が見る側に残すべき |
| GitHub | どの段階でも、レビューは利用者の責任 |
| GrowthNow（案） | 会計・監査など判断の要る所を人に残す点で Osmani の側。ただし近い将来は既定を自動で流すので、GitHub の書き方とは異なる（§5） |

### 1.2 出典

次の 14 本だ（2026-12-16 に curl で取得）。ベンダー・論者の 11 本は、原文の全文ではなく引用つきの要点で読んでいる（確認事項一覧の AR-06-30）。各社の数は自己申告だ。

| 出典 | 言っていること（要点） | 本書で使うところ |
|---|---|---|
| Matt Pocock「[Software factory](https://www.aihero.dev/ai-coding-dictionary/software-factory)」（AI Coding Dictionary） | セッションを始めるのが**人ではなくトリガー**。人を外すのは「始める」ところだけでよい。cron 1 本で、レビューできる PR を 1 本出すだけでも工場 | トリガーの考え方。小さく始める |
| Addy Osmani「[Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/)」（2026-07-20） | ループ → ハーネス → ファクトリーの 3 層。高くつくのは**レビューゲート**だけ。人のいないダークは**理解負債**をためる。任せるのは安く確実に確かめられる分まで（**バックプレッシャー**）。認証・課金・公開 API の契約は人が見る側に残す | ライト／ダーク（§5）、外側のループ |
| OpenAI「[Harness engineering](https://openai.com/index/harness-engineering/)」（2026-02-11） | 約 5 か月、手書きのコード 0 行で社内製品を作った（PR 約 1,500 本、当初 3 人）。失敗したら、欠けている能力をエージェントが読めて守れる形にする。AGENTS.md は約 100 行の**目次**、docs/ が正本。レビューの指摘は docs や lint に**昇格**させる | 知識を目次 + 正本で渡す。ルールを強い層に閉じ込める |
| Anthropic「[Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)」（2025-11-26） | 新しいセッションは前の記憶を持たないので、進捗ファイル・git の履歴・機能一覧（JSON）で引き継ぐ。1 回に 1 機能。明示しないと E2E で確かめずに「完了」にする | 状態をコンテキストの外に置く。1 タスクを小さく |
| Anthropic「[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)」（2026-03-24） | 自分の作業を甘く評価するので、**作る役と評価する役を分ける**。評価役は Playwright で実際に操作し、基準ごとに合格線を持つ | 別の AI のレビュー。部品を定期的に見直す |
| Anthropic「[Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)」（2026-04-08） | セッションの記録・ハーネス・サンドボックスを切り離す。認証情報はサンドボックスから届かない所に置く | ランナーに鍵を持たせない（§2） |
| Cursor「[The third era](https://cursor.com/blog/third-era)」（2026-02-26）・「[Cloud Agents](https://cursor.com/blog/cloud-agents)」・「[What we've learned building cloud agents](https://cursor.com/blog/cloud-agent-lessons)」（2026-06-02） | 社内の PR の 35%（後の記事では 40% 超）をクラウドのエージェントが作る。品質を一番左右するのは**完全な開発環境**。長く回し続けるワークフローをやめ、1 タスクで終わる短いものに分けた | Docker で同じ土台を作る。1 実行 = 1 タスク |
| GitHub Docs「[About GitHub Copilot agents](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-github-copilot-agents)」・「[Copilot on GitHub](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github)」 | 自律の 3 段階（一緒に作業 / 任せて待つ / イベントや定期で起動）。1 タスク = 1 ブランチ = 1 PR。agent skills・custom instructions・Memory で知識を持ち越す | 1 タスク = 1 PR。知識を持ち越す仕組み |
| Qiita、KDDI アジャイル開発センター「[AI駆動開発の次の段階: ソフトウェアファクトリー](https://qiita.com/Syoitu/items/9364a0a175893bb15219)」 | Issue のラベル → Actions の workflow → claude-code-action を使い捨ての Ubuntu で実行（Bedrock 東京）。GitHub OIDC で AWS につなぐ。状態は GitHub だけ。人のゲートは 2 か所。人の仕事は「タスクを足す・Skill を直す・部品を足す」 | **GrowthNow に一番近い構成**。技術の組み合わせ（§2） |
| Zenn、qqpann「[ソフトウェアファクトリーとは何か — AI時代の開発ループを設計する](https://zenn.dev/qqpann/articles/software-factory-explained)」 | 要件から完了判定までを再現できる過程。入力・計画・生成・検証・フィードバック・束ね・届け・**メタ改善**の 8 要素。外側のループには承認の境界が要る | 外側のループ（§3）、指標（§7） |
| Zenn、sae_eng「[ソフトウェアファクトリーの作り方について、いま考えていること](https://zenn.dev/sae_eng/articles/1ac3696d2a77e4)」 | エンジニアは「書く」から「決める・確かめる・引き受ける」へ。0〜7 の段。**信頼が先、並列は後**。どれだけ自動になっても**打検**（レビューゲートとマージ後の動作確認）は残る | 段（§6）、人の役目 |

部品の呼び名（タスク・ランナー・チケットトラッカーなど）は、Matt Pocock の用語集（skills）を紹介する Qiita・Zenn（qqpann）の記事から取った。原典は未確認だ。

---

## 2. ラインの部品と、使う技術（案）

G1〜G2 は、いまある GitHub と Claude Code で組む。[AI 駆動開発の将来像](06-ai-driven-future.md) §4 の生成の流れ（`model-gen`・`arch-gen`）は、ラインの中の工程の 1 つになる。

| 部品 | G1〜G2 で使うもの（案） | G3 以降の候補 | 未決・未確認 |
|---|---|---|---|
| チケットソース（仕事が生まれる所） | PM の Issue（案件の入力 K7）、人が始める（グリル）、監視のアラート、定期、PR が出たこと | 顧客改修の画面から起票（[インプリメント設計「顧客からの改修受付」](../implementation/07-change-intake.md)） | — |
| チケットトラッカー（仕事の置き場） | GitHub Issues・Projects・Issue テンプレート。**ラベルでタスクの種類を選ぶ** | — | — |
| Git ホスト（正本と差分） | GitHub（[インプリメント設計「GitHub」](../implementation/03-github.md)） | — | — |
| オーケストレーター（起動・状態・ログ） | GitHub Actions（ラベル・PR・cron で起動） | AWS 上のワークフロー、ベンダーのクラウド実行 | 置き場所（N32 の候補） |
| ランナー（1 回ごとの実行環境） | GitHub が用意する Ubuntu（使い捨て。**記憶を持たない**）。手元は Docker で同じ土台 | AWS 上の自前ランナー（ECS など）。Docker のイメージを共通に | 実行時間の上限・費用は確かめていない |
| エージェント | Claude Code（claude-code-action、Agent SDK でヘッドレス） | Managed Agents（Anthropic のホスト型） | 東京で使えるか・データの置き場所は未確認 |
| モデル | Claude（D-11 は、製品の中の AI エージェントを Claude Code に寄せる決定。開発の側にも当てはめるのは案） | 同じ | 経路（Bedrock 東京か API か）は未決 |
| ハーネス（ループを囲む決まりと仕掛け） | ルール（X-03）・Skill（X-02）・ツールと権限（X-07）・隔離（X-06）・共通の型（[インプリメント設計「プロダクトの標準」](../implementation/05-product-standards.md)） | — | — |
| 検査とレビュー（工程の間のブレーキ） | 機械検査 V1〜V8・型・lint・単体テスト・Playwright の E2E。L2（新しい AI に採点させる）と人の承認（CODEOWNERS・ルールセット） | 観点ごとの複数の AI が承認し、例外だけ人へ（§5）。本番に近いデータでの突き合わせ（移行） | — |
| 打鍵 | — | AI が Playwright で操作し、人は結果を確認する | 本リポジトリでの Playwright は文書の図の撮影（capture-visual）だけで、製品の打鍵には使っていない |
| 知識ベース（ループが読むもの） | GitHub の `knowledge/` | AWS（S3・Glue Data Catalog・Aurora。[2 つのブループリントの読み方](09-blueprint-reading.md) §2.3） | 正本の置き場所は未決（N7 の範囲を広げるかも未決） |
| 記憶・記録・観測 | Issue・PR・Actions のログ・task-log。CloudWatch・CloudTrail（検証環境ができてから） | CloudWatch（[インフラ構成](03-infrastructure.md)） | 集計の仕方は決めていない |
| 外側のループ（ラインを直す） | G2 から（§3） | — | — |
| AWS への認証と秘密情報 | GitHub OIDC（長期の鍵を置かない。Aurora・Glue への入口と経路（図 A-13）と同じ）。ランナーに本番の鍵を渡さない（X-06） | 鍵を外に置き、代理で呼ぶ（Managed Agents の考え方） | — |
| IaC と運用の AI | 検証環境ができてから（[環境のコード化と、運用保守の AI との協業](11-env-and-operation.md)） | 同じ（リリースの工程でアプリと一緒に。結果は投入口へ） | 何で書くか（N41）、使うか・任せる範囲（N42）は未決 |

左の列のうち、チケットトラッカー・Git ホスト・ランナー・エージェントとモデル・記憶と記録は生成の段階 G1 から使う。オーケストレーターとハーネスは G1 から G2 にかけて整え、AI の承認は G3 からだ。

---

## 3. 過去の案件と開発手法をメタデータにして、Skill で回す

**ラインの差は、ループが読む知識と、ラインを直す仕組みで付く。** モデルとツールは他社も同じものを買える。GrowthNow が持てるのは、ERP の知識（K1〜K8）・過去の受託と SES の知識（K9）・開発の仕方の知識（K10。新しく足す案）だ。

| メタデータにするもの | 中身 | 置き場所（案） | どう回すか |
|---|---|---|---|
| 製品の知識（K1〜K8） | 業務・データの型・台帳・判定・アーキ・決定 | `knowledge/` | [AI 駆動開発の将来像](06-ai-driven-future.md) §3・§4 のとおり |
| 過去の案件の知識（K9） | 業務の流れ・用語・判定の決まり・つまずいた点 | `knowledge/past/`（顧客を特定しない形。N31） | Skill が案件の業種・業務で引き、要るものだけ読む |
| 過去の案件の型（K9 に含める案） | 業種・規模・対象業務・使った Skill・やり直しの回数・つまずき | `knowledge/past/cases/*.yaml`（案） | 見積もり（L-04）と計画で、似た案件を項目で引く |
| **開発の仕方の知識（K10・案）** | 工程の Skill・観点表・品質ゲート・繰り返す失敗の型 | Skill は汎用版のリポジトリから写して同期し（ハーネスの配布 X-05。D-20）、観点表とゲートは `knowledge/method/`（案）。案件をまたいだ共有は N34 の候補 | タスクが起動時に読む。振り返りで直す |
| 実行の記録 | どのタスクが・何を読み・何回やり直し・どこで止まり・いくら掛かり・人が何を直したか | task-log・PR・Actions のログ（G1）。集計は Case Bank 型（X-09） | 振り返りタスクの入力 |

**外側のループ**（図 A-24 の下段）は、次の順で回す案だ。**ラインを直すと決めるのは人だ。**

1. タスクが終わるたびに、記録が GitHub に残る（ランナーには残さない）
2. GitHub Actions が一定の期間ごと（週次・PR n 件ごとなどの案）に起動し、Claude Code が PR・Issue・Actions の結果を集計する。繰り返す失敗・止まりやすい工程・費用のかかる工程を拾う
3. AI が改善案を **PR で**出す。Skill を直す・検査を足す・ルールを lint に昇格させる、などだ
4. PM・開発担当者がチェックして取り込む。**検査や権限を弱める変更は人だけができる**
5. 承認された差分が知識と Skill に戻り、次の実行で読まれる

**cc-sier に前例がある**（本リポジトリの実測 2026-12-16）。

| 物 | 数 |
|---|---|
| Skill・Subagent | 16 本（ランタイム 19 本）・19 種 |
| Actions の workflow | 8 本（うち claude-code-action を使うもの 5 本） |
| task-log | 397 件（Git 管理分） |
| Case Bank（domain-tech-collection） | 397 件・失敗の型 4 件 |

図は 3 層、ダイジェストは 2 層のレビューの後に自動マージし、日次の処理は cron で起動している。**一方で、評価が作業の途中で走ると低い点が固定される不具合を経験している。** 記録をそのまま工場の評価に使えるかは、確かめていない。

---

## 4. タスクの一覧（GrowthNow 用・案）

記事の例を GrowthNow に当てはめると、次の 12 種になる。

| # | タスク | 入口 | 出すもの | 人が見るところ（近い将来・案） | 生成の段階 | 関係 |
|---|---|---|---|---|---|---|
| 1 | グリル・要件 | 人が始める | 要件の Issue と受け入れの条件 | 人が書く（仕様） | G1 | 要求ヒアリング L-02・要件定義 L-03 |
| 2 | データモデル（`model-gen`） | Issue のラベル | 台帳の差分・ER・DDL 案 | 例外（区分の確定） | G2 | 基本設計 L-05 |
| 3 | アプリ構成（`arch-gen`） | データモデルの合格 | arch.md・ADR | 例外だけ | G2 | 基本設計 L-05 |
| 4 | 実装（素案は [インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md)） | 設計の合格 | API・画面・テスト | 例外だけ（打鍵の結果は人が見る） | G3 | 実装 L-08・テスト L-09 |
| 5 | テスト・打鍵 | 実装の合格・リリース | 動かした証拠（録画・画面・ログ） | **結果を人が確認** | テストは G2〜、打鍵は G3〜 | 受入判定 L-10・完了判定 X-08 |
| 6 | レビュー・承認 | 工程の成果が出た・PR が出た | 観点表での講評、差し戻しか承認か | 自動（基本は AI が承認。例外だけ人） | G2（講評）・G3（承認） | 設計レビュー L-07・コードレビュー L-11 |
| 7 | ラチェット・定期点検 | 定期（cron） | 小さな改善の PR（いまのルールでの lint の違反を 1 件直すなど） | 自動（ルールを足す・変えるのは #11） | G3 | ルール体系 X-03 |
| 8 | 障害の調査 | 監視のアラート | 原因の報告の Issue（[環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) §2） | 例外（原因の判断・復旧の操作の承認） | 直近（検証環境ができてから。読み取りだけ）〜 | 監視・障害対応 L-15 |
| 9 | 顧客改修 | 顧客の依頼 | 変更の PR | 例外だけ（契約に触れるものは人） | G3 以降 | 顧客改修受付 L-18 |
| 10 | 移行 | 請負・受託の案件 | 変換と突き合わせ | 突き合わせの結果を人が確認 | G3 以降 | — |
| 11 | 振り返り（自己改善） | 一定の期間ごと | 集計と改善案の PR（§3） | **改善案を人がチェック** | G2 | 記録と学習 X-09 |
| 12 | 文書・図 | 変更に合わせて | HTML・図 | 自動 | G1 | 文書の生成 L-16・図の生成 L-17 |

---

## 5. ブレーキ — 人へ回す例外と、自動で流すもの

近い将来の既定は**自動で流す**ことだ（案）。作り手と別の AI がレビューし、差し戻すか承認して、人を通さずにマージする。Osmani の呼び方では、既定がダーク、例外がライトに当たる。

| | 人へ回す（例外・案。範囲は N33） | 自動で流す（既定・案） |
|---|---|---|
| 変更 | 区分の確定・会計・税・電子帳簿保存法・権限・テナント分離・公開 API の契約・**検査とルールを弱める変更**・**本番環境の操作**（復旧の操作、本番に触れる IaC の反映。範囲は N42） | 左のどれにも当たらない変更（文言・画面・公開 API の契約を変えない API の追加・テスト・文書と図・lint の修正など） |
| 状態 | 判定基準を満たせない・AI の差し戻しで直らない・予算を超える | — |
| 理由 | 誤りが監査や顧客のデータに及ぶ | 検査が安い・回数が多い・ごまかしにくいものから任せる（Osmani の 3 条件） |

- **任せる量は、確かめられる量までにする**（バックプレッシャー）。例外の呼び出しがたまったら、入口（トリガー）を絞る
- **理解負債をためない。** 人はコードの差分ではなく、仕様・計画・打鍵の結果・例外を読む（Osmani の「2,000 行の差分より 200 行の計画」）

---

## 6. 自動化の段（0〜7）と生成の段階 G1〜G3

**信頼が先で、並列は後だ。** 段 5〜7 を先に入れると、レビュー待ちと理解負債が人のところにたまる。段 0〜7 は Sae 氏の記事の分け方で、**生成の段階 G との対応は筆者の当てはめだ。**

| 段 | 中身 | GrowthNow でやること（案） | G |
|---|---|---|---|
| 0 | 意図と判定基準を先に決める | Issue テンプレート（K7）に判定基準の欄 | G1 |
| 1 | 人が全部読む | いまの ERP 文書（すべてオーナーがマージ） | G1 |
| 2 | AI が自分で確かめる | 証拠を出す検証の Skill（X-08） | G1 |
| 3 | ミスを強い層に閉じ込める | 設計 > 型 > lint・CI > テスト > 文書の順に。機械検査 V1〜V8 | G2（V1〜V3 は G1 から） |
| 4 | レビューの観点を狭める | 観点表 + 別の AI のレビュー（L2） | G2 |
| 5 | 条件付きの自動マージ | 自動で流す既定の変更だけ（§5）。cc-sier の図・ダイジェストはここまで来ている | G3 |
| 6 | 並列で回す | 複数のランナー・worktree | G3 |
| 7 | トリガーで回る | Issue のラベル・cron・監視 | G3（監視のアラートからの調査だけは、検証環境ができたときから読み取りで始める案） |

生成の段階 G3 の入り口は全部を人が見るところから始め、自動の検査で足りると分かった種類から外す。

---

## 7. ラインの出来を測る

いまの記録で出せるのは合格率とやり直しの回数で、費用と漏れた欠陥は記録していない。

| 指標 | 中身 | いまの記録 |
|---|---|---|
| 1 回目の合格率 | 最初の実行で検査とレビューを通った割合 | task-log の l0・l1・l2 のやり直し回数から出せる |
| 最終の合格率・やり直しの回数 | 何回で通ったか | 同上 |
| 所要時間・費用 | 実行の時間とトークン | 記録していない（コスト管理 X-10） |
| 人の介入 | 人が直した・差し戻した回数 | PR のレビューから数えられる（集計していない） |
| 誤合格・漏れた欠陥 | マージ後に見つかった不具合 | 記録していない |
| レビュー待ち | 人の承認を待つ PR の数と時間 | 数えられる（集計していない） |

---

## 8. 採らない案

| 案 | 判断（案） |
|---|---|
| 全部ダーク（例外も人を通さない） | 採らない。会計・監査に関わる誤りを、人が誰も読まずに出すことになる |
| 1 つのエージェントに全部を任せる | 採らない。タスクを小さく分け、流れ（グラフ）をライン側が持つ（Osmani）。1 実行を 1 タスクで終わる短いものにする（Cursor） |
| 過去の案件を似た文で検索する | 採らない。項目で引く（[AI 駆動開発の将来像](06-ai-driven-future.md) §7.1 と同じ） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（AI 駆動開発の将来像から分けた） |
| ドキュメント種別 | 理解する頁（素案の根拠。**決まったものではない**） |
| 文書 ID | **AR-10** |
| 元の文書 | **AR-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 近い将来のラインの定義と出典・部品と技術・知識の回し方・タスク・例外の線引き・自動にする順・測り方 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [AI 駆動開発の将来像](06-ai-driven-future.md)（元の頁） / [2 つのブループリントの読み方](09-blueprint-reading.md) / [環境のコード化と、運用保守の AI との協業](11-env-and-operation.md) / [システムインプリメント設計](../system-implementation-design.md) |
