# 30 — 生産管理の業務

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
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産管理の業務</text>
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

**目的**: 製造業の現場を知らない人が、業務側でもエンジニア側でも、生産管理は何を決める仕事か、作り方の違いで仕事がどう変わるかをつかむ頁である。

**背景**: GrowthNow の生産管理は、あるべき姿を一から書く比重が高い（§4.1）。そのための言葉をそろえる。中身は一般論で、既存の生産管理アプリの中身も、顧客の工場の実際も見ていない（[確認事項一覧](../verification-items.md) の LB-30-2・3）。

**伝えること**:

1. 生産管理は、作る作業そのものではなく、「何を・いつ・いくつ作るか」を決めて、そのとおりに進むよう調整する仕事である
2. 注文を受けてから、どこから作り始めるか（生産形態）で、仕事の中身も必要な機能も変わる
3. GrowthNow がどの生産形態を相手にするかは未決である（N35）。決まらないと、必要な機能の一覧が書けない

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2.1・§2.2 | 何が難しいか。需要を掴んでから原価を出すまでの 8 つの工程（図 B-04） |
| §2.3 | 4 つの生産形態の違い（図 B-05） |
| §2.4〜§2.6 | 手配の 2 つの流儀、在庫の 3 段階、外注にかかる法律 |
| §2.7 | 現場でよく聞く困りごと |
| §3 | 業務を 4 種類のデータで言い直すと、ずれが「差」として出せること |
| §4 | GrowthNow で決めること。生産形態（N35）、在庫の置き場所（Q-40）、購買の扱い（Q-31）、会計の置き場所（Q-39）、何を見せるか（Q-06）、法令対応の範囲（Q-04） |
| §6 | 生産管理の 4 頁が共通に使う出典 |

続きは、だれが・いつ・何をするかが [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md)、システムの機能が [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md)、言葉の意味が [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) にある。

---

## 1. ひとことで

**現場が動けるように段取りを付け、ずれたら直すのが生産管理だ。** 作るのは製造現場だが、現場が動けるのは「材料が揃っている」「何をどの順で作るかが指示されている」からだ。

JIS（日本産業規格）の定義では、決められた**品質（Q）・原価（C）・数量と納期（D）**で生産するために、
**需要予測・生産計画・生産実施・生産統制**を行う活動とされている（JIS Z 8141）。

---

## 2. 業務の視点

### 2.1 何が難しいのか

製品を 1 つ作るのに部品が 50 点要るとする。**49 点が揃っていても、1 点が届かなければ組み立てられない。**
かといって、早く・多く手配すれば在庫が積み上がり、置き場所とお金が寝る。遅く・少なく手配すれば、欠品で製造が止まり、納期に遅れる。

生産管理は、この板挟みの中で次の 3 つを決め続ける。

| 問い | 決める中身 |
|---|---|
| **何を** | どの製品・部品を作るか、買うか |
| **いつ** | いつ着手し、いつ完成させるか。材料はいつまでに要るか |
| **いくつ** | 注文の数か、まとめた数か。不良を見込んで多めにするか |

さらに、部門ごとに望むことが違う。

| 部門 | 望むこと | 生産管理への要求 |
|---|---|---|
| 営業 | 顧客の希望納期で出したい | 「割り込みで先に作ってほしい」 |
| 製造 | 段取り替え（作る物を替えるときの準備）を減らして効率よく作りたい | 「同じ物をまとめて作らせてほしい」 |
| 経理 | 在庫を減らしたい | 「売れる分だけ作ってほしい」 |
| 購買 | まとめて安く買いたい | 「早めに確定数量がほしい」 |

**全員の言い分が同時には通らない。** 生産管理は調整役であり、その判断材料として数字（在庫・負荷・進捗）が要る。

### 2.2 業務の流れ

**需要を掴んでから原価を出すまで、8 つの工程が部門をまたいで進む。**

**図 B-04** 生産管理の業務の流れ。横の帯が担当する部門で、番号の順に左から右へ進む。太い枠が生産管理の仕事、破線がずれを計画へ戻す道を表す。

<!-- diagram:b-04 -->

<svg viewBox="0 -28 1084 590" class="fit" data-name="14" role="img" aria-label="生産管理の業務の流れ。営業が需要を掴み、生産管理が生産計画と所要量計算を行い、購買・外注の手配と製造指示に分かれ、製造が作って実績を記録し、品質・倉庫が検査して入庫し、出荷する。製造の実績は経理の原価計算へ流れる。製造の途中でずれが出たら、生産管理の計画へ戻る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB04" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="8" width="1084" height="80" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="8" width="118" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,39.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="88" width="1084" height="110" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="88" width="118" height="110" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,134.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="198" width="1084" height="80" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="198" width="118" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,229.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="278" width="1084" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="278" width="118" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,309.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="358" width="1084" height="80" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="358" width="118" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,389.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="438" width="1084" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="438" width="118" height="80" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,469.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M146 48 L160 48" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M216 78 L216 158 L240 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M352 158 L372 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M484 158 L504 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M484 158 L494 158 L494 238 L504 238" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M616 158 L627 158 L627 318 L638 318" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M616 238 L627 238 L627 318 L638 318" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M750 318 L761 318 L761 398 L772 398" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M884 398 L926 398 L926 78" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M982 48 L1003 48" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M694 348 L694 478 L930 478" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M1042 478 L1061 478" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB04)"/>
  <path d="M694 288 L694 106 L296 106 L296 128" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aB04)"/>
  <text x="31" y="53" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">営業</text>
  <text x="31" y="148" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="31" y="243" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="31" y="323" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">製造</text>
  <text x="31" y="403" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">品質・倉庫</text>
  <text x="31" y="483" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経理</text>
  <rect x="160" y="18" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="216" y="44" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">需要を掴む</text>
  <text x="216" y="61" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・内示・予測</text>
  <circle cx="166" cy="14" r="9" fill="var(--text)"/>
  <text x="166" y="18.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="240" y="128" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="296" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産計画</text>
  <text x="296" y="162.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いつ・いくつ</text>
  <text x="296" y="179.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">作るか</text>
  <circle cx="246" cy="124" r="9" fill="var(--text)"/>
  <text x="246" y="128.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="372" y="128" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="428" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">所要量計算</text>
  <text x="428" y="162.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">何がいくつ</text>
  <text x="428" y="179.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">足りないか</text>
  <circle cx="378" cy="124" r="9" fill="var(--text)"/>
  <text x="378" y="128.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="504" y="208" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="560" y="225" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">購買・外注</text>
  <text x="560" y="243" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">の手配</text>
  <text x="560" y="260" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">買う・外に出す</text>
  <circle cx="510" cy="204" r="9" fill="var(--text)"/>
  <text x="510" y="208.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="504" y="128" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="560" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造指示</text>
  <text x="560" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社内で作る</text>
  <circle cx="510" cy="124" r="9" fill="var(--text)"/>
  <text x="510" y="128.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="638" y="288" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="694" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造と記録</text>
  <text x="694" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">着手・完了・</text>
  <text x="694" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">不良を記録</text>
  <circle cx="644" cy="284" r="9" fill="var(--text)"/>
  <text x="644" y="288.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="772" y="368" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="828" y="394" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査・入庫</text>
  <text x="828" y="411" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">合否と保管</text>
  <circle cx="778" cy="364" r="9" fill="var(--text)"/>
  <text x="778" y="368.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="870" y="18" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="926" y="35.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">出荷</text>
  <text x="926" y="52.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">倉庫・営業</text>
  <text x="926" y="69.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">以後は販売管理</text>
  <circle cx="876" cy="14" r="9" fill="var(--text)"/>
  <text x="876" y="18.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="930" y="448" width="112" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="986" y="474" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">原価計算</text>
  <text x="986" y="491" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計の仕訳へ</text>
  <circle cx="936" cy="444" r="9" fill="var(--text)"/>
  <text x="936" y="448.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <circle cx="138" cy="48" r="8" fill="var(--text)"/>
  <circle cx="1012" cy="48" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1012" cy="48" r="5" fill="var(--text)"/>
  <text x="812" y="471" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">実績（材料・時間・完成数）</text>
  <circle cx="1070" cy="478" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1070" cy="478" r="5" fill="var(--text)"/>
  <text x="495" y="100" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ずれを見つけて計画へ戻す（生産統制）</text>
  <text x="10" y="544" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="540" r="9.5" fill="var(--text)"/><text x="59" y="544.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">下の表の番号</text>
  <circle cx="173.0" cy="540" r="8" fill="var(--text)"/>
  <text x="188" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="251.0" cy="540" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="251.0" cy="540" r="5" fill="var(--text)"/>
  <text x="266" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="320.0" y="532" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="352" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">太い枠 = 生産管理の仕事（ほかは隣の業務）</text>
  <path d="M618.88 540 L652.88 540" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aB04)"/>
  <text x="658.88" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕事の流れ</text>
  <path d="M736.88 540 L770.88 540" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aB04)"/>
  <text x="776.88" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻り</text>
</svg>

<!-- /diagram:b-04 -->

この 8 つを 26 工程に開き、「だれが・いつ・何を見て・何を残すか」まで並べたものが [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) だ。

| # | 工程 | 何を決める・何をする | 出てくるもの |
|---|---|---|---|
| 1 | 需要を掴む | 確定した注文（受注）、まだ確定していない予告（内示）、売れる見込み（需要予測） | 受注・内示・予測 |
| 2 | 生産計画 | 製品をいつ・いくつ作るか | 生産計画 |
| 3 | 所要量計算 | 製品を作るのに、どの部品・材料がいつ・いくつ要るか。在庫を引いた不足分はいくつか | 手配の案（作る物・買う物の一覧） |
| 4 | 手配 | 不足分を **買う**（購買）／**外に作ってもらう**（外注）／**社内で作る**（製造指示） | 注文書、製造指示書 |
| 5 | 製造と記録 | 指示どおりに作り、**着手・完了・使った材料・かかった時間・不良の数**を記録する | 作業実績 |
| 6 | 検査・入庫 | 合否を判定し、合格品を倉庫に入れる | 検査記録、入庫 |
| 7 | 出荷 | 顧客へ出す。ここから先は販売管理の範囲 | 出荷、売上 |
| 8 | 原価計算 | その製品を作るのにいくらかかったかを計算する | 製造原価 → 会計の仕訳 |

2 の生産計画は、JIS では期間の長さで 3 段に分けている。

| 計画 | 決めること |
|---|---|
| 大日程計画 | 月別の生産量。日程の親になる長期の計画 |
| 中日程計画 | 部門別の生産予定 |
| 小日程計画 | 日々の作業予定 |

#### 計画どおりには進まない — 生産統制

上の 1〜8 は一直線に見えるが、実際は **5 の途中で必ずずれる**（機械が止まる、材料が遅れる、不良が出る、急ぎの注文が入る）。
ずれを見つけて、2 の生産計画と 3 の所要量計算をやり直すのが生産管理の日常だ。
ずれを見つけて直す仕事を**生産統制**と呼び、JIS は次の活動を定義している。

| 活動 | 見るもの | JIS の定義（要約） |
|---|---|---|
| **進捗管理**（進度管理・納期管理） | 時間 | 仕事の進行状況を把握し、日々の進み具合を調整する |
| **余力管理**（工数管理） | 能力 | 工程や作業者ごとに、いまの負荷と能力を把握し、作業を再配分して均衡させる |
| **現品管理**（現物管理） | 物 | 資材・仕掛品・製品が、どこに・いくつあるかを確実に把握する |

> **生産管理の仕事の大半は、計画を立てることより、ずれた計画を直すことだ。**
> システムの要件を考えるときも「計画を作れるか」より「ずれに気づけるか・直せるか」のほうが効く。

### 2.3 生産形態で仕事が変わる

「生産管理」とひとくくりにされるが、**何を作っている会社かで、仕事の中身がまったく違う。**
最初に見るべき軸は「**注文を受けてから、どこから作り始めるか**」だ。

**図 B-05** 生産形態と、注文を受ける位置。「注文」の印より左が見込みで先に済ませる工程、右が注文を受けてからの工程だ。

<!-- diagram:b-05 -->

<svg viewBox="0 -28 1084 364" class="fit" data-name="14" role="img" aria-label="生産形態の比較。設計、材料の調達、部品の加工、組立、出荷の 5 段階のうち、見込生産は組立までを注文の前に済ませ、受注生産は材料の調達まで、受注仕様組立は部品の加工までを先に済ませる。個別受注設計は注文を受けてから設計を始める。注文の位置が右にあるほど、顧客が待つ時間は短く、売れ残る危険は大きい。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB05" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M172 4 H314 L323 21 L314 38 H172 L181 21 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M318 4 H460 L469 21 L460 38 H318 L327 21 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M464 4 H606 L615 21 L606 38 H464 L473 21 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M610 4 H752 L761 21 L752 38 H610 L619 21 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M756 4 H898 L907 21 L898 38 H756 L765 21 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="46" width="1084" height="54" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="104" width="1084" height="54" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="162" width="1084" height="54" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="220" width="1084" height="54" rx="4" fill="var(--bg2)" stroke="none"/>
  <text x="8" y="25" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産形態</text>
  <text x="249.5" y="26" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設計</text>
  <text x="395.5" y="26" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">材料の調達</text>
  <text x="541.5" y="26" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">部品の加工</text>
  <text x="687.5" y="26" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">組立</text>
  <text x="833.5" y="26" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出荷</text>
  <text x="918" y="25" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">先に持っておくもの</text>
  <text x="8" y="70" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">見込生産</text>
  <text x="8" y="88" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">MTS</text>
  <rect x="176" y="52" width="556" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="454" y="77.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">見込みで先に済ませる</text>
  <rect x="780" y="52" width="122" height="42" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="841" y="77.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文を受けてから</text>
  <rect x="735" y="63" width="42" height="20" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="756" y="77.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">注文</text>
  <text x="918" y="78" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">製品の在庫</text>
  <text x="8" y="128" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">受注生産</text>
  <text x="8" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">MTO</text>
  <rect x="176" y="110" width="264" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="308" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">見込みで先に済ませる</text>
  <rect x="488" y="110" width="414" height="42" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="695" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文を受けてから</text>
  <rect x="443" y="121" width="42" height="20" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="464" y="135.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">注文</text>
  <text x="918" y="136" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">材料の在庫</text>
  <text x="8" y="186" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">受注仕様組立</text>
  <text x="8" y="204" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CTO</text>
  <rect x="176" y="168" width="410" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="381" y="193.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">見込みで先に済ませる</text>
  <rect x="634" y="168" width="268" height="42" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="768" y="193.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文を受けてから</text>
  <rect x="589" y="179" width="42" height="20" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="610" y="193.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">注文</text>
  <text x="918" y="194" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">部品・ユニットの在庫</text>
  <text x="8" y="244" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別受注設計</text>
  <text x="8" y="262" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ETO</text>
  <rect x="196" y="226" width="706" height="42" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="549" y="251.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文を受けてから</text>
  <rect x="151" y="237" width="42" height="20" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="172" y="251.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">注文</text>
  <text x="918" y="252" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">持たない</text>
  <text x="8" y="304" text-anchor="start" font-size="14" font-weight="700" fill="var(--muted)">← 注文が左にあるほど: 顧客が待つ時間は長いが、売れ残る危険は小さい</text>
  <text x="1076" y="304" text-anchor="end" font-size="14" font-weight="700" fill="var(--muted)">右にあるほど: 待つ時間は短いが、売れ残る危険は大きい →</text>
</svg>

<!-- /diagram:b-05 -->

| 形態 | 注文が来る前に済ませておくこと | 管理の中心 | 主な困りごと |
|---|---|---|---|
| **見込生産**（MTS） | 製品を作って在庫しておく | 需要予測と在庫 | 作りすぎ・欠品 |
| **受注生産**（MTO） | 設計と、材料の調達まで | 納期と進捗 | 割り込みで計画が崩れる |
| **受注仕様組立**（CTO） | 共通の部品・ユニットを作っておく | 仕様の組み合わせと部品在庫 | 仕様違いの部品が足りない |
| **個別受注設計**（ETO） | 何もない。注文ごとに設計から始める | 案件ごとの原価と納期 | 設計変更で手配がやり直しになる |

1 つの会社に複数の形態が混ざることも多い。
4 分類の名前と英語の呼び名は Microsoft Dynamics 365 のドキュメントに拠っている（§6）。**表と図で「注文の前にどこまで済ませるか」を 1 か所に置いたのは、こちらの整理だ。** 実際の境目は会社と製品によって違う。
JIS は大きく**見込生産**（市場の需要を見越して作り、不特定の顧客に出す）と
**受注生産**（顧客が定めた仕様の製品を作る）の 2 つに分けている。

ほかにも軸がある。

| 軸 | 分類 | 説明（JIS） |
|---|---|---|
| 作り方 | 個別生産 | 個々の注文に応じて、その都度 1 回限りの生産を行う |
| | ロット生産 | 品種ごとに生産量をまとめて、複数の製品を交互に生産する |
| | 連続生産 | 同一の製品を一定期間続けて生産する |
| 品種と量 | 多種少量 / 中種中量 / 少種多量 | 多くの種類を少しずつ作るか、少ない種類を大量に作るか |

もう 1 つ、**組立型かプロセス型か**という違いがある。

| | 組立型（ディスクリート） | プロセス型 |
|---|---|---|
| 作り方 | 部品を組み合わせる | 原料を混ぜる・反応させる |
| 数え方 | 個数 | 重さ・容量 |
| 元に戻せるか | 分解できる | 戻せない |
| 特有の事情 | 部品点数が多い | **1 回の製造で複数の製品が同時にできる**（連産品・副産物）。ロットごとに品質が違う |

> **「どの生産形態を相手にするか」を決めずに生産管理システムは設計できない。**
> 必要な機能が形態ごとに違うためだ（[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §2.3）。

### 2.4 手配の考え方は 2 通りある

部品や材料を「どの単位でまとめて手配するか」には、大きく 2 つの流儀がある。

| | MRP 方式 | 製番管理方式 |
|---|---|---|
| 考え方 | **品目ごと**に必要数をまとめ、在庫を引いて不足分を手配する | **注文（製造番号）ごと**に、必要な物すべてに同じ番号を付けて手配する |
| 向く形態 | 見込生産・繰り返し生産。部品を複数の製品で共用する | 個別生産、小ロットの生産 |
| 長所 | 在庫を共用できるので無駄が少ない | 「この注文の物がどこまで進んだか」「いくらかかったか」が追いやすい |
| 短所 | ある部品が**どの注文のためのものか**が見えにくい | 注文ごとに手配するので、共通部品でも在庫を融通しにくい |

製番管理方式は JIS に定義があり、個別生産のほか、品種ごとの月間生産量が少ない（ロットサイズの小さい）ロット生産で用いられることが多いとされている。
両方を混ぜる運用を掲げる製品もあり、競合の GEN は「MRP と製番のハイブリッド運用」を公開している（[ERP 入門「世の中の ERP と GrowthNow の差別化」](06-erp-landscape.md) §2.3）。

### 2.5 在庫は 3 種類ある

販売管理で「在庫」と言えば売り物（製品）のことだが、製造業の在庫は 3 段階ある。

| 在庫 | 中身 | 誰が見るか |
|---|---|---|
| **原材料** | 買ってきたまま、まだ手を付けていない物 | 購買・生産管理 |
| **仕掛品**（しかかりひん） | 作り始めたが、まだ完成していない物 | 製造・生産管理 |
| **製品** | 完成して、売れる状態の物 | 営業・倉庫・生産管理 |

（JIS は在庫を「原材料、仕掛品、半製品及び製品」と定義している。**半製品**は、途中段階だがそのまま売ることもできる物を指すのが一般的な用法だ。この説明は JIS の定義ではない。）

> **仕掛品は数えにくい在庫だ。** 倉庫ではなく工場の中にあり、工程が進むたびに姿も価値も変わる。
> 「在庫が合わない」という問題の多くはここで起きる。

### 2.6 外に作ってもらう（外注）には法律がかかる

製造の一部を他社に委託することを外注と呼ぶ。発注側と受注側の規模に差がある場合、
**中小受託取引適正化法（取適法）**の対象になる。旧称は下請代金支払遅延等防止法（下請法）で、
改正法が **2026 年 1 月 1 日に施行**されている。

| 発注側の義務 | 条文 | 内容 |
|---|---|---|
| 発注内容の明示 | 第 4 条 | 委託したら**直ちに**、給付の内容・代金の額・支払期日・支払方法などを、書面または電磁的方法で示す |
| 支払期日 | 第 3 条 | 物を受け取った日から**60 日以内**で、できる限り短い期間に定める。検査をするかどうかは問わない |
| 支払遅延の禁止 | 第 5 条 | 支払期日を過ぎて払わないことを禁じる。**手形の交付も、これに含まれる** |
| 記録の作成と保存 | 第 7 条 | 給付・受領・支払などを記録した書類または電磁的記録を作成し、保存する |

対象になるかは、資本金または従業員数で決まる（第 2 条。たとえば従業員 300 人を超える法人が、300 人以下の事業者に製造を委託する場合）。

> 外注の発注データに「いつ示したか」「いつ受け取ったか」「いつ払うか」を持たないシステムは、この法律への対応を人手に頼ることになる。
> インボイスや電帳法（[ERP 入門「インボイス制度と電子帳簿保存法」](04-invoice-denchoho.md)）と同じく、**法令がデータ項目を決める**例だ。

### 2.7 現場でよく聞く困りごと

一般に、生産管理の現場では次のような声が出る。

| 困りごと | 背景 |
|---|---|
| 「進捗が分からない」 | 進捗が紙や口頭でしか伝わっていない |
| 「納期を即答できない」 | 負荷と材料の状況を 1 か所で見られない |
| 「材料 1 つで止まった」 | 所要量の計算と在庫の数字が合っていない |
| 「帳簿と現物が合わない」 | 実績の入力が遅れる・漏れる。仕掛品が数えられていない |
| 「原価が月末まで不明」 | 原価が締め処理のあとでしか出ない |
| 「表計算が無いと回らない」 | 計画や進捗が担当者個人の表計算ファイルにある |

> **これは一般論で、GrowthNow の顧客に聞いた結果ではない**（[確認事項一覧](../verification-items.md) の LB-30-2）。

---

## 3. エンジニアの視点

### 3.1 業務を 4 種類のデータで言い直す

§2 の業務は、データとしては次の 4 種類に分けられる。**性質が違うので、同じ扱いをしてはいけない。**

| 種類 | 中身 | 例 | 更新のされ方 |
|---|---|---|---|
| **定義**（マスタ） | 何を、どう作るか | 品目、部品表、工程の順序、設備 | たまに変わる。**いつから有効かを持つ**（[ERP 入門「マスタと履歴」](03-master-rireki.md)） |
| **計画** | これから作る・買う予定 | 生産計画、手配の案 | **計算で作られ、何度も作り直される** |
| **実績** | 実際に起きたこと | 着手・完了、使った材料、作業時間、不良 | **追記のみ**。あとから書き換えない |
| **残高** | その結果としての今の状態 | 在庫数、仕掛りの金額 | 実績から導かれる。直接は書き換えない |

> **販売管理との一番の違いは「計画」だ。** 販売管理の伝票は人が入力した事実だが、
> 生産管理の計画は**システムが計算して作り、条件が変わるたびに作り直す**。
> 「昨日の計画」と「今日の計画」が違うのは不具合ではなく仕様だ。

### 3.2 主な登場データ

| データ | 業務での呼び名 | 何を表すか |
|---|---|---|
| 品目 | 製品・部品・材料 | 作る物、買う物、使う物のすべて |
| 部品表 | BOM、部品構成表 | 親の品目 1 つを作るのに、子の品目がいくつ要るか |
| 工順 | 工程表、ルーティング | どの工程を、どの順に、どの設備で、何分かけて行うか |
| 需要 | 受注・内示・予測 | 外から来る「いつ・いくつ要る」 |
| 計画オーダ | 手配の案 | 計算で出た「いつ・いくつ作る／買う」。まだ確定していない |
| 製造指図 | 製造指示、製造オーダ | 確定した「これを、いつまでに、いくつ作れ」 |
| 購買発注 | 注文 | 確定した「これを、いつまでに、いくつ納めてほしい」 |
| 実績 | 日報、作業報告 | 指図に対して実際に起きたこと |
| 在庫移動 | 入出庫 | 物が、どこから・どこへ・いくつ動いたか |

これらが機能としてどう組み合わさるかは [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) で扱う。

### 3.3 業務の「ずれ」はデータの「差」として現れる

§2.2 で、生産管理の仕事の大半はずれを直すことだと書いた。システムから見ると、ずれは 2 つのデータの差だ。

| ずれ | 比べるもの |
|---|---|
| 納期遅れ | 指図の完成予定日 ⇔ 実績の完了日 |
| 作りすぎ・不足 | 指図の数量 ⇔ 実績の完成数 |
| 材料の使いすぎ | 部品表の数量 × 完成数 ⇔ 実績の消費数 |
| 時間のかかりすぎ | 工順の標準時間 × 完成数 ⇔ 実績の作業時間 |
| 在庫の不一致 | 帳簿の在庫数 ⇔ 棚卸しで数えた数 |

**左右の両方がデータとして残っていなければ、差は出せない。** 計画を上書きして消してしまう設計では、
「当初の予定に対してどうだったか」に答えられなくなる。

### 3.4 よくある失敗

| 失敗 | 結果 |
|---|---|
| 単位を 1 つしか持たない | 買うときは「箱」、使うときは「個」、在庫は「kg」。換算を持たないと数が合わない |
| 部品表を上書きで直す | 過去の指図が「当時どの部品で作ったか」を再現できない |
| 在庫数を直接書き換えられる | なぜその数になったかを追えない。棚卸しの差の原因が分からない |
| 実績を後でまとめて入力 | 在庫と進捗が常に古い。計算した手配が現実とずれる |
| 計画と実績を上書きで持つ | §3.3 の差が出せない |

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 生産管理は、あるべき姿を一から書く比重が高い

GrowthNow の生産管理は、ほかのアプリと要件定義の進め方が違う。根拠はアプリごとの出来上がり（D-08: 各モジュールはどこまでできているか）で、[事前整理の計画](../pre-project-plan.md) §2.4 にある。

- HCM・販売管理は、いまの仕組み（As-Is）を出発点にして、足りないところを足す
- **生産管理は、出発点にできる部分が少ない。あるべき姿（To-Be）を一から書く比重が高い**

この頁と [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) は、あるべき姿を書くための言葉をそろえる資料だ。

### 4.2 最初に決めるべきは「どの生産形態を相手にするか」

§2.3 のとおり、形態で必要な機能が変わる。決まらないと必要な機能の一覧（成果物 C-1）が書けず、MRP を作るのか製番管理を作るのかも決まらない。

決めることは 2 つで、どちらも [未決事項台帳](../open-questions.md) §4 の候補にある。

- 対象にする生産形態はどれか（N35）
- 根拠になる「既存 830 社のうち製造業は何社で、どの形態か」（N36）。現状クラウドサービスが何のサービスかという問い（Q-15）と根が同じだ

### 4.3 在庫は生産管理の中に置けない

製品の括り方（D-09）で、MDM（ERP と HCM が共有する層）には、マスタだけでなく在庫情報のようなトランザクションも含めると決まっている。
在庫は販売・生産・店舗の 3 つが見るためだ。ただし**MDM にどこまで上げるかは未決**（Q-40）で、物理的な置き場所も仮置きだ。
§2.5 の 3 種類の在庫を当てはめると、次の問いが出る。

| 在庫 | 見るモジュール | MDM に上げるか |
|---|---|---|
| 製品 | 販売・生産・店舗 | 上げる（製品の括り方（D-09）の例がこれ） |
| 原材料 | 生産（と購買） | **決まっていない** |
| 仕掛品 | 生産だけ | **決まっていない** |

これは、MDM にどこまで上げるか（Q-40）の具体例だ。原材料と仕掛品を生産管理の中に残すと、
「全データを保有」の分析（在庫の総額、滞留）で 2 か所を見ることになる。

### 4.4 購買が対象外だと、生産管理は半分しか動かない

§2.2 の 3〜4 のとおり、所要量計算の出力の片方は「買う物の一覧」だ。
**購買・在庫を対象にするかは未決**だ（Q-31）。

| 購買が… | 生産管理から見ると |
|---|---|
| 対象に入る | 手配の案をそのまま注文にできる |
| 対象外 | 手配の案を**外の仕組みへ渡す連携**が要る。納入予定を**受け取る連携**も要る |

### 4.5 原価は会計の仕訳になる

§2.2 の 8 で出た製造原価は、会計の仕訳になる（[ERP 入門「会計の基本」](02-kaikei.md)、[ERP 入門「ERP とは何か」](01-erp-toha.md) の図「仕訳の出どころ」）。
会計・勤怠・経費・明細をどの群に置くかは未決だ（Q-39。勤怠と経費は既存のサービスを使う。D-27）。決まるまでは、ブループリント原本の 4 群のまま、会計を独立の群に仮置きする。**渡す相手が決まらないので、原価の仕訳の形も決められない。**

### 4.6 「データドリブン」は実績を取ることから始まる

§3.3 のとおり、分析できるのは**記録された実績だけ**だ。そして実績の記録は現場の手間だ。

| 粒度 | 取るもの | 分かること | 現場の負担 |
|---|---|---|---|
| 1 | 指図ごとの完成数だけ | 何がいくつできたか | 小 |
| 2 | 1 ＋ 工程ごとの着手・完了 | どの工程で止まっているか、工程ごとの所要時間 | 中 |
| 3 | 2 ＋ 作業者・設備ごとの時間、材料の実消費、不良の理由 | 原価の内訳、稼働率、不良の原因 | 大 |

**「BI ツール不要」で何を見せるか（Q-06）を決めると、現場に何を入力させるかが決まる。** 逆順では決まらない。

### 4.7 外注の法令対応は後から足しにくい

§2.6 の取適法は、発注データに日付と条件の項目を要求する。電帳法・インボイスにどこまで対応するか（Q-04）と同じ種類の論点だが、
**Q-04 の範囲に取適法は入っていない**。外注を機能として持つなら、同じ場で扱う必要がある。

---

## 5. 用語（業務用語 ↔ 技術用語）

この頁に出てきた言葉の意味と注意は、[ERP 入門「生産管理の用語集」](33-seisan-yogo.md) にまとめた。

「在庫」と「現品」のような似た言葉の違いも、同じ頁の「まぎらわしい言葉の見分け」にある。

---

## 6. 出典

**生産管理の 4 頁が共通に使う出典を、ここにまとめた。** 右の列は、どの頁の何に使ったかを示す。「業務」はこの頁、「機能」は [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md)、「フロー」は [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md)、「用語集」は [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) を指す。1 つの頁だけが使った出典と、一次情報の無い記述の一覧は、それぞれの頁の出典の章にある。

| 出典 | 取得方法 | どの頁の、何に使ったか |
|---|---|---|
| [JIS Z 8141:2001](https://kikakurui.com/z8/Z8141-2001-01.html)（生産管理用語） | kikakurui.com の転載を curl で原文取得（46,227 字）。**旧版**。現行の 2022 年版は未確認 | **業務**: 生産管理・生産計画・見込生産・受注生産・個別／ロット／連続生産・製番管理方式・進捗管理・余力管理・現品管理・在庫・歩留りの定義。**機能**: MRP・独立需要品目・従属需要品目・総所要量・正味所要量・有効在庫（式）・ペギング・MRP II・部品表のストラクチャ型とサマリー型の定義。**フロー**: 日程計画（月別・部門別・日々）、進捗管理、作業伝票の種類（作業票・出庫票・移動票・検査票）、内示、棚卸し。**用語集**: 印「J」の語 |
| [MS Learn 製造の概要](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) | Production process overview。curl で原文取得（13,718 字、英語版） | **業務**: 生産形態の 4 分類（Make to stock / Make to order / Configure to order / Engineer to order）。**機能**: 製造指図の段階と各段階で起きること、先引き・後引き、原価の 3 要素、評価方式。**フロー**: 指図のリリース・着手・完了報告・終了という状態と、品質検査・入庫がそのあとに続くこと。**用語集**: 印「D」の語 |
| [MS Learn 部品表](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom) | Bills of materials and formulas。curl で原文取得（11,163 字、英語版） | **業務**: プロセス型の連産品・副産物。**機能**: 部品表の階層・版・承認・種類、指図作成時の展開。**用語集**: 印「D」の語 |
| [MS Learn 工順](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/routes-operations) | Routes and operations。curl で原文取得（26,477 字、英語版）。冒頭の概要部分だけを読んだ | **機能**: 工順の構成要素（順序・資源・段取り時間と加工時間・原価の計算方法）。**用語集**: 印「D」の語 |
| [MS Learn 原価管理](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/cost-management-home-page) | Cost management home page。curl で原文取得（3,971 字、英語版） | **機能**: 原価管理の方針（在庫評価の方式）。**用語集**: 印「D」の語 |
| [MS Learn BC 製造](https://learn.microsoft.com/en-us/dynamics365/business-central/production-manage-manufacturing) | Manufacturing overview（Business Central）。curl で原文取得（4,707 字、英語版） | **機能**: 実績の 4 種類、製造機能の範囲（計画・日程・実行・分析、外注、品質、原価）。**用語集**: 印「D」の語 |
| [ISA-95 紹介](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) | ISA-95 Standard（ISA 公式）。curl で原文取得（14,765 字）。**規格本文ではなく紹介ページ** | **機能**: ISA-95 の階層と、レベル 3・4 の間を扱うこと。**用語集**: 印「I」の語 |
| [e-Gov 取適法](https://laws.e-gov.go.jp/law/331AC0000000120) | e-Gov 法令検索: 昭和三十一年法律第百二十号。法令 API で条文を取得（11,715 字）。施行日 2026-01-01 は API の改正情報による | **業務**: 題名・施行日・第 2〜5 条・第 7 条。**機能**: 第 3・4・5・7 条。**フロー**: 外注先への明示と、受け取りから 60 日以内の支払期日（第 3・4 条）。**用語集**: 印「法」の語 |
| [GEN 生産管理](https://www.gen-square.com/seisan/) | クラウド生産管理システム GEN。curl で原文取得（5,382 字。2027-01-01 に、世の中の ERP と GrowthNow の差別化と同じ数え方で数え直した） | **業務**: 「MRP と製番のハイブリッド」。**機能**: GEN の生産管理の機能。**用語集**: 「構成表」「製造指示」という呼び名（機能の頁で確認した内容） |

Microsoft Learn の日本語版は機械翻訳で用語が崩れていたため（かんばんが別の語になる等）、英語版を根拠にした。

この頁だけの出典と、一次情報の無い記述は次のとおりだ。

| 出典 | 対象 |
|---|---|
| [未決事項台帳](../open-questions.md) | D-08 / D-09 / Q-04 / Q-06 / Q-15 / Q-31 / Q-39 / Q-40 |
| 一次情報なし。モデルの知識と、こちらの整理に基づく記述 | §2.1 の部門間の板挟み、§2.2 の 8 工程の並べ方と「必ずずれる」「仕事の大半はずれを直すこと」 |
| 同上 | §2.3 の表の「注文が来る前に済ませておくこと」「管理の中心」「困りごと」と図の注文の位置、組立型／プロセス型の表（連産品・副産物を除く） |
| 同上 | §2.4 の長所・短所、§2.5 の表、§2.7、§3 全体 |


---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 文書 ID | **LB-30** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方）。製造業の現場を知らない人を想定 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ERP 入門「学習ロードマップ」](00-curriculum.md) / [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) / [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) / [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) / [ERP 入門「会計の基本」](02-kaikei.md) / [未決事項台帳](../open-questions.md) |
