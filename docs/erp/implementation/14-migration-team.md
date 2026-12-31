# インプリメント設計 14 マイグレーションのチーム — いつ呼び、何を受け持ち、現行と新をどう比べるか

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

**目的**: PM と移行の担当が、マイグレーションのチーム（`/mig-team`）を呼ぶ条件・受け持ち・現新比較の合格の決め方を確かめる頁である。

**背景**: 現行のシステムを引き継ぐ案件では、現行の調査と、新との比較が要る。必ず要るものではないため、別のチームにすると決めた（2026-12-22）。汎用版での実装と試しは確かめていない。

**伝えること**:

1. `/mig-team` を呼ぶのは、案件の種別がマイグレか混在のときだけである。データ移行は、種別とは別の印 `data_migration` で決める
2. 期待値は現行の出力から取り、差を「一致・許容・意図・不一致」に分ける（案）。許容・意図への振り分けは人が承認する
3. 許容する差と合格の条件を誰が決めるか（N47）、現行のソースと本番の写しをどう AI に扱わせるか（N48）は未決である

## 全体の見取り図

**図 A-33** 案件の種別とチーム

種別を確定するところから読む。案件の種別ごとに呼ぶチームと、データ移行の成果物の受け持ちを示す。

<!-- diagram:a-33 -->

<svg viewBox="0 -28 1084 630" class="fit" data-name="14" role="img" aria-label="案件の種別とチーム（2026-12-22 の決定）。PJ 管理チームが種別を確定し、マイグレか混在のときだけマイグレのチーム /mig-team を呼ぶ。マイグレのチームは現行の側の材料を要件定義に渡す。要件定義、設計、実装のチームはどの種別でも回す。データ移行は種別とは別の印 data_migration で決め、移行手順書は全種別で作る。下に共同の成果物の主と副、受入。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA33" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="472" y="0" width="612" height="148" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <rect x="0" y="296" width="1084" height="154" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M250 74 L472 74" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <path d="M125 148 L125 242 L270 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <path d="M490 148 L490 206" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <path d="M500 242 L570 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <path d="M800 242 L870 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <rect x="0" y="0" width="250" height="148" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="125" y="36" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">PJ 管理チーム</text>
  <text x="125" y="53" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件の種別を確定する</text>
  <text x="125" y="70" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スクラッチ・マイグレ・混在・未定</text>
  <text x="125" y="87" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が選び、AI は RFP と</text>
  <text x="125" y="104" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">食い違えば警告する</text>
  <text x="125" y="121" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ移行の印（有・無）も決める</text>
  <text x="484" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マイグレのチーム /mig-team — 種別がマイグレか混在のときだけ呼ぶ</text>
  <text x="484" y="40" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">混在は、現行を引き継ぐまとまりだけを回す</text>
  <rect x="482" y="50" width="292" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="628" y="65.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">legacy-analyst（現行の解析）</text>
  <text x="628" y="82.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現行資産一覧・現行仕様書</text>
  <text x="628" y="99.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の方針と差の原因の分類</text>
  <text x="628" y="116.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（出力の比較）</text>
  <text x="628" y="133.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結の後の現行の変更の追随</text>
  <rect x="782" y="50" width="292" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="928" y="65.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">migration-mapper</text>
  <text x="928" y="82.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換と変換の材料</text>
  <text x="928" y="99.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換の一覧の下書き</text>
  <text x="928" y="116.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プログラムやジョブの移し方の材料</text>
  <text x="928" y="133.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">トレーサビリティマトリックスの現行の列</text>
  <text x="1078" y="192" text-anchor="end" font-size="12" font-weight="700" fill="var(--muted)">どの種別でも回すチーム（人の関門の数と位置は同じ）</text>
  <rect x="270" y="206" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="385" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">要件定義チーム</text>
  <text x="385" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">次期の要件を決める</text>
  <text x="385" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行計画の担当を含む</text>
  <rect x="570" y="206" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="685" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">設計チーム</text>
  <text x="685" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい作りを決める</text>
  <text x="685" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">変換仕様書・移行設計書は設計が主</text>
  <rect x="870" y="206" width="214" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="977" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">実装チーム</text>
  <text x="977" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発とテストのループ</text>
  <text x="977" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行ツールの実装を含む</text>
  <text x="361" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">マイグレ・混在</text>
  <text x="361" y="65" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">のときだけ呼ぶ</text>
  <text x="133" y="214" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">全種別</text>
  <text x="498" y="172" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">現行の側の材料を渡す（マイグレと混在のときだけ）</text>
  <text x="535" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="835" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="12" y="318" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ移行 — 種別とは別の印 data_migration（既定は「有」）で決める。マイグレの案件では、マイグレのチームが現行の側の材料を足す</text>
  <rect x="12" y="330" width="420" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="22" y="362" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">「有」なら種別に関わらず作る。主は migration-planner</text>
  <text x="22" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行計画書・データの照合と移行リハーサル・</text>
  <text x="22" y="396" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行結果報告書</text>
  <text x="22" y="413" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">インフラは副。照合の SQL は設計</text>
  <rect x="442" y="330" width="370" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="452" y="370.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">「有」なら作る。主は設計</text>
  <text x="452" y="387.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行設計書・データの対応表・移行ツール・</text>
  <text x="452" y="404.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">変換仕様書のデータの部分</text>
  <rect x="822" y="330" width="250" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="362" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">全種別で作る（印が「無」でも）</text>
  <text x="832" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行手順書</text>
  <text x="832" y="396" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">主は migration-planner と</text>
  <text x="832" y="413" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">インフラ</text>
  <rect x="0" y="466" width="560" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="489.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">共同の成果物の主と副</text>
  <text x="10" y="506.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">現行を知る側が書くもの → マイグレが主</text>
  <text x="10" y="523.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">新しい作りを決めるもの（変換仕様書・移行設計書の章） → 設計が主</text>
  <rect x="570" y="466" width="514" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="580" y="489.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">受入（マイグレ・混在）</text>
  <text x="580" y="506.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">E2E のエビデンス + 現新比較の結果</text>
  <text x="580" y="523.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">切り替えの判断は人だけが決める</text>
  <text x="542" y="564" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チームの分け方・担当・データ移行の印は決定（2026-12-22）。汎用版での実装と試しはまだ無い。PJ 管理チームの構成は本書に未記載</text>
  <text x="10" y="594" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 590 L84 590" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA33)"/>
  <text x="90" y="594" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M132.0 590 L166.0 590" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <text x="172" y="594" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">条件つき（マイグレ・混在のときだけ）</text>
</svg>

<!-- /diagram:a-33 -->

別のチームにした理由は §1、受け持ちと担当は §2、期待値は §3、現新比較の観点は §4、人の確認は §5 にある。汎用版（[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1）での実装と試しは確かめていない（確認事項一覧の AI-08-53）。

**案件の種別は PJ 管理チームが確定し、`/mig-team` を呼ぶかを決める。** 人が種別を選び、AI は選んだ種別を前提に RFP を読んで、食い違う記述があれば警告する。

| 種別 | `/mig-team` | `project.yaml` の `project_type` |
|---|---|---|
| スクラッチ | 呼ばない | `standard` |
| マイグレ | 呼ぶ | `migration` |
| 混在 | 呼ぶ。現行を引き継ぐまとまりだけを回す | `migration`（まとまりごとの種別は `scopes`） |
| 未定 | AI が RFP から判定し、人が確定してから上の 3 つに従う | 確定した値 |

改修・保守は種別を足さず、スクラッチの扱いで小さく回す（[インプリメント設計「顧客からの改修受付」](07-change-intake.md)）。

**データ移行は、種別とは別の印 `data_migration`（既定は「有」）で決める。** フルスクラッチでもデータ移行がある案件があるためである。

| 成果物・作業 | いつ作る | 主 |
|---|---|---|
| 移行手順書 | **全種別**（印が「無」でも作る） | 要件定義の移行計画の担当（`migration-planner`）・インフラ |
| 移行計画書・データの照合と移行リハーサル・移行結果報告書 | 印が「有」 | 要件定義の移行計画の担当（`migration-planner`。インフラは副。照合の SQL は設計） |
| 移行設計書（データの章）・データの対応表・移行ツール・変換仕様書のデータの部分 | 印が「有」 | 設計 |

印が「無」のとき、移行計画書は切り替えの章だけで作る案である。

---

## 1. 別のチームにした理由

**必ず呼ぶチームではないため、別のチームに分ける。** 決定（2026-12-22）の理由は次の 4 つである。

| 理由 | 中身 |
|---|---|
| 呼ぶかどうかを 1 か所で決められる | 新規の案件では、マイグレのチームを読み込まない |
| 現行資産の扱いを 1 チームに閉じる | 現行資産は案件のリポジトリの外に置き、読むだけにする |
| 工程をまたぐ仕事をまとめる | 現行の解析から、現新比較・切り替えの材料まで |
| 混在の案件で回せる | 現行を引き継ぐまとまりだけを回す |

- **気をつける所は、チームの間の受け渡しが増えること。** 共同の成果物は、成果物ごとに主と副を定義に書く
- **受けるのは、現行の明確化と業務継続性の 2 点。** IPA のシステム再構築ガイドのセミナー資料（2019 年）は、再構築では「現行踏襲」の「現行」が何かについてユーザ企業とベンダ企業の間でギャップが生じやすく、品質保証では業務継続性の担保が求められると述べ、最初の段階に現行システムの調査・分析を置く

---

## 2. マイグレのチームの受け持ちと担当

**受け持ちは、現行のシステムを引き継ぐ部分だけである。** データ移行は受け持たず、現行の側の材料を足す。

| 担当 | 役目 | 主に出すもの |
|---|---|---|
| legacy-analyst | 現行の解析（現行のソース・DB・帳票・IF・バッチ・運用の記録を読む）。現新比較の方針と差の原因の分類、現行の変更の追随 | 現行資産一覧・現行仕様書（根拠つき）・現新比較方針書・現新比較の結果・追随の台帳 |
| migration-mapper | 非互換と変換の材料 | 非互換の一覧の下書き・プログラムやジョブの移し方の材料・トレーサビリティマトリックスの現行の列・照合の旧の側の材料 |

- 統括は `/mig-team`、レビューは要件定義と設計のレビュアーを共用する
- 非互換の直し方・変換仕様書・移行設計書の章は設計が主で、マイグレは材料を出す
- 移行の方式（リホスト・リライト・作り直し・製品への置き換え・版上げ）は、調査の後に人がまとまりごとに確定し、復元の深さと比べる範囲を変える
- [成果物一覧](../requirements-deliverables.md)の D-5（移行要件）と G-5（移行方式の案）は、この方式とデータ移行の文書に当たる

---

## 3. 期待値は現行の動きから取る

**マイグレ（混在を含む）のシナリオは「現行と同じ入力なら、新も現行と同じ結果を出す」を基本にする。**

| 決まり（案） | 理由 |
|---|---|
| 現行の出力（golden master）は `tests/golden/` に置き、仕様書と同じく AI が変えられない場所にする（hooks H3・CODEOWNERS） | 期待値の書き換えを止める |
| 現行の不具合を引き継ぐか直すかは人が決め、直すものは非互換の一覧かトレーサビリティマトリックスの「変える」に載せて「意図した差」にする | golden master は正しさを示さない |
| 日時・採番・並び順など揺れる値は、比べる前に伏せる。伏せる項目は現新比較方針書に書き、人が承認する | 揺れる値で毎回不一致になる |
| 入力は業務の期間（日次・月次・締め・年次）と境界から選び、件数で網羅したとは言わない | 長い処理では一部の出力しか見ていない |
| シナリオにタグを付ける: 現行と同じ `@asis`・意図して変える `@changed` | 人が受入で見る範囲を分ける |

この形のテストは characterization test（golden master とも呼ぶ。Michael Feathers の用語）で、既存のソフトウェアの実際の振る舞いを記録し、意図しない変化を見つける。

- Wikipedia の記事は、golden master は結果の正しさを示さず変化を見つけるだけだと注意し、揺れる値は golden master と結果の両方から伏せる必要があるとする
- J. B. Rainsberger は、長い処理では golden master が取りうる出力のごく一部しか表さないことを挙げる
- Feathers の原著は読んでいない（確認事項一覧の AI-08-17）

---

## 4. 現新比較の観点

**現行と新に同じ入力を流し、出力の差を 4 つに分ける。人が承認した許容・意図の差のほかに不一致が無いことを確かめる（案）。**

**図 A-34** 現新比較（案）

入力から順に読む。

<!-- diagram:a-34 -->

<svg viewBox="0 -28 1084 520" class="fit" data-name="14" role="img" aria-label="現新比較（案）。業務の期間と境界から選んだ同じ入力を、現行と新のシステムに流し、揺れる値を伏せてから比べる。差は一致、許容する差、意図した差、不一致の 4 つに分ける。不一致はループへ戻す。受入の証拠は、観点ごとの差の件数と分類、不一致 0、承認した許容と意図の差の一覧。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA34" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="0" width="56" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="100" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="100" width="56" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M78 100 L100 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M268 50 L292 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M268 150 L292 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M450 50 L472 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M450 150 L472 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M660 50 L684 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M660 150 L684 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M832 100 L856 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M970 186 L970 214 L131 214 L131 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M405 214 L405 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M679 214 L679 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M953 214 L953 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <text x="9" y="55" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">現行</text>
  <text x="9" y="155" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">新</text>
  <rect x="100" y="14" width="168" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="184" y="36.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">同じ入力</text>
  <text x="184" y="53.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の期間（日次・</text>
  <text x="184" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">月次・締め・年次）</text>
  <text x="184" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">と境界から選ぶ</text>
  <text x="184" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数で網羅したと</text>
  <text x="184" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言わない。本番の写し</text>
  <text x="184" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を使うとき、どこで・</text>
  <text x="184" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どう伏せるかは</text>
  <text x="184" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">N48（未決）</text>
  <rect x="292" y="12" width="158" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="371" y="37.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">現行のシステム</text>
  <text x="371" y="54.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客の環境で</text>
  <text x="371" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">動かすか出力をもらう</text>
  <rect x="292" y="112" width="158" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="371" y="137.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">新のシステム</text>
  <text x="371" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境</text>
  <text x="371" y="171.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（BDD のループ）</text>
  <rect x="472" y="12" width="188" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">現行の出力</text>
  <text x="566" y="46" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">golden master</text>
  <text x="566" y="63" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">tests/golden/ に置く。</text>
  <text x="566" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI は直せない（hooks H3）</text>
  <rect x="472" y="112" width="188" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="137.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">新の出力</text>
  <text x="566" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DB の更新・帳票・</text>
  <text x="566" y="171.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IF・画面</text>
  <rect x="684" y="14" width="148" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="758" y="61.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">揺れる値を</text>
  <text x="758" y="79.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">伏せる</text>
  <text x="758" y="96.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">日時・採番・並び順</text>
  <text x="758" y="113.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せる項目は</text>
  <text x="758" y="130.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較方針書に</text>
  <text x="758" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書き、人が承認する</text>
  <rect x="856" y="14" width="228" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="970" y="53.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">比べる観点</text>
  <text x="970" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数（テーブルごと）</text>
  <text x="970" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">合計（金額・数量。科目別・月別）</text>
  <text x="970" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">キー（漏れ・余り・重複）</text>
  <text x="970" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">値（変換の規則どおりか）</text>
  <text x="970" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">処理の結果（DB・帳票・IF・画面）</text>
  <text x="970" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">期間の処理・時間・切替</text>
  <circle cx="70" cy="100" r="8" fill="var(--text)"/>
  <rect x="0" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="131" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">一致</text>
  <text x="131" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">そのまま合格</text>
  <rect x="274" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="405" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">許容する差</text>
  <text x="405" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">日時の形式・並び順・採番</text>
  <text x="405" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せて比べる。人が承認した範囲だけ</text>
  <rect x="468.16" y="224" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="500.08" y="237.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N47</text>
  <rect x="548" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="679" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">意図した差</text>
  <text x="679" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様の変更・不具合の修正・端数処理</text>
  <text x="679" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換の一覧などに載せ、人が承認</text>
  <rect x="822" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="953" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">不一致</text>
  <text x="953" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">不具合か方針の漏れ</text>
  <text x="953" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ループへ戻す（AI は分類し直せない）</text>
  <rect x="0" y="332" width="1084" height="54" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="542" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受入の証拠: 観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧（BDD のループの 7 と 8）</text>
  <text x="542" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の結果は E2E のエビデンスと一緒に PR に付ける</text>
  <rect x="1016.16" y="320" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1048.08" y="333.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N47</text>
  <text x="542" y="412" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。golden master は現行の動きを記録するだけで、正しさは示さない（characterization test）。現行の不具合を引き継ぐか直すかは人が決める</text>
  <text x="542" y="430" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">許容する差の範囲と合格の条件を誰が決めるかは N47（未決）</text>
  <text x="542" y="448" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数・合計・キー・値の照合はデータ移行の共通の作業。処理の結果と期間の処理の比較はマイグレのチーム（§4 の表）</text>
  <text x="10" y="482" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="478" r="8" fill="var(--text)"/>
  <text x="74" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <rect x="128.0" y="470" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="160" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の受入に出す物</text>
  <rect x="274.0" y="469" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="292.0" y="482.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="316" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の項目</text>
  <path d="M394.0 478 L428.0 478" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA34)"/>
  <text x="434" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
</svg>

<!-- /diagram:a-34 -->

| 観点 | 受け持ち | 比べるもの | 合格の条件（案） |
|---|---|---|---|
| 件数 | データの照合（共通） | 移行前後のテーブルごとの件数 | 一致（捨てると決めたものを除く） |
| 合計 | データの照合（共通） | 金額・数量の合計（コントロールトータル。科目別・月別） | 一致（端数処理を変えた場合は、新しい規則で計算し直した値と一致） |
| キー | データの照合（共通） | 主キーの突き合わせ（漏れ・余り・重複） | 漏れ・余り 0 |
| 値 | データの照合（共通） | 項目ごとの値（コード値の変換・桁・端数） | データの対応表の変換の規則どおり |
| 処理の結果 | 現新比較（マイグレ） | 同じ入力を現行と新に流した結果（DB の更新・帳票・IF ファイル・画面） | 差が全部、許容する差か意図した差に分類されている |
| 期間の処理 | 現新比較（マイグレ） | 月次・締め・年次を、特定の日付のデータで流した結果 | 同上（業務継続性） |
| 時間 | 現新比較（マイグレ。案） | バッチの処理時間・画面の応答 | 現行の業務の時間帯に収まる |
| 切替 | 移行リハーサル（共通） | リハーサルの所要時間・戻しの手順 | 決めた切替の時間に収まり、戻しを 1 回は試した |

データの照合と移行リハーサルは、印 `data_migration` が「有」なら種別に関わらず行う。マイグレの案件では、同じ回で現新比較を回す。

| 差の分類 | 中身 | 扱い |
|---|---|---|
| 一致 | — | そのまま合格 |
| 許容する差 | 日時の形式・並び順・採番（業務の値でないもの） | 伏せて比べる。伏せる範囲は人が承認する |
| 意図した差 | 仕様の変更・現行の不具合の修正・端数処理の変更 | 非互換の一覧かトレーサビリティマトリックスに載せ、人が承認したものだけ |
| 不一致 | 上のどれでもない | 不具合か方針の漏れ。ループへ戻す。**AI が「許容」「意図」に分類し直すことは許さない**（現新比較方針書と非互換の一覧は hooks H3・H12 で守る案） |

- **許容する差の範囲と合格の条件を誰が決めるかは未決である**（N47）
- 観点と差の分類は IPA の資料に無く、筆者の整理である（確認事項一覧の AI-08-16）

---

## 5. ループと人の確認

**実装は [インプリメント設計「BDD のループ」](09-bdd-loop.md) §4 のループをそのまま使い、テストの観点に現新比較を足す**（同 §4.6）。比べる回は、パイロット移行・移行リハーサル・並行稼働に合わせる。差の原因の分類と、差の分類は別である。

| 分けるもの | 分け方 | 誰が付けるか |
|---|---|---|
| 差の原因 | 分かっている差・不具合・データ | 案を `legacy-analyst` が付ける |
| 差の分類（§4） | 一致・許容・意図・不一致 | 許容・意図への振り分けは人の承認が要る。AI が付けてよいのは原因の案だけ |

- 結果の記録は道具が行う
- 人の受入では、E2E のエビデンスに加えて、現新比較の結果（観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧）を確かめる

**現新比較には本番に近いデータが要る。** 一方、インプリメント設計「BDD のループ」 §6.2 は検証環境に本物の顧客のデータを使わないとしている。現行のソースと本番の写しを、どこで（顧客の環境か検証環境か）、どう伏せて AI に扱わせるかは**未決である**（N48）。現行のシステムを AI が直接動かせない場合は、顧客の環境で現行を動かして出力を受け取る形になる。

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [レガシー刷新の勘どころ（IPA のセミナー資料、2019 年。システム再構築を成功に導くユーザガイドの解説）](https://www.ipa.go.jp/archive/files/000073571.pdf) | curl で PDF を取得して読んだ（39 ページ・12,114 字）。ガイドの本体は読んでいない | §1（現行踏襲の「現行」のギャップ・業務継続性・現行システムの調査・分析） |
| [Characterization test（Wikipedia）](https://en.wikipedia.org/wiki/Characterization_test) | curl（7,448 字） | §3（golden master は正しさを示さない・揺れる値を伏せる） |
| [Surviving Legacy Code with Golden Master and Sampling（J. B. Rainsberger）](https://blog.thecodewhisperer.com/permalink/surviving-legacy-code-with-golden-master-and-sampling) | curl（14,743 字） | §3（golden master は出力のごく一部しか表さない） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-14** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 案件の種別ごとに呼ぶチームと、マイグレーションのチーム（受け持ち・担当・期待値・現新比較） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「要件定義チーム」](11-requirements-team.md) / [インプリメント設計「設計チーム」](13-design-team.md) / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) |
