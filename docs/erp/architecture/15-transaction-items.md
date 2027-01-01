# 15 取引の仕分けと項目 — どの取引を共通にするかと、取引テーブルの列のそろえ方

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [データモデル](../architecture/04-data.md)から分けた頁。図では、元の文書を太い枠で示す。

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
  <rect x="518" y="138" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">データモデル</text>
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

**目的**: 業務とデータ設計の担当が、どの取引を複数のアプリの共通にし、どれを即時の API で扱い、取引テーブルの列をどうそろえるかを決めるための頁である（素案）。

**背景**: 在庫のように 2 つ以上のアプリが書く取引は、正本をどれか 1 つのアプリに置けない。また、アプリごとにテーブルを作ると、同じ意味の列が別の名前や型で増える。

**伝えること**:

1. 取引 23 件を洗い出し、共通 6・共通の候補 3・個別 14 に分けた。候補の与信・操作の記録（N22）と承認（N3）は未決である
2. 同期 API（呼んだ側が結果を待つ呼び出し）にするのは、操作の応答の中で答えが要る「即時」の 7 件だけとする案である。「即時」と「分」を分ける時間の線は未決である（N20）
3. 取引テーブルは、上ほど汎化（共通の列の型）、下ほど個別の 3 段でそろえる素案である。列の名前と意味をそろえ、物理の表は各アプリに置く案を推す

## 全体の見取り図

**図 A-18** 取引の時間の線引き

取引を、どれだけ遅れてよいかの 4 段に左から並べた。段ごとに、区分ごとの取引と件数を置き、下に方式を示す。TR の番号は §4 の一覧の番号、図の中の「一覧」は [エンティティの一覧](14-entity-list.md) を指す。

<!-- diagram:a-18 -->

<svg viewBox="0 -28 1084 584" class="fit" data-name="14" role="img" aria-label="取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）は在庫の照会・引当・移動・ロット、採番、与信の確認と消費（候補）、承認の受付（候補）で、同期 API。分は伝票の連結、操作の記録（候補）、受注の確定、出荷の確定でイベント。時間は請求・発注・受入・POS の売上・仕訳・入金と消込・経費精算でイベント（会計へは仕訳ゲートウェイの 1 経路）。日次以降は製造の実績・所要量計算の結果・勤怠の締め・給与の確定で、定時の処理・ファイルか締めのイベント。評価は他のアプリに出ないので段に入れていない。線 1〜3 の位置は案。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aLAT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bLAT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H255 L264 23 L255 46 H0 L9 23 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M276 0 H531 L540 23 L531 46 H276 L285 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M552 0 H807 L816 23 L807 46 H552 L561 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M828 0 H1075 L1084 23 L1075 46 H828 L837 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="276" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="552" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="828" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <line x1="266" y1="72" x2="266" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <line x1="542" y1="72" x2="542" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <line x1="818" y1="72" x2="818" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M128 322 L128 356" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aLAT)"/>
  <path d="M404 322 L404 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <path d="M680 322 L680 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <path d="M956 322 L956 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <text x="134" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">即時</text>
  <text x="134" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作の応答の中（目安 1 秒）</text>
  <text x="410" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分</text>
  <text x="410" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">数分のうちに他で見えればよい</text>
  <text x="686" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">時間</text>
  <text x="686" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">当日のうちに</text>
  <text x="958" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">日次以降</text>
  <text x="958" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締め・計画の単位</text>
  <text x="266" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 1（案）</text>
  <text x="542" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 2（案）</text>
  <text x="818" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 3（案）</text>
  <rect x="6" y="82" width="244" height="80" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="14" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通</text>
  <text x="14" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">在庫の照会・引当・移動（TR-01〜03）</text>
  <text x="14" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ロット・シリアルの記録（TR-04）</text>
  <text x="14" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">採番（TR-71）</text>
  <rect x="6" y="170" width="244" height="98" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="14" y="188" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の候補</text>
  <text x="14" y="206" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">与信の確認・消費（TR-13）</text>
  <text x="14" y="223" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　一覧では個別（P12）</text>
  <text x="14" y="240" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">承認の受付（TR-72）</text>
  <text x="14" y="257" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　一覧では要判断（N3）</text>
  <rect x="282" y="82" width="244" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="290" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通</text>
  <text x="290" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">伝票の連結（TR-70）</text>
  <rect x="282" y="136" width="244" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="290" y="154" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の候補</text>
  <text x="290" y="172" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">操作の記録（TR-73）</text>
  <text x="290" y="189" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　エンティティの一覧に無い</text>
  <rect x="282" y="208" width="244" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="290" y="226" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別</text>
  <text x="290" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">受注の確定（TR-10）</text>
  <text x="290" y="261" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">出荷の確定（TR-11）</text>
  <rect x="558" y="82" width="244" height="132" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別</text>
  <text x="566" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">請求（TR-12）</text>
  <text x="566" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">発注・受入（TR-20・21）</text>
  <text x="566" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">POS の売上（TR-40）</text>
  <text x="566" y="169" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕訳の計上（TR-60）</text>
  <text x="566" y="186" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入金・消込（TR-61）</text>
  <text x="566" y="203" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">経費精算（TR-62）</text>
  <rect x="834" y="82" width="244" height="98" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="842" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別</text>
  <text x="842" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">製造の実績（TR-30）</text>
  <text x="842" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">所要量計算の結果（TR-31）</text>
  <text x="842" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">勤怠の締め（TR-50）</text>
  <text x="842" y="169" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">給与の確定（TR-51）</text>
  <rect x="0" y="356" width="256" height="70" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="128" y="387" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">同期 API（参照・更新）</text>
  <text x="128" y="404" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB／ハブが受ける</text>
  <rect x="276" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="404" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">イベント（確定のあと）</text>
  <text x="404" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox で送り、</text>
  <text x="404" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受け側で重複を除く</text>
  <rect x="552" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="680" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">イベント</text>
  <text x="680" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計へは仕訳ゲートウェイの</text>
  <text x="680" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 経路（システム構成の規則 1）</text>
  <rect x="828" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="956" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">定時の処理・締めのイベント</text>
  <text x="956" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">定時の処理・ファイル</text>
  <text x="956" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締めのイベント。件数と合計を照合</text>
  <text x="6" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">評価（TR-52）は、他のアプリに出ないので段に入れていない。線の位置と各取引の置き場所は案。</text>
  <rect x="756.16" y="437" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="788.08" y="450.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N20</text>
  <text x="10" y="482" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="470" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通（正本はデータ HUB。D-13）</text>
  <rect x="287.68" y="470" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="319.68" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通の候補（一覧では個別・要判断、または無い）</text>
  <rect x="613.68" y="470" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="645.68" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別（正本は発生元のアプリ）</text>
  <path d="M50 504 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="90" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐ（操作の中で呼ぶ）</text>
  <path d="M240 504 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="280" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後で（確定のあと・定時）</text>
  <text x="442" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 枠の中の全部が相手</text>
  <text x="1078" y="520" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="529" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="529" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="529" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="544.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="529" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="544.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="762.92" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <rect x="815.36" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="529" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="529" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-18 -->

共通にした取引を、どこで受け・どこに置くかは [データの置き場所と管理](05-data-future.md) §1、同期 API の技術は [サービス HUB の作り方](12-service-hub.md) §4 にある。

---

## 1. 言葉の定義

本書の「共通トランザクション」は、2 つ以上のアプリが書く取引に、処理の途中で最新の値を読む取引を足した、広い意味で使う。

| 言葉 | 本書での意味 |
|---|---|
| **共通トランザクション** | 2 つ以上のアプリが**書く**、または処理の途中で**最新の値を読む**取引。正本をどれか 1 つのアプリに置けない。**[データモデル](04-data.md) §3.1 の定義（2 つ以上のアプリが書く）より広く**、在庫の照会（TR-01）のように処理の途中で最新の値が無いと進めないものも含む |
| 個別トランザクション | 正本が発生元のアプリにある取引。他のアプリには、確定したあとで知らせる |
| **サービス HUB** | アプリ同士を直接つながずに済ませるための**中継点**（ハブ＆スポーク） |
| **データ HUB** | **唯一の正式データ**（SoR） |
| ハブ | `hub` スキーマ（マスタ管理ハブ）。本書で「ハブ」とだけ書いた所はこれを指す。2 つの HUB にどう分けるかは未決である（N27。[データの置き場所と管理](05-data-future.md) §1.0） |
| SoE / SoR | System of Engagement（利用者とのやりとりの系）/ System of Record（正式な記録の系）。オーナーの「SOE 系」をこう解釈した（未確認） |
| 同期 API | 呼んだ側が結果を待つ呼び出し。在庫の引当のように、答えが無いと操作が先に進めないもの |
| イベント | 確定した事実を後から知らせる仕組み。送る側は待たない（[システム構成](02-system.md) §2） |

個別の取引も、確定したものはデータ HUB へ同期する。正本はアプリのまま（D-14）で、送るのは業務ロジックの結果だけである（D-15）。2 つの HUB が何を持つか、いつ同期するか、[システム構成](02-system.md) のどの層に当たるかは、[データの置き場所と管理](05-data-future.md) §1.0 にある。

---

## 2. 7W2H — 取引テーブルの項目（カラム）を整理する枠

7W2H は取引の一覧表の列ではなく、**取引テーブルが持つ項目（カラム）の整理**に使う（オーナー方針）。**How much はお金（金額）、How はそれ以外の「どのくらい」（数量・時間・件数）** である。

| 項目 | 何の列か | 列の例 | 汎化した列（§6 の取引ヘッダ・明細） |
|---|---|---|---|
| Who | 誰が・誰と | 起票者・承認者・取引先・担当 | 当事者と役割（ヘッダ） |
| What | 何の | 品目・サービス・取引の種類 | 品目（明細）・種類（ヘッダ） |
| When | いつ | 発生日時・計上日・納期・基準日 | 日付の組（ヘッダ） |
| Where | どこで | 拠点・倉庫・店舗・チャネル | 場所（ヘッダ） |
| Why | なぜ | 取引の区分・理由・元の取引 | 事由と元の取引（ヘッダ。連結は X8） |
| **FromWhere** | どこから | 移動元の場所・支払元の口座・売り手 | 移動元（明細） |
| **ToWhere** | どこへ | 移動先の場所・入金先の口座・買い手 | 移動先（明細） |
| **How** | **どのくらい（お金以外）** | 数量・単位・時間（勤怠）・件数 | 量と単位（明細） |
| **How much** | **いくら（お金）** | 単価・金額・税・通貨 | 金額の組（明細） |

§4 の取引の一覧は、この枠を使わず「起こす人・対象・きっかけ・場所・目的・発生元・連携先・頻度」の言葉で書く。

---

## 3. 時間で線を引く（案）

リアルタイムかどうかは、許容する遅れの時間で線を引く（オーナー方針）。線の位置は案で、未決である（リアルタイムの線をどこに引くか〈N20〉）。取引ごとの段は図 A-18 にある。

| 段 | 許容する遅れ | 例 | 方式 |
|---|---|---|---|
| **即時** | **操作の応答の中**（目安 1 秒）。他のアプリの最新の値が無いと、操作が先に進めないか、二重に約束してしまう | 在庫の引当、与信の確認、採番 | **同期 API**（サービス HUB が受ける） |
| 分 | 数分のうちに他で見えればよい | 受注の確定を生産が見る、伝票の連結 | イベント（確定のあと。Outbox で送る） |
| 時間 | 当日のうちに | 請求・仕訳・入金 | イベント（会計へは仕訳ゲートウェイの 1 経路。[システム構成](02-system.md) §2.1 規則 1） |
| 日次以降 | 締め・計画の単位 | 勤怠の締め、給与、製造原価、所要量計算 | 定時の処理・ファイル（件数と合計を照合）、または締めのイベント（会計へは仕訳ゲートウェイ経由） |

**線は 3 本ある。** 線 1（即時と分の間）が「同期 API にするかどうか」を分け、線 2・線 3 は使うイベントの種類と監視のしかたを分ける。

> **「1 秒」「数分」は案**である（画面の応答として待てる長さが目安）。線 1 を緩める（「数分」も同期 API にする）と、同期 API の数と、ハブが止まったときに止まる操作が増える。

---

## 4. 取引の一覧

取引 23 件の中身と判定が、TR の番号で引ける。アプリの範囲は [アーキテクチャ全体像](00-overview.md) §3 の製品構成（ERP〈販売・生産・店舗・購買〉/ 会計 / HCM / 勤怠・経費・明細の 4 群と 2 つの HUB）による。このうち次の 2 つは**仮に入れた**ものである。

- 購買（購買・在庫は対象か〈Q-31〉）
- 会計の群と、勤怠・経費・明細の群（会計・勤怠・経費・明細をどの群に置くか〈Q-39〉）。勤怠と経費は既存のサービスを使う（D-27）。TR-50・TR-62 の方式は案で、既存のサービスとの連携のしかたが決まったら見直す

### 4.1 起こす人・対象・きっかけ・場所・目的

起こす人の「店舗スタッフ」は、GrowthNow を契約した会社の店舗の人である。[アーキテクチャ全体像](00-overview.md)の図 A-01 の「社員・店舗スタッフ」（GrowthNow を作る側の人）とは別である。

| ID | 取引 | 起こす人 | 対象 | きっかけ | 場所 | 目的 |
|---|---|---|---|---|---|---|
| TR-01 | 在庫の照会 | 営業・店舗スタッフ・生産計画 | 品目 × 場所の利用できる数（在庫 − 引当） | 受注入力・接客・計画のたび | 本社・店舗・EC（想定） | 約束できる数を知る |
| TR-02 | 在庫の引当 | 営業・店舗スタッフ・生産計画 | 受注・取り置き・製造指図に在庫を割り当てる | 受注・指図の確定時 | 本社・店舗・工場 | 同じ在庫を二重に約束しない |
| TR-03 | 在庫の移動 | 倉庫・店舗・製造現場 | 入庫・出庫・移動・棚卸の差異 | 出荷・受入・製造・販売・棚卸のたび | 倉庫・店舗・工場 | 残高を 1 つに保つ |
| TR-04 | ロット・シリアルの記録 | 倉庫・製造現場 | 受入・製造で付く番号と、どの移動に付いたか | 受入・製造のたび | 倉庫・工場 | 回収・品質問題で辿る |
| TR-10 | 受注の確定 | 営業・顧客（EC） | 受注明細 | 受注のたび | 本社・EC | 売る約束を記録する |
| TR-11 | 出荷の確定 | 倉庫 | 出荷明細 | 出荷のたび | 倉庫 | 売上計上の起点 |
| TR-12 | 請求 | 経理・営業事務 | 請求書・売掛 | 締め日 | 本社 | 代金を受け取る |
| TR-13 | 与信の確認・消費 | 営業 | 取引先ごとの与信枠の残り | 受注のたび（入金で戻る） | 本社 | 枠を超えて売らない |
| TR-20 | 発注 | 購買担当 | 発注明細 | 所要・補充のたび | 本社 | 仕入先に頼む |
| TR-21 | 受入 | 倉庫 | 受入明細 | 入荷のたび | 倉庫 | 受け取りと検収 |
| TR-30 | 製造の実績（原価） | 製造現場 | 指図ごとの完成数・使った部材 | 工程の完了のたび（原価は締め） | 工場 | 原価と在庫を確定する |
| TR-31 | 所要量計算の結果 | 生産計画 | 発注・製造の提案 | 日次・週次 | 本社 | 足りない部材を先に手当てする |
| TR-40 | POS の売上 | 店舗スタッフ・顧客 | レシートの明細 | レジのたび | 店舗 | 店舗の売上を記録する |
| TR-50 | 勤怠の締め | 従業員・労務担当 | 勤務実績・残業・休暇 | 月次の締め | 全拠点 | 給与を計算する |
| TR-51 | 給与の確定 | 労務担当 | 給与・法定福利費 | 月次 | 本社 | 人件費を会計に載せる |
| TR-52 | 評価 | 上長・人事 | 評価結果 | 期ごと | 全拠点 | 処遇を決める |
| TR-60 | 仕訳の計上 | 会計（自動）・経理 | 仕訳 | 各アプリの確定を受けて | 本社 | 帳簿をつける |
| TR-61 | 入金・消込 | 経理 | 入金と請求の突き合わせ | 入金のたび | 本社 | 売掛を消す |
| TR-62 | 経費精算 | 従業員 | 経費の申請・精算 | 随時 | 全拠点 | 立替を払う |
| TR-70 | 伝票の連結 | 自動 | 元の伝票 ↔ 先の伝票 | 確定イベントのたび | — | 受注から仕訳まで辿る |
| TR-71 | 採番 | 自動 | 全社 ID・伝票番号 | 登録のたび | — | 番号を重複させない |
| TR-72 | 承認の受付 | 申請者・承認者 | 申請と承認経路（組織から決まる） | 申請のたび | 全拠点 | 職務分離・統制 |
| TR-73 | 操作の記録 | 自動 | 誰が・いつ・何をしたか | 操作のたび | — | 監査・電子帳簿保存法の訂正削除履歴 |

### 4.2 発生元・連携先・頻度と判定

「区分」の列の I・O・P・X の番号は、[エンティティの一覧](14-entity-list.md)（表の中では「一覧」）の番号である。

| ID | 発生元 | 連携先 | 記録と連携のしかた | 頻度 | 許容する遅れ | 区分 | 方式 |
|---|---|---|---|---|---|---|---|
| TR-01 | 販売・店舗・生産 | ハブ（在庫） | 参照 | 多い（書き込みより多い） | **即時** | 共通（一覧の I13 を読む） | **同期 API（参照）**。[システム構成](02-system.md) §3 の配信方式の段階 1 では `hub` スキーマの直接読みでもよい（どちらにするかは Q-33: 配信方式） |
| TR-02 | 販売・店舗・生産 | ハブ（在庫） | 更新 | 多い。人気の品目に同時に集中 | **即時** | 共通（I14。置き場所は未決〈N5: 引当をどのサービスが行うか〉。ここではハブに置く前提） | **同期 API（更新）** |
| TR-03 | 販売・購買・生産・店舗 | ハブ（在庫） | 追記のみ（データの置き場所と管理 §2.3） | 多い | **即時** | 共通（I13） | **同期 API（記録）** |
| TR-04 | 購買・生産 | ハブ（在庫） | 追記（TR-03 と同じ記録に付ける） | 中 | **即時** | 共通（I4・仮） | **同期 API（記録）** |
| TR-10 | 販売 | 生産（計画）・ハブ（連結） | 販売に記録し、確定をイベントで出す | 多い | 分 | 個別（P15） | イベント |
| TR-11 | 販売 | 会計・ハブ（連結）。在庫は TR-03 | 同上 | 多い | 分 | 個別（P15） | イベント |
| TR-12 | 販売 | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別（P15） | イベント |
| TR-13 | 販売（使う）・会計（入金で戻す。TR-61） | ハブ（与信） | 使うときは同期で更新、戻すときは入金のイベント | 中 | **即時**（使うとき） | **共通の候補**（一覧では P12 与信限度が個別・販売） | **同期 API（更新）** |
| TR-20 | 購買 | ハブ（連結）・会計 | 購買に記録し、確定をイベントで出す | 中 | 時間 | 個別（P16） | イベント |
| TR-21 | 購買 | 会計。在庫は TR-03 | 同上 | 中 | 時間 | 個別（P16） | イベント |
| TR-30 | 生産 | 会計。引当・在庫は TR-02・TR-03 | 原価は締めでイベント | 中 | 日次以降 | 個別（I15） | イベント（締め） |
| TR-31 | 生産 | 購買 | 定時の処理で渡す | 少（まとめて） | 日次以降 | 個別 | 定時の処理 |
| TR-40 | 店舗 | 会計（集計）。在庫は TR-03 | 店舗に記録し、集計をイベントで出す | 多い | 時間 | 個別（I16） | イベント |
| TR-50 | HCM（勤怠。群の扱いは Q-39 で未決） | HCM（給与） | 締めで渡す | 中 | 日次以降 | 個別（O18。HCM の中） | 定時の処理 |
| TR-51 | HCM | 会計 | 仕訳ゲートウェイ経由 | 少 | 日次以降 | 個別（O18） | イベント |
| TR-52 | HCM | 出ない | HCM の中 | 少 | — | 個別のみ | — |
| TR-60 | 仕訳ゲートウェイ | 会計 | イベントを受けて記録（システム構成 §2.1 規則 1） | 多い | 時間 | 個別（X12） | イベント |
| TR-61 | 会計 | 販売（請求の状態）・ハブ（与信を戻す） | 確定をイベントで出す | 中 | 時間 | 個別 | イベント |
| TR-62 | 経費（群の分け方は Q-39） | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別 | イベント |
| TR-70 | 全アプリ | ハブ（連結） | 確定イベントから作る（追記のみ） | 多い | 分 | 共通（X8） | イベント |
| TR-71 | 全アプリ | ハブ | 更新 | 多い | **即時** | 共通（システム構成 §2） | **同期 API** |
| TR-72 | 全アプリ | ハブ（承認） | 更新 | 中 | **即時**（受付） | **共通の候補**（一覧では O15 承認経路が要判断。N3: 承認を共通の仕組みにするか） | **同期 API** |
| TR-73 | 全アプリ | ハブ（記録） | 追記 | 多い | 分 | **共通の候補（一覧の 63 件に無い）** | イベント |

> **「頻度」は業務の性質からの想定**である（[確認事項一覧](../verification-items.md) の AR-05-16）。同期 API の性能の要求は、テナントあたりの件数とピーク時の同時実行数で決まる。

---

## 5. 仕分けの結果

23 件のうち共通は 6 件で、候補の 3 件を共通にするかは未決である（N22・N3）。

| 区分 | 件数 | 取引（ID） | 方式 |
|---|---|---|---|
| **共通** | **6** | 在庫の照会・引当・移動・ロット（TR-01〜04）、伝票の連結（TR-70）、採番（TR-71） | 即時の 5 件は同期 API、TR-70 はイベント |
| **共通の候補** | **3** | TR-13 与信、TR-72 承認、TR-73 操作の記録 | 即時の 2 件は同期 API、TR-73 はイベント |
| 個別（連携あり） | 13 | TR-10〜12、TR-20・21、TR-30・31、TR-40、TR-50・51、TR-60〜62 | イベント 11、定時の処理 2 |
| 個別のみ | 1 | TR-52 | — |
| **計** | **23** | | **同期 API 7 / イベント 13 / 定時の処理 2 / なし 1** |

**エンティティの仕分けとの違い**

[データモデル](04-data.md) §3.4 では、共通トランザクションは 4 件である。本書の 6 件は、その 4 件に、在庫の照会（読む側）と採番を足したものである。候補の与信と承認は、一覧では個別（P12・O15）だが、複数のアプリが処理の途中で使うため候補にした。表の「一覧」は [エンティティの一覧](14-entity-list.md) を指す。

| 取引 | エンティティの仕分けでの扱い | 取引の仕分けでの扱い | 理由 |
|---|---|---|---|
| TR-01〜04・70 | 共通トランザクション 4 件（I4・I13・I14・X8） | そのまま共通（TR-02〜04、TR-70）。I13 を「読む」側を TR-01 として分けた | 参照と更新で、API の性質（性能・止まったときの影響）が違うため |
| TR-71 | 採番は [システム構成](02-system.md) §2 の同期 API | 共通（TR-71） | 一覧はエンティティを並べた表で、採番は取引の側で拾った |
| TR-13 | P12 与信限度は個別（販売。会計は読むだけ） | **与信の消費（使った額）を共通の候補に**（TR-13） | 限度額（ルール）と使った額で、書くアプリが違う（下の箇条） |
| TR-72 | O15 承認経路は個別（要判断。N3） | 承認の受付を共通の候補に（TR-72） | N3（共通の承認の仕組みを作るか）と同じ問い。**N3 で決める** |
| TR-73 | — | 操作の記録を共通の候補に（TR-73） | 一覧の 63 件に無い。監査と電子帳簿保存法の訂正削除履歴で、全アプリが書く（共通にするかは N22） |

**与信を共通の候補にした理由**

- 限度額（ルール）は販売が決めるが、使った額は受注（販売）で増え、入金（会計）で減る
- **会計が「読むだけ」という一覧の判定（P12）と食い違う**ため、限度と消費を分けて持つかを、与信の消費と操作の記録を共通にするか（N22）で決める

**会計へ渡す取引はすべてイベントである。** 仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路という [システム構成](02-system.md) §2.1 規則 1 を変えていない。

---

## 6. 取引テーブルの項目と汎化（素案）

7W2H（§2）で列の組を決め、**上ほど汎化、下ほど個別**の 3 段でそろえる。

### 6.1 なぜ汎化するか

アプリごとにテーブルを作ると、**同じ意味の列が別の名前・別の型で増えていく**（例: 受注日・発注日・出荷日・計上日）。データ HUB（[データの置き場所と管理](05-data-future.md) §1.0）で全社の取引を 1 か所に集めるとき、列の意味がそろっていないと、集めたあとで読み替えの表が要る。

**図 A-22** 取引テーブルの汎化（素案）

上から、共通の取引ヘッダ・明細、4 つの種類、各アプリの個別の表の順に読むデータモデル図（ER 図）である。三角の付いた線は「下の表は上の表の列をすべて持つ」、鳥の足は 1 対 多を表す。

<!-- diagram:a-22 -->

<svg viewBox="0 -28 1562 734" class="fit" data-name="14" role="img" aria-label="取引テーブルの汎化の素案の ER 図。上は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態。直さず追記）と取引明細（What・FromWhere・ToWhere・How はお金以外の量・How much はお金）が 1 対 多。残高は取引の集計、伝票の連結は元と先の取引を結ぶ。中の段は約定・移動・金銭・記録の 4 種で、上の列を引き継ぎ固有の列を足す。下は各アプリの個別の表で、約定は受注・発注・引当・与信の消費、移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aTXM" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bTXM" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1214" height="204" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="0" y="376" width="380" height="152" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="394" y="376" width="380" height="152" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="788" y="376" width="380" height="210" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="1182" y="376" width="380" height="152" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <path d="M540 92 L674 92" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1204 60 L1270 60" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aTXM)"/>
  <path d="M190 248 L190 226 L607 226 L607 204" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M584 248 L584 226 L607 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M978 248 L978 226 L607 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1372 248 L1372 226 L607 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M190 376 L190 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M584 376 L584 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M978 376 L978 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1372 376 L1372 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="12" y="21" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">取引 — すべての取引が持つ列の組（7W2H）。汎化（共通の型・論理）の素案</text>
  <rect x="10" y="32" width="530" height="148" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="11" y="33" width="528" height="25" rx="3" fill="var(--bg2)"/><line x1="10" y1="58" x2="540" y2="58" stroke="var(--muted)" stroke-width="1"/>
  <text x="275" y="50" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引ヘッダ（1 件の取引に 1 行）</text>
  <text x="19" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">取引 ID（全社 ID）・テナント・取引の種類</text>
  <text x="19" y="95" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Who 当事者（起票者・承認者・取引先）と役割</text>
  <text x="19" y="114" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">When 発生日時・計上日・基準日</text>
  <text x="19" y="133" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Where 拠点・倉庫・店舗・チャネル</text>
  <text x="19" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Why 事由（区分・理由）・元の取引</text>
  <text x="19" y="171" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">状態（未確定 → 確定 → 取消）。直さず追記</text>
  <rect x="674" y="32" width="530" height="129" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="675" y="33" width="528" height="25" rx="3" fill="var(--bg2)"/><line x1="674" y1="58" x2="1204" y2="58" stroke="var(--muted)" stroke-width="1"/>
  <text x="939" y="50" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引明細（1 件の取引に複数行）</text>
  <text x="683" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">What 品目・サービス</text>
  <text x="683" y="95" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">FromWhere 移動元（場所・口座・相手）</text>
  <text x="683" y="114" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ToWhere 移動先（場所・口座・相手）</text>
  <text x="683" y="133" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">How 数量・単位・時間（お金以外の量）</text>
  <text x="683" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">How much 金額・単価・税・通貨（お金）</text>
  <text x="607" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">1 対 多</text>
  <path d="M547 98 L547 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 86 L664 92 L674 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="1270" y="32" width="292" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1416" y="61.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">残高（取引の集計）</text>
  <text x="1416" y="78.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫・売掛・与信の残り・休暇の残</text>
  <text x="1416" y="95.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引から計算し、直接は書かない</text>
  <rect x="1270" y="126" width="292" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1416" y="152.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伝票の連結（X8）</text>
  <text x="1416" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">元の取引 ↔ 先の取引</text>
  <text x="1416" y="186.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注 → 出荷 → 請求 → 仕訳を辿る</text>
  <text x="1242" y="53" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">集計</text>
  <text x="607" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">下の 4 種は、この列の組をそのまま引き継ぎ、種類に固有の列だけを足す</text>
  <rect x="0" y="248" width="380" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1" y="249" width="378" height="25" rx="3" fill="var(--bg2)"/><line x1="0" y1="274" x2="380" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="190" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">約定（約束）</text>
  <text x="9" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">相手との約束。状態が進む</text>
  <text x="9" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: Who・What・How・How much</text>
  <text x="9" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 納期・有効期限</text>
  <rect x="394" y="248" width="380" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="395" y="249" width="378" height="25" rx="3" fill="var(--bg2)"/><line x1="394" y1="274" x2="774" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="584" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">移動（物の動き）</text>
  <text x="403" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">From / To が場所</text>
  <text x="403" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: What・How（数量）</text>
  <text x="403" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: ロット（I4）</text>
  <rect x="788" y="248" width="380" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="789" y="249" width="378" height="25" rx="3" fill="var(--bg2)"/><line x1="788" y1="274" x2="1168" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="978" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">金銭（お金の動き）</text>
  <text x="797" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">From / To が勘定・口座・相手</text>
  <text x="797" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: How much</text>
  <text x="797" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 支払期日・税区分</text>
  <rect x="1182" y="248" width="380" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1183" y="249" width="378" height="25" rx="3" fill="var(--bg2)"/><line x1="1182" y1="274" x2="1562" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="1372" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">記録（実績・申請）</text>
  <text x="1191" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">物もお金も動かない事実</text>
  <text x="1191" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: Who・When・How（時間）</text>
  <text x="1191" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 承認の段階</text>
  <path d="M607 204 L599 216 L615 216 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="190" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M8.0,413.0 A89.5,7.0 0 0 1 187.0,413.0 V451.0 A89.5,7.0 0 0 1 8.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M8.0,413.0 A89.5,7.0 0 0 0 187.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="97.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受注</text>
  <text x="97.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-10</text>
  <path d="M193.0,413.0 A89.5,7.0 0 0 1 372.0,413.0 V451.0 A89.5,7.0 0 0 1 193.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M193.0,413.0 A89.5,7.0 0 0 0 372.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="282.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">発注</text>
  <text x="282.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・P16・TR-20</text>
  <path d="M8.0,471.0 A89.5,7.0 0 0 1 187.0,471.0 V509.0 A89.5,7.0 0 0 1 8.0,509.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M8.0,471.0 A89.5,7.0 0 0 0 187.0,471.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="97.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">引当</text>
  <text x="97.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（仮。N5）・I14・TR-02</text>
  <path d="M193.0,471.0 A89.5,7.0 0 0 1 372.0,471.0 V509.0 A89.5,7.0 0 0 1 193.0,509.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M193.0,471.0 A89.5,7.0 0 0 0 372.0,471.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="282.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">与信の消費</text>
  <text x="282.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-13</text>
  <path d="M190 339 L182 351 L198 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="584" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M402.0,413.0 A89.5,7.0 0 0 1 581.0,413.0 V451.0 A89.5,7.0 0 0 1 402.0,451.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M402.0,413.0 A89.5,7.0 0 0 0 581.0,413.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="491.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">在庫の移動</text>
  <text x="491.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub・I13・TR-03</text>
  <path d="M587.0,413.0 A89.5,7.0 0 0 1 766.0,413.0 V451.0 A89.5,7.0 0 0 1 587.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M587.0,413.0 A89.5,7.0 0 0 0 766.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="676.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">出荷</text>
  <text x="676.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-11</text>
  <path d="M402.0,471.0 A89.5,7.0 0 0 1 581.0,471.0 V509.0 A89.5,7.0 0 0 1 402.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M402.0,471.0 A89.5,7.0 0 0 0 581.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="491.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受入</text>
  <text x="491.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・P16・TR-21</text>
  <path d="M587.0,471.0 A89.5,7.0 0 0 1 766.0,471.0 V509.0 A89.5,7.0 0 0 1 587.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M587.0,471.0 A89.5,7.0 0 0 0 766.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="676.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造の実績</text>
  <text x="676.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">production・I15・TR-30</text>
  <path d="M584 339 L576 351 L592 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="978" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M796.0,413.0 A89.5,7.0 0 0 1 975.0,413.0 V451.0 A89.5,7.0 0 0 1 796.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M796.0,413.0 A89.5,7.0 0 0 0 975.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="885.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">請求</text>
  <text x="885.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-12</text>
  <path d="M981.0,413.0 A89.5,7.0 0 0 1 1160.0,413.0 V451.0 A89.5,7.0 0 0 1 981.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M981.0,413.0 A89.5,7.0 0 0 0 1160.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="1070.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">入金・消込</text>
  <text x="1070.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting・TR-61</text>
  <path d="M796.0,471.0 A89.5,7.0 0 0 1 975.0,471.0 V509.0 A89.5,7.0 0 0 1 796.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M796.0,471.0 A89.5,7.0 0 0 0 975.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="885.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">経費精算</text>
  <text x="885.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-39）・TR-62</text>
  <path d="M981.0,471.0 A89.5,7.0 0 0 1 1160.0,471.0 V509.0 A89.5,7.0 0 0 1 981.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M981.0,471.0 A89.5,7.0 0 0 0 1160.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="1070.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">給与</text>
  <text x="1070.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・O18・TR-51</text>
  <path d="M796.0,529.0 A89.5,7.0 0 0 1 975.0,529.0 V567.0 A89.5,7.0 0 0 1 796.0,567.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M796.0,529.0 A89.5,7.0 0 0 0 975.0,529.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="885.5" y="551" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕訳</text>
  <text x="885.5" y="568" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting・X12・TR-60</text>
  <path d="M981.0,529.0 A89.5,7.0 0 0 1 1160.0,529.0 V567.0 A89.5,7.0 0 0 1 981.0,567.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M981.0,529.0 A89.5,7.0 0 0 0 1160.0,529.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="1070.5" y="551" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">POS の売上</text>
  <text x="1070.5" y="568" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・I16・TR-40</text>
  <path d="M978 339 L970 351 L986 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="1372" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M1190.0,413.0 A89.5,7.0 0 0 1 1369.0,413.0 V451.0 A89.5,7.0 0 0 1 1190.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M1190.0,413.0 A89.5,7.0 0 0 0 1369.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="1279.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">勤怠</text>
  <text x="1279.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・O18・TR-50</text>
  <path d="M1375.0,413.0 A89.5,7.0 0 0 1 1554.0,413.0 V451.0 A89.5,7.0 0 0 1 1375.0,451.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M1375.0,413.0 A89.5,7.0 0 0 0 1554.0,413.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="1464.5" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">承認</text>
  <text x="1464.5" y="452" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-72</text>
  <path d="M1190.0,471.0 A89.5,7.0 0 0 1 1369.0,471.0 V509.0 A89.5,7.0 0 0 1 1190.0,509.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M1190.0,471.0 A89.5,7.0 0 0 0 1369.0,471.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="1279.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">操作の記録</text>
  <text x="1279.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-73</text>
  <path d="M1375.0,471.0 A89.5,7.0 0 0 1 1554.0,471.0 V509.0 A89.5,7.0 0 0 1 1375.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M1375.0,471.0 A89.5,7.0 0 0 0 1554.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="1464.5" y="493" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">評価</text>
  <text x="1464.5" y="510" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・TR-52</text>
  <path d="M1372 339 L1364 351 L1380 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="6" y="610" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">スキーマ名はインフラ構成 §4.1（hub は今のマスタ管理ハブ。サービス HUB・データ HUB への分け方は N27）。番号はエンティティの一覧と §4。</text>
  <text x="6" y="628" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く案（§6.3 の案 2）。1 つの汎用の表にまとめる案は採らない。</text>
  <text x="10" y="658" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 654 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M74 654 L62 646 L62 662 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="80" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">汎化（下は上の列を持つ）</text>
  <path d="M242 654 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M249 660 L249 648" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M276 648 L266 654 L276 660" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="282" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 対 多</text>
  <path d="M344.9,648.0 A13.0,4.0 0 0 1 370.9,648.0 V660.0 A13.0,4.0 0 0 1 344.9,660.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M344.9,648.0 A13.0,4.0 0 0 0 370.9,648.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="376.88" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハブ（hub）の表</text>
  <path d="M487.8,648.0 A13.0,4.0 0 0 1 513.8,648.0 V660.0 A13.0,4.0 0 0 1 487.8,660.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><path d="M487.8,648.0 A13.0,4.0 0 0 0 513.8,648.0" fill="none" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="519.76" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">各アプリの表</text>
  <path d="M609.8,648.0 A13.0,4.0 0 0 1 635.8,648.0 V660.0 A13.0,4.0 0 0 1 609.8,660.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M609.8,648.0 A13.0,4.0 0 0 0 635.8,648.0" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="641.76" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未割当・候補</text>
  <path d="M731.76 654 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="771.76" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">集計する</text>
  <text x="1556" y="674" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="693.12" y="683" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="741.56" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="794" y="683" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="826" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="862" y="683" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="916.44" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="974.88" y="683" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1023.32" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="1075.76" y="683" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1132.12" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="1192.48" y="683" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1240.92" y="698.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="1293.36" y="683" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1341.8" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="1394.24" y="683" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1436.68" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1483.12" y="683" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1519.56" y="698.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-22 -->

**例: 受注の表に列の組を当てると**

| 項目 | 列の中身 |
|---|---|
| Who | 得意先（P3）・担当営業 |
| What | 品目（I3） |
| When | 受注日・納期・基準日 |
| Where | 出荷する拠点（O5）・EC |
| Why | 受注の区分（通常・返品） |
| From → To | 自社 → 得意先の納入先（P4） |
| How | 数量・単位（単位換算 I8 で換算） |
| How much | 単価・金額・消費税・通貨 |
| 固有の列 | 納期・与信の確認結果 |

### 6.2 3 つの段

上の段の列を、下の段がすべて引き継ぐ。種類は、取引の振る舞いで 4 つに分ける。

| 段 | 中身 | 持つ列 |
|---|---|---|
| **汎化（取引）** | すべての取引が持つ列の組。**取引ヘッダ**（1 件に 1 行）と**取引明細**（1 件に複数行） | ヘッダ: 取引 ID（全社 ID）・テナント・種類・Who・When・Where・Why・状態。明細: What・FromWhere・ToWhere・How・How much |
| **種類（4 つ）** | 振る舞いで分ける。**約定**（相手との約束。状態が進む）・**移動**（物の動き）・**金銭**（お金の動き）・**記録**（物もお金も動かない事実） | 上の列をすべて引き継ぎ、種類に固有の列だけを足す（約定: 納期・有効期限、移動: ロット、金銭: 支払期日・税区分、記録: 承認の段階） |
| **個別（各アプリのテーブル）** | 物理のテーブル。スキーマは [インフラ構成](03-infrastructure.md) §4.1 | 種類の列をすべて持ち、業務に固有の列を足す |

| 種類 | 取引（§4 の ID） |
|---|---|
| 約定 | 受注 TR-10・発注 TR-20・引当 TR-02・与信の消費 TR-13 |
| 移動 | 在庫の移動 TR-03・出荷 TR-11・受入 TR-21・製造の実績 TR-30 |
| 金銭 | 請求 TR-12・入金と消込 TR-61・経費精算 TR-62・給与 TR-51・仕訳 TR-60・POS の売上 TR-40 |
| 記録 | 勤怠 TR-50・承認 TR-72・操作の記録 TR-73・評価 TR-52 |

- **残高**（在庫・売掛・与信の残り・休暇の残）は**取引の集計**として計算し、直接は書かない
- **伝票の連結**（X8・TR-70）は取引どうしを結ぶ表で、取引そのものではないため 4 種に入れていない

**図に入れた取引は 18 件**で、§4 の 23 件のうち次の 5 件は入れていない。

- 伝票の連結（TR-70）: 上のとおり
- 在庫の照会（TR-01）と採番（TR-71）: 取引の行を作らない
- ロット・シリアルの記録（TR-04）: 移動の明細の列「ロット」として持つ
- 所要量計算の結果（TR-31）: 計画の計算結果で、約束も移動も起きていない

**迷うところが 2 つある**（[確認事項一覧](../verification-items.md) の AR-05-29）。

- 引当（TR-02）と与信の消費（TR-13）は、物は動かない「押さえ」なので約定とした。在庫の側から見れば、移動の一種とも読める
- POS の売上（TR-40）はお金と物の両方が動くが、お金の受け取りを主として金銭に入れた。物の動きは、在庫の移動（TR-03。§4.2）として別に記録する前提である

### 6.3 汎化をどこまで物理に反映するか

推すのは、列の名前と意味だけをそろえ、表は各アプリが持つ案 2 である。

| 案 | 中身 | 長所 | 短所 | 判定 |
|---|---|---|---|---|
| 1. 汎用の表を 1 つ | すべての取引を 1 つの表に入れ、固有の列は JSON などで持つ | 表が少ない。データ HUB に集めやすい | 固有の列の型と制約が DB で守れない（誤った値を DB で止められない）。各アプリの所有がなくなる | 採らない |
| **2. 論理で汎化・物理は個別** | 列の**名前と意味**を上の段に揃えるが、表は各アプリが持つ | アプリの所有を保てる。データ HUB には列の意味が揃った形で集まる | 揃っているかを機械で確かめる仕組みが要る（AI 駆動開発の知識 K に載せる想定） | **推す** |
| 3. 共通ヘッダ + 個別明細 | ヘッダだけを共通の表にし、明細は各アプリ | 取引の一覧と連結を 1 か所で引ける | ヘッダの表に全アプリが書くため、共通トランザクションが増える | データ HUB の側で使う候補 |

**案 1 で所有がなくなる理由**: [データモデル](04-data.md) §3.1 の個別アプリ「そのアプリだけが更新する」と、[システム構成](02-system.md) §4 の「各アプリが読み書きするのは自分のスキーマだけ」に合わない。

**案 2 を推す理由**: 各アプリは自分のデータを持つ（[データの置き場所と管理](05-data-future.md) §1.0。オーナー方針）ので、物理の表は各アプリに置くのが筋である。**データ HUB は案 3 の形（共通ヘッダ + 種類ごとの明細）で集めると、全社の取引の一覧と連結が引きやすい**と見ている（[確認事項一覧](../verification-items.md) の AR-05-30）。

---

## 7. 用語

| 用語 | 本書での意味 |
|---|---|
| 汎化 | 複数のテーブルに共通する列の組を、上位の型としてまとめること。下位のテーブルは上位の列をすべて持つ |
| 引当 | 受注や製造指図のために、在庫を先に押さえておくこと |
| 与信 | 取引先ごとに、代金を後払いで受けてよい上限 |

ゴールデンマスタ・全社 ID・正本などは [データモデル](04-data.md) §7 にある。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（データモデルから分けた） |
| ドキュメント種別 | 理解する頁（素案。§4 は調べる表） |
| 文書 ID | **AR-15** |
| 元の文書 | **AR-04** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 複数のアプリにまたがる取引 23 件の洗い出し・仕分け・時間の線引きと、取引テーブルの項目の汎化 |
| 決めたいこと | リアルタイムの線（N20）、与信の消費と操作の記録を共通にするか（N22）、承認を共通の仕組みにするか（N3）の判断材料。**決定ではない** |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](04-data.md)（元の頁） / [エンティティの一覧](14-entity-list.md) / [データの置き場所と管理](05-data-future.md) / [サービス HUB の作り方](12-service-hub.md) / [システム構成](02-system.md) / [アーキテクチャ全体像](00-overview.md)（製品構成） / [インフラ構成](03-infrastructure.md)（スキーマの割り当て） |
