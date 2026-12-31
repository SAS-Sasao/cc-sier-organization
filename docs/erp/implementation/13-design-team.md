# インプリメント設計 13 設計チーム — どの設計書を誰が書き、ID でどうつなぎ、DDL と単体テスト仕様をどう作るか（案）

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [エージェントチームとハーネス](../implementation/08-agent-teams.md)から分けた頁。図では、元の文書を太い枠で示す。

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
  <rect x="518" y="368" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">エージェントチームとハーネス</text>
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

**目的**: 設計の担当が、設計書の種類・書くメンバー・流れと、DB の設計から DDL を作る手順・単体テスト仕様の決め方を確かめる頁である（**全体が案**）。

**背景**: 設計チームは承認した要件を読み、実装チームが読む仕様書を作って凍結する。設計書どうしの食い違いや、実装のたびに変わる期待値を防ぐため、つながりと期待値を設計で決める。

**伝えること**:

1. 設計書は特許庁の様式案・C4 モデル・arc42 から引いた種類で書き、ID でつないで、切れをプログラムで検査する案である
2. YAML を原本にし、人が読む文書と DB の DDL はそこから作る案である。スキーマの差分を取る道具は未決である（N15）。汎用版に入れた分は [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1 にある
3. 単体テストのパターンと期待値は設計で決め、仕様書と一緒に凍結する。実装はテストコードに起こす

## 全体の見取り図

**図 A-31** 設計チームの構成（案）

上のリードから、担当、出すものとレビュー、人の関門の順に読む。番号は書く順である。

<!-- diagram:a-31 -->

<svg viewBox="0 -28 1084 784" class="fit" data-name="14" role="img" aria-label="設計チームの構成の案。リードが上、担当 9 人がその下で、番号は書く順。出すものと 3 観点のレビュアーがさらに下。設計の承認を通ると実装チームへ渡る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aDT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bDT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="80" width="876" height="342" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="480" y="450" width="604" height="164" rx="4" fill="var(--bg2)" stroke="var(--muted)"/>
  <path d="M646 56 L646 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M180 251 L208 251" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M332 422 L332 450" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M782 422 L782 450" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M822 662 L928 662" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M782 614 L782 640" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <rect x="208" y="0" width="876" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="214.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(217.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="660" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">リード: 設計の担当のセッション（Claude Code） + Skill design-team</text>
  <text x="660" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件の版を固定して読む。割り振り、ID のつながりを検査する（Skill trace-check）</text>
  <rect x="0" y="80" width="180" height="342" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="90" y="213" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">入力</text>
  <text x="90" y="230" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認済みの要件</text>
  <text x="90" y="247" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（タグ req/vN）</text>
  <text x="90" y="264" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識（K1〜K9）</text>
  <text x="90" y="281" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件の設計</text>
  <text x="90" y="298" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プロダクトの標準</text>
  <text x="216" y="101" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">構造とデータ</text>
  <rect x="216" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">system-architect</text>
  <text x="355" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アーキテクチャと諸元</text>
  <text x="355" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C4 のコンテナ図・配置・ADR</text>
  <text x="355" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C4・arc42（横断の概念）</text>
  <circle cx="222" cy="112" r="9" fill="var(--text)"/>
  <text x="222" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="507" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">data-architect</text>
  <text x="646" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ設計</text>
  <text x="646" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">エンティティ定義の YAML・ER・CRUD</text>
  <text x="646" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: エンティティ一覧・定義</text>
  <circle cx="513" cy="112" r="9" fill="var(--text)"/>
  <text x="513" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="798" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">module-designer</text>
  <text x="937" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">モジュール構成とクラス</text>
  <text x="937" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">層・依存の向き・主要なクラス</text>
  <text x="937" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">arc42: ビルディングブロック</text>
  <circle cx="804" cy="112" r="9" fill="var(--text)"/>
  <text x="804" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="216" y="212" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">機能・画面・IF</text>
  <rect x="216" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">function-designer</text>
  <text x="355" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能とバッチ</text>
  <text x="355" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能一覧・機能設計書・バッチ</text>
  <text x="355" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 機能一覧・バッチ一覧</text>
  <circle cx="222" cy="223" r="9" fill="var(--text)"/>
  <text x="222" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="507" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ux-designer</text>
  <text x="646" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面と帳票（UI/UX）</text>
  <text x="646" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面一覧・遷移図・画面設計書</text>
  <text x="646" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 画面一覧・遷移図</text>
  <circle cx="513" cy="223" r="9" fill="var(--text)"/>
  <text x="513" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="798" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">interface-designer</text>
  <text x="937" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IF と API・入出力</text>
  <text x="937" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部 IF・API・データフロー</text>
  <text x="937" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 外部 IF・サービス IF</text>
  <circle cx="804" cy="223" r="9" fill="var(--text)"/>
  <text x="804" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="216" y="323" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">AI 用の設計書</text>
  <rect x="216" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">spec-writer</text>
  <text x="355" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 用の設計書</text>
  <text x="355" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Gherkin のシナリオと詳細 YAML</text>
  <text x="355" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">BDD（発見・定式化・自動化）</text>
  <circle cx="222" cy="334" r="9" fill="var(--text)"/>
  <text x="222" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="507" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">test-designer</text>
  <text x="646" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単体テスト仕様</text>
  <text x="646" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">パターン網羅と期待値（UT）</text>
  <text x="646" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同値・境界値・決定表・状態遷移</text>
  <circle cx="513" cy="334" r="9" fill="var(--text)"/>
  <text x="513" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="798" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">spec-challenger</text>
  <text x="937" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様を攻める</text>
  <text x="937" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">抜け・矛盾・テストできない書き方</text>
  <text x="937" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">O'Reilly: 下書き → 攻める → 人</text>
  <circle cx="804" cy="334" r="9" fill="var(--text)"/>
  <text x="804" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="208" y="450" width="248" height="164" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="332" y="502.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">design-reviewer ×3</text>
  <text x="332" y="519.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい文脈で採点だけする</text>
  <text x="332" y="536.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ・セキュリティ・</text>
  <text x="332" y="553.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テストのしやすさの観点</text>
  <text x="332" y="570.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">0.85 未満なら 1 回だけ直す</text>
  <text x="494" y="474" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="494" y="496" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/02-design/（人が読む・YAML が原本）</text>
  <text x="494" y="514" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能一覧・機能設計書（FN）・バッチ（BT）</text>
  <text x="494" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面一覧・遷移図・画面設計書（SC）・帳票</text>
  <text x="494" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外部 IF（IF）・API（API）・データフロー</text>
  <text x="494" y="565" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ・ER・CRUD マトリックス</text>
  <text x="494" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アーキテクチャ・ADR・諸元</text>
  <text x="494" y="599" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">モジュール構成・クラス（MD）</text>
  <text x="810" y="496" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/（AI 用の設計書）</text>
  <text x="810" y="514" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">features/ … Gherkin（要件 ID のタグ）</text>
  <text x="810" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">design/ … 画面・API・データ・ルール</text>
  <text x="810" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">unit/ … 単体テスト仕様（UT）</text>
  <path d="M782 640 L822 662 L782 684 L742 662 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="782" y="666.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="730" y="650" text-anchor="end" font-size="14" font-weight="700" fill="var(--text)">設計の承認（人の関門）</text>
  <text x="730" y="668" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">設計の担当・PM・業務の担当</text>
  <text x="730" y="685" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">仕様書を凍結 → タグ spec/vN</text>
  <rect x="928" y="636" width="156" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1006" y="658" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">実装チームへ</text>
  <text x="1006" y="675" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">spec/vN を読む</text>
  <text x="0" y="718" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全体が案</text>
  <text x="10" y="748" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="744" r="9.5" fill="var(--text)"/><text x="59" y="748.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">書く順。1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあと</text>
  <path d="M468.64 735 L482.64 744 L468.64 753 L454.64 744 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="488.64" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の関門</text>
  <path d="M554.64 744 L588.64 744" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aDT)"/>
  <text x="594.64" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す</text>
</svg>

<!-- /diagram:a-31 -->

設計書の種類の拠りどころは §1、担当は §2、出すものと ID は §3、つながりの検査は §4、流れは §5、DB の DDL は §6、単体テスト仕様は §7 にある。

**決まっていないこと**

| 未決 | 番号 | 効く所 |
|---|---|---|
| 移行ツール（差分を取る道具）を何にするか | N15 | §6 |
| 全テナント共通のコードの表とリファレンス値を、`tenant_id` と RLS の対象にするか | N1・N16 | §6 |
| 共通の知識の台帳をどのリポジトリに置くか | N11 | §6 |
| 言語（道具の選び方に効く） | Q-38 | §6 |

---

## 1. 設計書の種類を何から引いたか

**種類は 3 つの出典から引き、ID でつなぐ考え方は特許庁の様式案から借りた。項目は GrowthNow の台帳（K3）に合わせる。**

| 出典 | 引いたもの |
|---|---|
| 特許庁「システム構築の各工程における成果物」の設計書関連図（様式案 1） | 業務フロー図 → 機能一覧 → 機能設計書、画面一覧 → 画面遷移図 → 画面設計書、外部インタフェース一覧、サービスインタフェース一覧、バッチ一覧、CRUD マトリックス、エンティティ一覧 → エンティティ定義書、概念 ER 図。**設計書どうしを ID（主キー・外部キー）でつなぐ**考え方 |
| C4 モデル（Simon Brown） | ソフトウェアシステム → コンテナ → コンポーネント → コードの 4 段の抽象と、それぞれの図（システムコンテキスト・コンテナ・コンポーネント・コード）、配置図 |
| arc42（12 章） | 導入と目標・制約・コンテキスト・解決の方針・**ビルディングブロック（ソースコードの構造とモジュール分割）**・実行時の動き・配置・横断的な概念・決定（ADR）・品質の要求・リスク・用語 |

様式案は、特許庁自身が「様式や関連性を規定するものではない」と断っている。

---

## 2. メンバー

**リードが割り振り、9 の担当が書いて攻め、`design-reviewer` が 3 つの観点で採点する。**

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（設計の担当のセッション + Skill `design-team`） | 要件の版を固定して読み、割り振り、設計書のつながり（§4）を検査する | 無し |
| `function-designer` | 機能一覧・機能設計書（入力・処理・出力）・バッチ一覧 | 無し |
| `ux-designer` | 画面一覧・画面遷移図・画面設計書（レイアウト・項目・動き）・帳票・UI の標準（[インプリメント設計「プロダクトの標準」](05-product-standards.md)） | `frontend-developer` の一部 |
| `interface-designer` | 外部 IF 一覧・IF 定義・API 一覧（サービス IF）・**データの入出力**（データフロー） | 無し |
| `data-architect` | データ設計: エンティティ一覧・定義・ER 図・CRUD マトリックス。台帳の差分（エンティティ定義の YAML）として出し、DDL は生成器が作る（§6）。[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の `model-gen` を使う | あり |
| `system-architect` | アーキテクチャ: C4 のコンテキスト・コンテナ図、配置、横断的な概念（認証・ログ・テナント）、ADR、**諸元**（件数・データ量・性能の目標とサイジング）、**技術スタックの確定**（要件定義の案を設計に合わせて確定する。D-21） | あり |
| `module-designer` | **モジュール構成**（C4 のコンポーネント・arc42 のビルディングブロック。層・パッケージ・依存の向き）と**クラス設計**（集約・エンティティ・値オブジェクトなど主要なドメインのクラス） | 無し |
| `spec-writer` | AI 用の設計書: Gherkin のシナリオと詳細の YAML（BDD の担当。出典は Cucumber と O'Reilly Radar。[インプリメント設計「BDD のループ」](09-bdd-loop.md) §3） | 無し |
| `test-designer` | **単体テスト仕様**: 詳細の YAML から単体テストのパターンと期待値を書く（§7） | `qa-lead` を直して使う |
| `spec-challenger` | 仕様の案を別の役割で攻める: 抜け・矛盾・テストできない書き方・要件 ID との対応漏れ。単体テスト仕様の抜けも攻める | 無し |
| `design-reviewer`（観点ごとに 3 つ） | データ・セキュリティ・テストのしやすさの観点で採点する | `/company-erp` の L2 と同じ形 |

- **クラス設計の扱い（案）**: 細かいクラス図を設計書として先に書くと、AI がコードを書いた時点で食い違う。**設計で決めるのはモジュールの境界・依存の向き・主要なドメインのクラス（業務の言葉と対応するもの）まで**とし、細かいクラス図はコードから生成して、決まりに合っているかの検査に使う
- **書く担当と攻める担当を分けた理由**: O'Reilly Radar の記事が「AI が下書きし、別の AI が攻めてレビューし、人が承認した仕様」を勧めているためである（この頁の「出典」）

---

## 3. 出すもの（基本設計書一式と AI 用の設計書）

**人が読む設計書は `docs/02-design/`、AI 用の設計書は `specs/` に置き、人が読む設計書も YAML を原本にする。**

| 出すもの | 中身 | ID | 書くメンバー |
|---|---|---|---|
| 機能一覧・機能設計書 | 機能・入力・処理・出力・業務ルール | `FN-NNN`（要件から引き継ぐ） | `function-designer` |
| バッチ一覧 | 起動・周期・入出力 | `BT-NN` | `function-designer` |
| 画面一覧・画面遷移図・画面設計書 | 画面・遷移・レイアウト・項目・入力チェック | `SC-NNN` | `ux-designer` |
| 帳票一覧・帳票設計書 | 帳票・項目・出力の契機 | `RP-NN` | `ux-designer` |
| 外部 IF 一覧・IF 定義 | 相手・方向・方式・頻度・項目 | `IF-NN` | `interface-designer` |
| API 一覧・API 定義 | エンドポイント・入出力・エラー（OpenAPI） | `API-NNN` | `interface-designer` |
| データフロー（データの入出力） | どこから入り、どこへ出るか | — | `interface-designer` |
| エンティティ一覧・定義・ER 図・CRUD マトリックス | 台帳の差分・属性・型・制約・機能との CRUD | エンティティ ID（台帳 K3） | `data-architect` |
| アーキテクチャ | C4 のコンテキスト・コンテナ図、配置、横断的な概念、ADR | `ADR-NNN` | `system-architect` |
| 諸元 | 件数・データ量・同時接続・応答時間の目標とサイジング | — | `system-architect` |
| モジュール構成・クラス設計 | 層・パッケージ・依存の向き・主要なドメインのクラス | `MD-NN` | `module-designer` |
| **AI 用の設計書** | Gherkin のシナリオ（`specs/features/`）と詳細の YAML（`specs/design/`） | シナリオに要件 ID のタグ | `spec-writer` |
| **単体テスト仕様** | 単体テストのパターン（網羅）と入力・期待値（`specs/unit/`。§7） | `UT-NNN` | `test-designer` |

- **人が読む形（HTML と M365 の Word・Excel・PowerPoint）は YAML から生成する**（[インプリメント設計「ドキュメント生成」](06-docs-generation.md)）。いまの変換は Markdown を原本にしているため、YAML からの生成は足す必要がある（確認事項一覧の AI-08-20）
- AI が実装で読む本体は Gherkin で、YAML は Gherkin に書かない細部を補う中間点である（§6）

---

## 4. 設計書のつながりを ID で検査する

**一覧の設計書は 1 行を ID で特定し、ほかの設計書はその ID を外部キーとして持つ**（特許庁の様式案と同じ）。YAML にしておけば、つながりを機械で検査できる。

**図 A-29** 設計書のつながり（案）

ある設計書の行の ID を、どの設計書が外部キーで持つかをたどって読む。

<!-- diagram:a-29 -->

<svg viewBox="0 -28 1084 691" class="fit" data-name="14" role="img" aria-label="設計書のつながり（案）の ER 図。要望一覧と業務要件から機能一覧がつながり、画面一覧、API 一覧、バッチ一覧、外部 IF 一覧が機能 ID を持つ。CRUD マトリックスが機能とエンティティをつなぐ。画面の項目と外部 IF の項目はエンティティの属性を指す。シナリオは要件 ID と機能 ID のタグを持ち、テストと結果はシナリオを指す。下に trace-check の検査。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA29" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="528" width="1084" height="66" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <path d="M141 180 L141 102" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 120 L276 120 L276 66 L256 66" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 170 L276 170 L276 216 L256 216" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 146 L536 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 56 L554 56 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 262 L554 262 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 352 L554 352 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M986 240 L986 412 L500 412 L500 172" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M986 168 L986 92" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M772 56 L888 56" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M772 352 L840 352 L840 90 L888 90" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M772 146 L840 146" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M416 434 L416 172" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 470 L10 470 L10 66 L26 66" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 470 L536 470" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="26" y="30" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="27" y="31" width="228" height="25" rx="3" fill="var(--bg2)"/><line x1="26" y1="56" x2="256" y2="56" stroke="var(--muted)" stroke-width="1"/>
  <text x="141" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">要望一覧（要件定義）</text>
  <text x="35" y="74" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RQ-001 要望・出典</text>
  <text x="35" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">扱い（要件にした／対象外）</text>
  <rect x="26" y="180" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="27" y="181" width="228" height="25" rx="3" fill="var(--bg2)"/><line x1="26" y1="206" x2="256" y2="206" stroke="var(--muted)" stroke-width="1"/>
  <text x="141" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務要件・業務フロー</text>
  <text x="35" y="224" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">BR-NNN 業務要件・BP-NN</text>
  <text x="35" y="243" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要望 ID（FK）・誰の業務か</text>
  <rect x="296" y="100" width="240" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="297" y="101" width="238" height="25" rx="3" fill="var(--bg2)"/><line x1="296" y1="126" x2="536" y2="126" stroke="var(--muted)" stroke-width="1"/>
  <text x="416" y="118" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">機能一覧</text>
  <text x="305" y="144" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">FN-NNN 機能</text>
  <text x="305" y="163" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務要件 ID（多対多）・要望 ID（FK）</text>
  <rect x="572" y="20" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="21" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="46" x2="772" y2="46" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">画面一覧・画面設計書</text>
  <text x="581" y="64" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">SC-NNN 画面</text>
  <text x="581" y="83" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・画面の項目</text>
  <rect x="572" y="110" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="111" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="136" x2="772" y2="136" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">API 一覧・API 定義</text>
  <text x="581" y="154" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API-NNN エンドポイント</text>
  <text x="581" y="173" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・入出力の項目</text>
  <rect x="572" y="226" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="227" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="252" x2="772" y2="252" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">バッチ一覧</text>
  <text x="581" y="270" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">BT-NN バッチ</text>
  <text x="581" y="289" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・入出力</text>
  <rect x="572" y="316" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="317" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="342" x2="772" y2="342" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="334" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外部 IF 一覧・IF 定義</text>
  <text x="581" y="360" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">IF-NN 相手・方向・方式</text>
  <text x="581" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・項目の行き先</text>
  <rect x="888" y="20" width="196" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="889" y="21" width="194" height="25" rx="3" fill="var(--bg2)"/><line x1="888" y1="46" x2="1084" y2="46" stroke="var(--muted)" stroke-width="1"/>
  <text x="986" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">エンティティ一覧・定義</text>
  <text x="897" y="64" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ ID（台帳 K3）</text>
  <text x="897" y="83" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">属性・型・制約</text>
  <rect x="888" y="168" width="196" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="889" y="169" width="194" height="25" rx="3" fill="var(--bg2)"/><line x1="888" y1="194" x2="1084" y2="194" stroke="var(--muted)" stroke-width="1"/>
  <text x="986" y="186" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">CRUD マトリックス</text>
  <text x="897" y="212" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID × エンティティ ID</text>
  <text x="897" y="231" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">C / R / U / D</text>
  <rect x="296" y="434" width="240" height="72" rx="4" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.2"/><rect x="297" y="435" width="238" height="25" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="296" y1="460" x2="536" y2="460" stroke="var(--warn)" stroke-width="1"/>
  <text x="416" y="452" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">シナリオ（*.feature）</text>
  <text x="305" y="478" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Scenario（要件 ID のタグ）</text>
  <text x="305" y="497" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">@RQ・@FN（FK）</text>
  <rect x="572" y="434" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.2"/><rect x="573" y="435" width="198" height="25" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="572" y1="460" x2="772" y2="460" stroke="var(--warn)" stroke-width="1"/>
  <text x="672" y="452" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">テストと結果</text>
  <text x="581" y="478" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">テスト（tests/）</text>
  <text x="581" y="497" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">シナリオ（FK）・結果</text>
  <path d="M147 180 L141 170 L135 180" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M135 102 L141 112 L147 102" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 114 L286 120 L296 126" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M263 72 L263 60" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 164 L286 170 L296 176" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M256 222 L266 216 L256 210" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 140 L562 146 L572 152" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M543 152 L543 140" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 50 L562 56 L572 62" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 256 L562 262 L572 268" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 346 L562 352 L572 358" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M980 240 L986 250 L992 240" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M494 179 L506 179" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M992 168 L986 158 L980 168" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M980 99 L992 99" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="830" y="48" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">画面の項目</text>
  <path d="M772 62 L782 56 L772 50" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M888 50 L878 56 L888 62" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="830" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">= 属性</text>
  <text x="848" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">項目の行き先</text>
  <path d="M772 358 L782 352 L772 346" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M888 84 L878 90 L888 96" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M772 152 L782 146 L772 140" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="780" y="164" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">項目</text>
  <path d="M422 434 L416 424 L410 434" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M410 179 L422 179" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 464 L286 470 L296 476" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M19 60 L19 72" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 464 L562 470 L572 476" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M543 476 L543 464" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="12" y="548" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査（trace-check の案）— 次などを見つけたら落とす。全部は図の下の表</text>
  <text x="12" y="568" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件にした要望が、業務要件を通じて機能につながらない</text>
  <text x="560" y="568" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能に画面・API・バッチのどれもつながっていない</text>
  <text x="12" y="586" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面・API の項目がエンティティの属性に無い</text>
  <text x="560" y="586" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件に受け入れのシナリオが 1 本も無い</text>
  <text x="542" y="614" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）</text>
  <text x="542" y="632" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 と多の別も案で、実際の件数では確かめていない</text>
  <text x="10" y="655" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="643" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="82" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件と設計の文書</text>
  <rect x="196" y="643" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="228" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">テストの側</text>
  <path d="M306 651 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M330 645 L320 651 L330 657" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="336" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多の側</text>
  <path d="M390 651 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M407 645 L407 657" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="420" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 の側</text>
  <path d="M475.92 651 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="515.92" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">項目が属性を指す</text>
</svg>

<!-- /diagram:a-29 -->

下の検査は、インプリメント設計「知識からデータモデル・アプリ構成を作る」の検査 V1〜V8 に足す案である。

| 検査（案） | 落ちるとき |
|---|---|
| 要件 → 機能 | 要望一覧で「要件にした」の行が、業務要件を通じてどの機能にもつながっていない（業務要件の検査は [インプリメント設計「要件定義チーム」](11-requirements-team.md) §5） |
| 機能 → 画面・バッチ・API | 機能に、画面・バッチ・API のどれもつながっていない |
| 機能 → エンティティ（CRUD） | 機能が使うエンティティが CRUD マトリックスに無い。誰も作らない（C の無い）エンティティがある |
| 画面・API → エンティティ | 画面の項目・API の項目が、エンティティの属性に無い |
| 外部 IF → エンティティ | IF の項目の行き先が無い |
| 要件 → シナリオ | 機能要件・非機能要件に、受け入れのシナリオ（要件 ID のタグ）が 1 本も無い |

---

## 5. 流れ

**構造を先に、機能と画面を次に書き、ID の検査・攻めるレビュー・採点のあとに人が承認して凍結する。**

1. 設計の担当が要件のタグを指定して Skill `design-team` を起動する
2. `system-architect` が先に C4 のコンテナ図と横断的な概念を出す（ほかのメンバーの前提になる）
3. 残りのメンバーが並行して書く。一度に立てるのは 3〜5 人（案）: 段 1 は `data-architect`・`module-designer`・`interface-designer`（データと構造）、段 2 は `function-designer`・`ux-designer`（機能と画面）。食い違いはメッセージで指摘し合う（Agent Teams を使う理由）
4. リードが §4 の検査を回し、`spec-writer` が AI 用の設計書を書き、`test-designer` が単体テスト仕様を書き（§7）、`spec-challenger` が攻める
5. `design-reviewer` が採点する。人（設計の担当・PM・業務の担当）が承認し、**設計のタグ（`spec/v1` など）を打って仕様書を凍結する**

**設計できない粒度の要件に当たったら、設計チームは推測で埋めずに問合せの候補を要件定義のリードに回す**（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §2）。

---

## 6. DB の設計から DDL とスキーマのマイグレーションを作る

**DB の設計の原本はエンティティ定義の YAML にし、DDL は YAML からプログラム（生成器）で作る（案）。** 台帳を正本にして DDL を台帳から作る方針（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §7.3）を、実装の手順まで下ろしたものである。

**図 A-35** DB の設計から DDL とマイグレーションまで（案）

誰が何を書き、どこで人が承認するかを読む。

<!-- diagram:a-35 -->

<svg viewBox="0 -28 1084 530" class="fit" data-name="14" role="img" aria-label="DB の設計から DDL とスキーマのマイグレーションまで（案）。AI はエンティティ定義の YAML だけを書き、生成器が DDL を作り、Actions の db-migrate が次の版のマイグレーションを PR に足して検査する。人が承認してから deploy-db で当てる。下に、差分から作れないもの。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA35" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="0" width="92" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="92" width="1084" height="102" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="92" width="92" height="102" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="194" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="194" width="92" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,231.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M116 46 L128 46" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M188 86 L188 143 L259 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M379 143 L390 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M510 143 L521 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M641 143 L652 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M772 143 L783 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M843 188 L843 200" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M903 240 L985 240 L985 188" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M1056 143 L1065 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <text x="9" y="51" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="9" y="139.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生成器と</text>
  <text x="9" y="156.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="31" y="245" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <g><title>Claude</title><rect x="34.0" y="35.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(37.1,38.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="72.0" y="142.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(74.5,144.5) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="128" y="6" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="188" y="24.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">エンティティ</text>
  <text x="188" y="42.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">定義の YAML</text>
  <text x="188" y="59.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳 K3 の差分</text>
  <text x="188" y="76.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">data-architect</text>
  <rect x="259" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="319" y="130.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生成器</text>
  <text x="319" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI を使わない</text>
  <text x="319" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS の対象は未決</text>
  <rect x="285.24" y="86" width="89.76" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="330.12" y="99.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N1・N16</text>
  <rect x="390" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">db/</text>
  <text x="450" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">schema.sql</text>
  <text x="450" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">あるべき姿の DDL</text>
  <text x="450" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生成物。直さない</text>
  <rect x="521" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="527.0" y="132.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(530.1,135.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="595" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Actions</text>
  <text x="595" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">db-migrate</text>
  <text x="595" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分で次の版を</text>
  <text x="595" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR に足す</text>
  <rect x="652" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="712" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">db/</text>
  <text x="712" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">migrations</text>
  <text x="712" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版つきの SQL</text>
  <text x="712" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ後は直さない</text>
  <rect x="783" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="843" y="130.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査</text>
  <text x="843" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">破壊的な変更など</text>
  <text x="843" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じ workflow で</text>
  <rect x="783" y="200" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="843" y="227.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">人の承認</text>
  <text x="843" y="244.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データスチュワード</text>
  <text x="843" y="261.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">が承認する</text>
  <rect x="914" y="98" width="142" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="920.0" y="107.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,110.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Amazon ECS</title><rect x="920.0" y="132.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,135.1) scale(0.24688) translate(-0,-0)"><g id="A35i0Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A35i0Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A35i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A35i0Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="920.0" y="157.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,160.1) scale(0.24688) translate(-0,-0)"><g id="A35i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A35i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A35i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A35i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="999" y="113.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">反映</text>
  <text x="999" y="130.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">release の前に</text>
  <text x="999" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">deploy-db で</text>
  <text x="999" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS の 1 回実行</text>
  <text x="999" y="181.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ Aurora</text>
  <text x="274" y="34" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI（data-architect）は YAML を書く・直すだけ。</text>
  <text x="274" y="56" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">DDL とマイグレーションは書かない（hooks H3）</text>
  <circle cx="108" cy="46" r="8" fill="var(--text)"/>
  <circle cx="1074" cy="143" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1074" cy="143" r="5" fill="var(--text)"/>
  <text x="0" y="314" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">差分から作れないもの（変え方の意図は差分に出ない）</text>
  <rect x="0" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">名前の変更（表・列）</text>
  <text x="178" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分では削除と追加に見え、データが消える</text>
  <text x="178" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">YAML の renamed_from から生成器が出す</text>
  <rect x="364" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">データの移し替え</text>
  <text x="542" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">空の列を埋める・表を分ける</text>
  <text x="542" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/data/ に人が書き、版と順番を合わせる</text>
  <rect x="728" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="906" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">道具が扱えないもの</text>
  <text x="906" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS のポリシーは Atlas では有償版</text>
  <text x="906" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">道具は N15 で決める</text>
  <rect x="1016.16" y="314" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1048.08" y="327.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N15</text>
  <text x="542" y="438" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。生成器と db-migrate は作っていない。差分を取る道具の候補は Atlas・sqldef・Alembic（N15 で未決）</text>
  <text x="542" y="456" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳を正本にし DDL を台帳から作る方針（AI 駆動開発の将来像 §7.3）を、実装の手順まで下ろしたもの</text>
  <text x="10" y="492" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="488" r="8" fill="var(--text)"/>
  <text x="74" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="137.0" cy="488" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="137.0" cy="488" r="5" fill="var(--text)"/>
  <text x="152" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="206.0" y="479" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="224.0" y="492.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="248" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の項目</text>
  <path d="M326.0 488 L360.0 488" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA35)"/>
  <text x="366" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
</svg>

<!-- /diagram:a-35 -->

- 生成器は AI を使わないプログラムにする（**まだ作っていない**。確認事項一覧の AI-08-22・AI-08-23）。同じ YAML から同じ DDL が出るので、AI や人の書き間違いが DDL に入らない。AI（`data-architect`）が書くのは YAML だけである
- **本節のマイグレーションは DB のスキーマの版のことで、[インプリメント設計「マイグレーションのチーム」](14-migration-team.md)の案件の種別（AX のマイグレーション）とは別である**

**何を、何で書き起こすか。** Gherkin は振る舞いを書き、項目や型は書かない。詳細の YAML が、画面・API・データ・ルールの 4 つを補う。

| 何を | 何で起こすか | そこから作るもの |
|---|---|---|
| 振る舞い | Gherkin（`specs/features/`） | テスト（ステップ定義は `test-writer` が書く） |
| 画面 | 画面定義の YAML（`SC-NNN`。形は本書で決める） | 人が読む画面設計書 |
| API | OpenAPI（`API-NNN`。YAML で書く。[サービス HUB の作り方](../architecture/12-service-hub.md) §4） | 人が読む API 定義書 |
| データ | エンティティ定義の YAML（台帳 K3 の差分。`specs/design/{業務}/entities/`） | **DDL（`db/schema.sql`）とスキーマのマイグレーション（`db/migrations/`）**、人が読むエンティティ定義書・ER 図 |
| ルール | 決定表の YAML（形は本書で決める） | 人が読む業務ルールの一覧 |

**反映までの手順（案）**

| # | 誰が | 何をする |
|---|---|---|
| 1 | `data-architect` | エンティティ定義の YAML（台帳の差分）を書き、PR を出す。PR には、変わった YAML から生成した HTML（エンティティ定義書・ER 図）のプレビューを `spec-check` が付ける |
| 2 | Actions `db-migrate`（PR ごと） | 生成器が、共通の知識の台帳（K3。版をタグで固定する。置き場所は N11）とアプリのリポジトリの差分を合わせて、`db/schema.sql`（あるべき姿の全体の DDL）を作る。差分を取る道具が、既存の版を当てた状態と `db/schema.sql` を比べ、次の版を作って PR に足す |
| 3 | 同じ workflow | 足した版を、**同じ workflow の中で**検査まで終え、結果を PR に書く。見るのは、破壊的な変更（表・列の削除）、データ次第で失敗する変更（行のある表への NOT NULL の追加など）、後方互換の崩れ、長いロック（Atlas では有償版の検査） |
| 4 | 人 | データスチュワードが、生成した HTML と DDL・版を見て承認する（CODEOWNERS で `specs/design/{業務}/entities/` と `db/` をデータスチュワードに割り当てる）。検査が破壊的な変更を見つけたら PR にラベル `db:destructive` を付け、戻し方を書かせてから承認する |
| 5 | Actions `release`（アプリのリポジトリ） | アプリを出す前に `deploy-db` で当てる（[Aurora と Glue への反映](../architecture/16-aurora-glue.md) §2 の ECS の 1 回実行タスク。権限は [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §1） |

3 の検査を別の workflow に分けないのは、`GITHUB_TOKEN` で push したコミットでは別の workflow が起動しないためである（GitHub の公式ドキュメント。PR の更新は承認待ちで起動する。確認事項一覧の AI-08-29）。

| 決まり（案） | 理由 |
|---|---|
| `db/schema.sql` と `db/migrations/` は AI も人も手で書かない。書けるのは workflow だけ（hooks H3・CODEOWNERS） | 生成物を手で直すと YAML とずれる |
| マージした版は直さない。直すときは次の版を足す | 当てた環境と当てていない環境で中身が変わる |
| ルールセットで、マージ前にブランチを最新にすることを必須にする（インプリメント設計「案件のリポジトリと AWS」 §4）。main を取り込んだら workflow が版を作り直し、版に紐づく `db/data/` の番号も付け直す | 2 本の PR が同時に版を足すと順番がぶつかる。版の順序を 1 本に保つ |
| テナントの表の `tenant_id` と RLS のポリシーは、生成器がひな形から出す（[インフラ構成](../architecture/03-infrastructure.md) §4.1）。YAML に「テナントの表か」の印を持たせ、ひな形はその表だけに当てる | 書き忘れると他社のデータが見える。印を持たせるのは、全テナント共通のコードの表とリファレンス値を対象にするかが未決のため（N1・N16） |
| データ次第で失敗する変更を検査が見つけたら、その PR では止め、2 段に分ける: 1 本目で NULL 可の列を足して `db/data/` で埋め、2 本目で NOT NULL にする | 1 つの版では、埋める前に制約がかかり失敗する |

**差分から作れないものがある。** 差分を取る道具は基本的に「今の形」と「あるべき形」しか見ないため、変え方の意図は読めない（道具によっては注釈で意図を受け取れる）。

| もの | なぜ作れないか | 扱い（案） |
|---|---|---|
| 名前の変更（表・列） | 差分では削除と追加に見え、データが消える。Alembic の公式ドキュメントも、表と列の名前の変更は検出できず、追加と削除の組になると書く | YAML に変更前の名前（`renamed_from`）を書き、生成器が道具の注釈（sqldef なら `-- @renamed from=`）に変換するか、名前の変更の SQL を出す |
| データの移し替え（空の列を埋める・表を分ける・コードを付け替える） | 構造ではなくデータの操作 | `db/data/` に人が書いてレビューし、版と順番を合わせる（当てる順は Aurora と Glue への反映 §2） |
| 道具が扱えないもの | 道具によって扱える範囲が違う | 次の表。どの道具にするかは未決（N15） |

**差分を取る道具は、移行ツールの未決事項（N15）で決める。** 生成した `db/schema.sql`（SQL）を入力にできることが条件になる。

| 候補 | 何をするか | 公式ドキュメントで確かめたこと（2026-12-19） |
|---|---|---|
| Atlas | あるべき姿（SQL・HCL・ORM）と既存の版から、次の版の SQL を作る（`atlas migrate diff`） | オープンコア。PostgreSQL の表・列・索引・制約・外部キーは無償版で扱える。**RLS のポリシー・ビュー・関数・トリガー・パーティション**、**版の検査（lint）**（Migration Linting のページ）、PostgreSQL のロックの検査は有償版 |
| sqldef | あるべき姿の SQL と DB を比べ、差分の DDL を作って当てる | 1 つの SQL ファイルで全体を持つ作り。`-- @renamed from=` の注釈で表・列・索引の名前の変更を出せる。DB につながずに 2 つの SQL ファイルを比べるオフラインモード（CI 向け）がある（README）。版を残すなら、作った DDL を版として保存する工夫が要る |
| Alembic | ORM（SQLAlchemy）のモデルと DB を比べ、版を作る | 入力は SQLAlchemy のモデルで、`db/schema.sql` は読めない。使うなら生成器がモデルを出す必要がある。公式ドキュメントは生成物を「候補」と呼び、人が見て直す前提（言語が Python のとき。Q-38） |

- **Atlas の未確認**: 機能表は破壊的な変更などの規則を無償としているが、無償版で何が動くかは試していない（確認事項一覧の AI-08-21）
- RLS のポリシーを無償の道具で扱えない場合は、生成器がポリシーを別のファイルに出し、版を当てた後に毎回当て直す（何度当てても同じ結果になる書き方にする）案がある

---

## 7. 単体テスト仕様 — パターンを設計で決め、実装は起こすだけ

**単体テストのコードは実装の段で先に書く（TDD）が、どのパターンを確かめるかと期待値は設計で決める。** 実装の段で観点から選ばせると、書く AI と周回ごとにパターンが変わり、期待値もテストを書く側が決めることになる。そこで `test-designer` が詳細の YAML と同時に**単体テスト仕様**（`specs/unit/{業務}/`）を書き、設計の承認で一緒に凍結する（`spec/vN`）。

| 項目 | 中身 |
|---|---|
| ID | `UT-NNN`。対象のモジュール（`MD-NN`）・業務ルール・機能（`FN-NNN`）と要件 ID に紐づける |
| 対象 | 業務ルールの計算・入力チェック・状態の遷移・権限の判定（主要なドメインのクラスと関数。§2 のクラス設計の範囲） |
| 技法 | 同値分割・境界値・デシジョンテーブル・状態遷移・エラー・権限・組み合わせ（インプリメント設計「BDD のループ」 §5.1） |
| 出どころ | 詳細の YAML のどこから来たパターンか（決定表の規則の番号・項目 ID・状態・エラーのコード） |
| 入力と期待値 | パターンごとの具体の値。期待値は業務の担当が承認する |

**網羅したかどうかは、AI の判断ではなくプログラムで確かめる。** 詳細の YAML から「要るパターン」を数え、単体テスト仕様に抜けがないかを `spec-check` が検査する（案。**作っていない**。確認事項一覧の AI-08-24・AI-08-25）。

| 出どころ（詳細の YAML） | 網羅とみなす条件（案） |
|---|---|
| 決定表（ルールの YAML） | 規則（列）ごとに 1 パターン以上 |
| 入力チェック（画面・API の項目の型・桁・範囲） | 同値のまとまりごとに 1 つ、しきい値ごとに境界の両側 |
| 状態遷移（エンティティの状態） | 許す遷移ごとに 1 つ、許さない遷移を状態ごとに 1 つ以上 |
| エラー（OpenAPI のエラーのコード） | コードごとに 1 つ |
| 権限（役割） | 操作 × 役割の許可と拒否を 1 つずつ |
| 条件が多い組み合わせ | 2 つの条件のすべての組（ペアワイズ） |

| 実装の段での決まり（案） | 理由 |
|---|---|
| `test-writer` は単体テスト仕様の 1 パターンを 1 テストに起こし、テストの名前に `UT-NNN` を入れる | 仕様とテストの対応を機械で追える |
| `ci` が対応を検査する: テストの無い `UT-NNN`、`UT-NNN` の無い単体テストを落とす。実装の細部のテストは `tests/unit/internal/` に置き、数えない | 抜けと、仕様の外で足したテストを見つける |
| 期待値は仕様から写し、テストを書く側では変えない。`specs/unit/**` は hooks H3 で守る | 期待値のぶれを止める |
| 実装の途中で仕様に無いパターンが要ると分かったら、テストを黙って足さず止めて設計へ戻す。単体テスト仕様の版を上げて人が承認する（インプリメント設計「BDD のループ」 §4.3） | 仕様とテストを同じ版に保つ |

**単体テスト仕様が受け持つのは単体の層だけである。** API と E2E の層は Gherkin のシナリオとタグ（`@api`・`@e2e`）が受け持つ（インプリメント設計「BDD のループ」 §5.2）。

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [特許庁 設計書関連図（様式案 1）](https://www.jpo.go.jp/system/laws/sesaku/gyomu/document/system_kouchiku_17/yosiki_1.pdf) | curl で PDF を取得して読んだ（1 ページ・252,319 バイト。User-Agent を付けないと 403 を返す） | §1・§4 |
| [C4 モデル](https://c4model.com/) | curl（733 字。トップページの概要だけ） | §1 |
| [arc42 の 12 章](https://arc42.org/overview) | curl（2,144 字） | §1 |
| [Why AI Coding Agents Still Need Clear Specs（O'Reilly Radar）](https://oreillyradar.substack.com/p/why-ai-coding-agents-still-need-clear) | curl（14,386 字） | §2（下書き・攻めるレビュー・人の承認） |
| [Triggering a workflow（GitHub Docs）](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) | curl（34,737 字） | §6（GITHUB_TOKEN で起きたイベントでは別の workflow が起動しない） |
| [Automatic Schema Migration Planning（Atlas）](https://atlasgo.io/versioned/diff) と [Feature Compatibility](https://atlasgo.io/features)・[Migration Linting](https://atlasgo.io/versioned/lint)・[HCL の Row Level Security](https://atlasgo.io/atlas-schema/hcl) | curl（38,477 字・15,806 字・26,985 字・91,984 字。字数はナビゲーションを含む） | §6（差分からマイグレーションを作る・無償版と有償版の範囲） |
| [Auto Generating Migrations（Alembic）](https://alembic.sqlalchemy.org/en/latest/autogenerate.html) | curl（39,185 字） | §6（生成物は候補・名前の変更は検出できない） |
| [sqldef（GitHub の README）](https://github.com/sqldef/sqldef) | curl（12,644 字） | §6 |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-13** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 設計チームの構成、設計書の種類とつながり、流れ、DDL とスキーマのマイグレーション、単体テスト仕様 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「要件定義チーム」](11-requirements-team.md) / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) / [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) / [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) |
