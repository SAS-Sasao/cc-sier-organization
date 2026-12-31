# インプリメント設計 15 ハーネスの部品 — CLAUDE.md・ルール・Skill・Subagent・hooks・設定の一覧と、置き場所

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

**目的**: 開発の仕組みを作る担当が、ハーネス（AI のチームを囲む決まりと道具）に要る部品と、その置き場所・効き方を引くための頁である（案）。

**背景**: [3 つのエージェントチーム](08-agent-teams.md)は、同じ決まりと検査の中で動かす。Claude Code では、同じ設定でも置き場所と動かし方で効かなくなる項目があるため、どこに何を置くかを先に決める。

**伝えること**:

1. ハーネスは汎用版のリポジトリから案件のリポジトリへ写して配り、直しは同期の PR で届ける（D-20）
2. hooks と権限は、案件のリポジトリの `settings.json` に置く。Subagent の定義に書くと、Actions で回す実装のループでは hooks が動かない
3. 仕様書とテストの期待値は、ループの中の AI が書き換えられないように hooks（H3）で止める案である。一覧はどれも案で、1 機能を通して要るかは試していない

## 全体の見取り図

**図 A-32** ハーネスの部品と hooks（案）

上で部品の置き場所を、下で hooks がセッションのどの時点で効くかを読む。

<!-- diagram:a-32 -->

<svg viewBox="0 -28 1464 738" class="fit" data-name="14" role="img" aria-label="ハーネスの部品と hooks（案）。左の上は置き場所の 3 つ（汎用版のリポジトリ、アプリのリポジトリ、各人の手元）。左の下は 1 セッションの流れの各時点で効く hooks H1〜H13。H3、H4、H12、H8 は止め、H7、H6 は続けさせ、H13 は伏せ字に置き換える。右は、H3 が要の理由と、hooks の公式の決まり。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA32" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="30" y="204" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="204" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="252" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="252" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="300" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="300" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="348" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="348" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="396" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="396" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="444" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="444" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="492" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="492" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="540" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="540" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="588" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="588" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M12 224 L12 615" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA32)"/>
  <rect x="0" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="59.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,62.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="6.0" y="84.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,87.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="38" y="28.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">汎用版のリポジトリ（写して同期する）</text>
  <text x="38" y="45.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Skill: req-team・design-team・build-loop</text>
  <text x="38" y="62.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">req-extract・estimate・design-docs</text>
  <text x="38" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace-check・spec-gen・test-plan</text>
  <text x="38" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">e2e-evidence・review・status ほか</text>
  <text x="38" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Subagent 約 30・マイグレのチーム（/mig-team）</text>
  <text x="38" y="130.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks のスクリプト（H1〜H13）</text>
  <text x="38" y="147.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査のスクリプト・テンプレート</text>
  <rect x="364" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="370.0" y="59.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(373.1,62.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="370.0" y="84.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(373.1,87.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="402" y="28.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">アプリのリポジトリ（案件ごと）</text>
  <text x="402" y="45.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md（200 行未満）。中身はチームと</text>
  <text x="402" y="62.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">触ってよい場所・人の関門・やってはいけない</text>
  <text x="402" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">こと・完了の言い方</text>
  <text x="402" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">.claude/rules/（対象パスつき）: requirements・</text>
  <text x="402" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">design・spec-writing・testing・coding・infra・</text>
  <text x="402" y="130.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">security・migration・presentation</text>
  <text x="402" y="147.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">.claude/settings.json・.mcp.json（版を固定）</text>
  <rect x="728" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="734.0" y="72.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(737.1,75.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="766" y="62.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">各人の手元（~/.claude/）</text>
  <text x="766" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Agent Teams を有効にする設定</text>
  <text x="766" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（実験的。要件定義と設計の人だけ）</text>
  <text x="766" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">表示の好み</text>
  <text x="30" y="192" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">hooks が効く時点（上から下へ、1 セッションの流れ）</text>
  <text x="39" y="233" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SessionStart</text>
  <rect x="212" y="207" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="233" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H1 状態を読む</text>
  <text x="39" y="281" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">UserPromptSubmit</text>
  <rect x="212" y="255" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="272.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H2 顧客名</text>
  <text x="352" y="289.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">警告</text>
  <text x="39" y="329" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PreToolUse</text>
  <rect x="212" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="352" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H3 仕様書の書き換え</text>
  <text x="352" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <rect x="502" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H4 force push・本番</text>
  <text x="642" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <rect x="792" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="932" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H12 書いてよい場所</text>
  <text x="932" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <text x="39" y="377" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PostToolUse</text>
  <rect x="212" y="351" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="368.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H5 整形・lint・構文</text>
  <text x="352" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">警告</text>
  <rect x="502" y="351" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="368.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H13 MCP の出力を伏せる</text>
  <text x="642" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">置き換える</text>
  <text x="39" y="425" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SubagentStop</text>
  <rect x="212" y="399" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="416.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H7 出力の形・証拠</text>
  <text x="352" y="433.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">続けさせる</text>
  <text x="39" y="464.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">TaskCompleted</text>
  <text x="39" y="481.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">TeammateIdle</text>
  <rect x="212" y="447" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="464.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H8 成果物と検査</text>
  <text x="352" y="481.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TaskCompleted で止める</text>
  <rect x="502" y="447" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="464.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H9 未提出なら続ける</text>
  <text x="642" y="481.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TeammateIdle で続けさせる</text>
  <text x="39" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Stop</text>
  <rect x="212" y="495" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="512.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H6 速い検査</text>
  <text x="352" y="529.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">続けさせる</text>
  <text x="39" y="569" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PreCompact</text>
  <rect x="212" y="543" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="569" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H10 途中の状態</text>
  <text x="39" y="617" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SessionEnd</text>
  <rect x="212" y="591" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="617" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">H11 実行の記録</text>
  <circle cx="12" cy="216" r="8" fill="var(--text)"/>
  <circle cx="12" cy="624" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="12" cy="624" r="5" fill="var(--text)"/>
  <rect x="1100" y="0" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="71.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">H3 が要の理由</text>
  <text x="1110" y="88.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">AI は、通らないテストを消す・期待値を書き換える・</text>
  <text x="1110" y="105.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査の仕掛けを触る近道を取ることがある。合格の条件</text>
  <text x="1110" y="122.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（仕様書と期待値）を、ループの中の AI が変えられない</text>
  <text x="1110" y="139.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">場所に置く（agent_type で判定）</text>
  <rect x="1100" y="217" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="288.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">公式の決まり（2026-12-18 に確認）</text>
  <text x="1110" y="305.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Stop で続けさせるのは連続 8 回で打ち切り</text>
  <text x="1110" y="322.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（環境変数で変更可）</text>
  <text x="1110" y="339.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">TaskCompleted・TeammateIdle は終了コード 2 で</text>
  <text x="1110" y="356.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">完了を止めて差し戻す（Agent Teams）</text>
  <rect x="1100" y="434" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="514" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">Subagent の定義に書いた hooks</text>
  <text x="1110" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">プロジェクトの Subagent では -p で動かず、</text>
  <text x="1110" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Plugin の Subagent では無視される</text>
  <text x="1110" y="565" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">→ 案件の設定（settings.json）に置く</text>
  <text x="732" y="656" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。取り方は D-17・D-19（MCP で都度読み、原文を置かない。RFP は伏せない）。議事録などの伏せ字の範囲は N50（未決）</text>
  <text x="732" y="674" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill と Subagent の数は、試しに 1 機能を通してから見直す</text>
  <text x="10" y="702" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="698" r="8" fill="var(--text)"/>
  <text x="74" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり（セッション）</text>
  <circle cx="221.0" cy="698" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="221.0" cy="698" r="5" fill="var(--text)"/>
  <text x="236" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="290.0" y="690" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="322" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要の hook（合格の条件を守る）</text>
  <path d="M518.8 698 L552.8 698" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA32)"/>
  <text x="558.8" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">時間の順</text>
</svg>

<!-- /diagram:a-32 -->

| 見る所 | 引けること |
|---|---|
| §1 | どこに置くか（汎用版・案件のリポジトリ・手元） |
| §2・§3 | CLAUDE.md の章と、対象パスつきのルール |
| §4・§5 | Skill と Subagent の一覧、使える道具と許さないこと |
| §6 | hooks H1〜H13 と、H3・H4 が止める範囲 |
| §7 | 権限・環境変数と、外部接続（MCP・claude.ai のコネクタ） |

---

## 1. どこに置くか

**部品の実体は汎用版のリポジトリに置き、案件のリポジトリへ写す（D-20）。**

| 置き場所 | 置くもの | 理由 |
|---|---|---|
| **汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）** | 3 チームとインフラのチームの Skill・Subagent・hooks のスクリプト・ルールのひな形・検査と生成のスクリプト・Actions・Issue のテンプレート・文書の様式の目録・マイグレのチーム（`/mig-team`。[マイグレーションのチーム](14-migration-team.md)） | 案件をまたいで同じものを使う。`/new-project` で案件のリポジトリを作るときに写し、直しは `/sync-projects` が PR で届ける（[汎用版と試しの結果](17-harness-trial.md) §1） |
| 案件のリポジトリ（アプリ・インフラ） | 汎用版から写したもの一式（版と各ファイルのハッシュは `.harness/lock.yaml`）と、CLAUDE.md・`project.yaml`（案件の種別 `project_type`）・`.claude/rules/` の案件の固有分・`.mcp.json`・案件固有の Skill | 案件の言葉・決まり・権限。写したものの実体があるので、案件の中で読める |
| 各人の手元（`~/.claude/`） | Agent Teams を有効にする設定・表示の好み | チームを作るのは手元の対話のセッションだけ |

同期は、手でなくコマンドで行う。本リポジトリ（cc-sier）は Skill の原本を `plugins/` に置いて手でコピーしているが、手の同期は守られていないためだ（[AI 駆動開発の環境](01-claude-code.md) §2.3）。

- `.harness/lock.yaml` の版を基準に、汎用版の今・案件の今と 3 方向で比べる
- 案件で書き換えたファイルは上書きせず `.harness/conflicts/` に置き、PR で人に決めてもらう

前の版の案（Plugin で配る）を採らなかった理由は、[エージェントチームとハーネス](08-agent-teams.md) §12 にある。

---

## 2. CLAUDE.md（アプリのリポジトリのルート）

**1 ファイル 200 行未満にし、一部のファイルにだけ効く指示は §3 のルールへ移す。** どちらも公式ドキュメントの勧めである。

| 章（案） | 中身 |
|---|---|
| この案件 | 目的・顧客の業務（伏せた名前で）・用語集へのリンク |
| 案件の種別（`project_type`） | `standard` か `migration`。正本は `project.yaml` の `project_type`（[マイグレーションのチーム](14-migration-team.md)。詳しくは下） |
| 3 つのチームと触ってよい場所 | 要件定義 → `docs/01-requirements/`、設計 → `docs/02-design/`・`specs/`、実装 → `src/`・`tests/`（データ移行が「有」なら `migration/` も）。IaC はインフラのリポジトリ |
| 人の関門 | 要件の承認・設計の承認（仕様書の凍結）・受入。**関門を越えずに次へ進まない** |
| やってはいけないこと | 仕様書とテストの期待値を実装で直す・検査を弱める・本番の操作・秘密情報の読み出し・force push |
| 完了の言い方 | 主張ではなく証拠（コマンドと出力、エビデンスの場所）を書く |
| 詳細 | `.claude/rules/` の一覧 |

案件の種別の書き方:

- 混在は `migration` で、まとまりごとの種別は `scopes`。データ移行の印 `data_migration` も書く
- CLAUDE.md には作るときに `project.yaml` と同じ値を差し込み、正本の場所を書く（汎用版 0.2.0 の `payload/CLAUDE.md`）
- マイグレのチームの定義は、汎用版から写したもの（`.claude/`）に置く案

---

## 3. ルール（`.claude/rules/`。対象パスつき）

案件の決まりを、効く場所ごとに 9 つのファイルへ分ける案である。

| ファイル（案） | 効く場所 | 中身 |
|---|---|---|
| `requirements.md` | `docs/01-requirements/**` | ID の付け方・出典の書き方・未決の書き方（疑問形で、決める人と期限） |
| `design.md` | `docs/02-design/**` | 設計書の ID と外部キー・YAML の形・書き出しの決まり |
| `spec-writing.md` | `specs/**` | Gherkin の書き方（宣言的に・業務の言葉で・1 シナリオ 1 振る舞い・要件 ID のタグ）。[BDD のループ](09-bdd-loop.md) §3.2 |
| `testing.md` | `tests/**` | テストの層・名前・テストデータ・不安定なテストの扱い |
| `coding.md` | `src/**` | 規約・モジュールの依存の向き（設計のモジュール構成）・ログ |
| `migration.md` | `migration/**`・`tests/golden/**` | データ移行の決まり（印が「有」なら全種別）。現新比較の決まり・golden master を直さない・伏せる項目は現新比較方針書から読む（マイグレ・混在） |
| `infra.md` | インフラのリポジトリ全体 | IaC の決まり（何で書くかは未決（N41））・本番に触れる変更は人の承認 |
| `security.md` | 全体 | 秘密情報・個人情報・顧客名の扱い |
| `presentation.md` | `docs/**` | 人が読む形の決まり: 図の粒度・色・題と凡例、様式の選び方（[ドキュメント生成](06-docs-generation.md) §3） |

---

## 4. Skill の一覧

**入口は `/pj` の 1 つで、チームの Skill は `/pj` から順に呼ばれる**（汎用版 0.2.0 の `payload/.claude/skills/pj/SKILL.md`）。`/pj` はフェーズゲートを越えず、承認の手順を案内して止まる。

| `/pj` の入口 | 呼ぶ順 |
|---|---|
| 初回 | `/req-team` →（フェーズゲート: 要件の承認 `req/vN`）→ `/design-team` →（フェーズゲート: 設計の凍結 `spec/vN`）→ `/env-setup` → `/build-loop`（feature ごと）→ インフラのリポジトリの `/infra-team`。Q&A で選んだ範囲まで進む |
| 改訂 | `tools/impact.py` で変わった範囲を出し、当たるチームだけを初回と同じ順に呼ぶ |
| PoC | `/poc` |
| 壁打ち | `/doc-talk` |

2026-12-22 の決定では、種別がマイグレか混在のときだけ、`/pj` が要件定義チームの前に `/mig-team` を呼ぶ（汎用版 0.2.0 には無い）。

| Skill（案） | チーム | 起動 | やること |
|---|---|---|---|
| `pj` | 共通（入口） | 人 | Q&A でメタ情報（入口・範囲・環境・実行時間の上限・入力のパス）を聞いて実行の記録に残し、範囲のチームの Skill を順に呼ぶ（[汎用版と試しの結果](17-harness-trial.md) §1） |
| `req-team` | 要件定義 | 人（PM） | 要件定義チームを編成し、[要件定義チーム](11-requirements-team.md) §4 の流れと問合せ一覧（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §2）を回す |
| `req-extract` | 要件定義 | `req-elicitor` が使う | RFP の読み方（項目への分け方・出典の付け方）と、議事録・チケット・チャットの MCP での取り込み（読む範囲・読むだけの道具）と整理の型（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1） |
| `req-docs` | 要件定義 | メンバーが使う | [要件定義チーム](11-requirements-team.md) §3 の各文書のひな形と書き方 |
| `estimate` | 要件定義 | `estimator` が使う | 過去案件の型を項目で引き、工数と金額の案を出す |
| `poc` | 要件定義（PoC） | `/pj` の入口「PoC」 | `poc-builder` を呼んで `poc/` に一部の機能を作り、Vercel + Neon に出す（[汎用版と試しの結果](17-harness-trial.md) §1） |
| `design-team` | 設計 | 人（設計の担当） | 設計チームを編成し、[設計チーム](13-design-team.md) §5 の流れを回す |
| `model-gen`・`arch-gen` | 設計 | メンバーが使う | データモデル・アプリ構成（[知識からデータモデル・アプリ構成を作る](02-knowledge-generation.md)） |
| `design-docs` | 設計 | メンバーが使う | [設計チーム](13-design-team.md) §3 の各設計書の YAML の形と書き出し |
| `trace-check` | 設計 | リードが使う | [設計チーム](13-design-team.md) §4 の ID のつながりの検査 |
| `spec-gen` | 設計 | `spec-writer` が使う | Gherkin と詳細の YAML を書く（[BDD のループ](09-bdd-loop.md) §3） |
| `test-plan` | 設計 | `test-designer` が使う | 単体テスト仕様の書き方と網羅の条件（[設計チーム](13-design-team.md) §7・[BDD のループ](09-bdd-loop.md) §5） |
| `frontend-design` | 設計・実装（画面） | `ux-designer`・`implementer`・`poc-builder` が従う | Anthropic の公式の Plugin（`frontend-design@claude-plugins-official`）の Skill。ハーネスではないため写さず、案件の設定の `enabledPlugins` と Actions の `plugins` で入れる（[汎用版と試しの結果](17-harness-trial.md) §1） |
| `env-setup` | 実装 | `/pj`（設計の凍結の後） | `env-engineer` を呼び、開発の環境を用意する（D-21） |
| `build-loop` | 実装 | 2 つの経路: 手元は `/pj` から（G1）。G2 からは Issue のラベル `loop:run`（Actions） | BDD のループの 1 周を回す（[BDD のループ](09-bdd-loop.md) §4） |
| `e2e-evidence` | 実装 | `evidence-reporter` が使う | E2E の実行とエビデンスのまとめ（[BDD のループ](09-bdd-loop.md) §6） |
| `mig-team` | マイグレ（種別がマイグレか混在のときだけ） | `/pj` か人 | マイグレのチームを編成し、現行の解析と材料づくりを回す（[マイグレーションのチーム](14-migration-team.md) §2） |
| `compare` | マイグレ | `legacy-analyst` が使う | 現新比較の回し方・伏せ方・差の原因の分類の案（許容・意図への振り分けは人。[マイグレーションのチーム](14-migration-team.md) §4・§5） |
| `infra-team` | インフラ（インフラのリポジトリ） | 人 | インフラのチームを編成し、環境の設計 → IaC → plan のレビュー → 反映（PoC）か承認待ち（AWS）まで進める（[エージェントチームとハーネス](08-agent-teams.md) §6） |
| `review` | 共通 | PR | 観点を分けたレビュー（L2 の形） |
| `status` | 共通 | 人 | 案件の状態（関門・未決・ループの回数・費用）を答える |
| `doc-render` | 共通 | メンバーが使う | YAML の原本から人が読む形を作る。HTML は本 PJ の図の粒度、Word・Excel・PowerPoint は様式に流し込む（[ドキュメント生成](06-docs-generation.md) §3） |
| `doc-talk` | 共通（壁打ち） | `/pj` の入口「壁打ち」 | 人が成果物を見ながら指摘し、AI が原本の YAML・目録の体裁・図の指定を直して見せる。チームは編成しない。案件の中で直せない指摘は汎用版への要望に書く（[汎用版と試しの結果](17-harness-trial.md) §1） |
| `visual-check` | 共通 | 各チームのリードが PR の前に使う | 人が読む形（HTML・Word・Excel・PowerPoint）と画面の見かけを実際に描いて確かめ、崩れを直す（直すのは 1 回まで。残りは PR に書く） |
| `new-project`・`sync-projects` | 汎用版のリポジトリだけ | 人（ハーネスの担当） | 案件のリポジトリを作る / 汎用版の直しを、選んだ案件のリポジトリへ同期の PR で届ける（D-20。[汎用版と試しの結果](17-harness-trial.md) §1）。案件のリポジトリには写さない |

**Skill の長さは本文 2,000 語以内に収め、ひな形は `references/` に出す**（本リポジトリの Skill の決まりと同じ）。

---

## 5. Subagent の一覧

**書いてよい場所と外部接続は、Subagent の定義ではなく、案件のリポジトリの設定と hooks で絞る。** 定義のどの項目が効くかが、置き場所と動かし方で変わるためだ（公式ドキュメント。試してはいない。[確認事項一覧](../verification-items.md)の AI-08-12）。

| 動かし方 | 効かない項目 | 本書での扱い |
|---|---|---|
| Plugin で配った Subagent | `hooks`・`mcpServers`・`permissionMode` は無視される | hooks は案件の `settings.json` に置く（§6。Plugin では配らない）。MCP は `.mcp.json`、権限は `settings.json` の permissions で絞る（§7） |
| チームメイト（Agent Teams） | `skills` は効かない。`disallowedTools` は in-process 表示（全員が 1 つの端末の中で動く既定の表示）のときだけ効き、`mcpServers` は in-process では無視される | Skill と MCP は案件のリポジトリから読ませる。下の表の「使える道具」は `tools` で絞り、書いてよいパスは hooks H12 で止める |
| Actions の Subagent（`-p`） | プロジェクトの Subagent の定義（フロントマター）に書いた hooks は、そのフォルダの信頼を受け入れたあとにしか動かない。**`-p` のセッションは受け入れたことにならない**ので、動かない | hooks は案件の設定に置く（§6） |

次の表は、[要件定義チーム](11-requirements-team.md) §2・[設計チーム](13-design-team.md) §2・[エージェントチームとハーネス](08-agent-teams.md) §6・[マイグレーションのチーム](14-migration-team.md) §2 のメンバーと、[汎用版と試しの結果](17-harness-trial.md) §1 の担当をまとめたものである。定義に書ける項目（`tools`・`disallowedTools`・`model`・`permissionMode`・`maxTurns`・`skills`・`isolation` など）は、公式ドキュメントで確かめた。

| Subagent | チーム | 使える道具（案） | 許さないこと（hooks H3・H4・H12 と設定の deny） | モデル（案） |
|---|---|---|---|---|
| `req-elicitor`・`stakeholder-analyst`・`scope-analyst`・`biz-analyst`・`fr-analyst`・`nfr-analyst`・`risk-manager`・`pm-planner`・`estimator` | 要件定義 | 読む・書く（`docs/01-requirements/` だけ）・MCP（チケット・チャットは読み取り） | コードと仕様書を書く | 既定のモデル |
| `poc-builder` | 要件定義（PoC） | 読む・書く（`poc/` だけ）・Bash | `src/`・`specs/`・`tests/` を書く | 既定のモデル |
| `data-architect`・`system-architect` | 要件定義・設計 | 読む・書く・Bash（検査のスクリプト） | 本番の操作 | 上位のモデル |
| `function-designer`・`ux-designer`・`interface-designer`・`module-designer`・`spec-writer`・`spec-challenger` | 設計 | 読む・書く（`docs/02-design/`・`specs/`） | コードを書く | 既定のモデル |
| `test-designer` | 設計 | 読む・書く（`specs/unit/`） | コードとテストを書く | 既定のモデル |
| `env-engineer` | 実装 | 読む・書く（Dockerfile・`docker/`・`compose.yaml`・`.devcontainer/`）・Bash | 環境のファイル以外を書く | 既定のモデル |
| `test-writer` | 実装 | 読む・書く（`tests/`）・Bash（テストの実行） | 仕様書（単体テスト仕様を含む）を書く | 既定のモデル |
| `implementer` | 実装 | 読む・書く（`src/`）・Bash | **仕様書とテストの期待値を書く**・force push・本番の操作 | 既定のモデル |
| `release-engineer` | 実装 | 読む・書く（アプリのリポジトリの `.github/workflows/`。インフラのリポジトリは下のインフラのチームが書く） | 本番への反映（Actions だけが行う） | 既定のモデル |
| `evidence-reporter`・`ops-analyst` | 実装 | 読む・Bash（読み取りのコマンド） | 書く（PR のコメントだけ可） | 既定のモデル |
| `legacy-analyst`・`migration-mapper` | マイグレ（種別がマイグレか混在のときだけ） | 読む（現行のソース・DB の写し）・書く（`docs/01-requirements/`・`docs/02-design/` の移行の一覧・`docs/00-project/` の追随の台帳と結果の台帳の現新比較の部分。置き場所は案） | コードを書く・現行のシステムに書き込む | 既定のモデル |
| `infra-architect`・`iac-engineer`・`deploy-engineer` | インフラ（インフラのリポジトリ） | 読む・書く（順に `infra.yaml` と `docs/`、`envs/` と `modules/`、`.github/workflows/` と `docs/runs/`）・Bash | state・`*.tfvars`・`.env` を書く・本番への反映（Actions が人の承認の後に行う） | `infra-architect` は上位、ほかは既定のモデル |
| `infra-reviewer` | インフラ | 読む・Bash | 書く | 上位のモデル |
| `review-*`・`req-reviewer`・`design-reviewer` | 共通 | 読むだけ | 書く | 上位のモデル |

モデルの使い分けは案で、費用を測ってから決める（X-10）。

---

## 6. hooks の一覧

**hooks はリポジトリの `settings.json` に置く（汎用版から写す。D-20）。** 理由は §5 の表にある。

どの Subagent で起きたかは、hooks の入力の `agent_type` で見分けられる

| # | 契機（イベント） | 対象 | やること | 止めるか |
|---|---|---|---|---|
| H1 | `SessionStart` | — | 状態を読む: ブランチ・Issue・関門の状態・ループの回数・未決の一覧を要約して渡す | — |
| H2 | `UserPromptSubmit` | — | 顧客名・個人の名前・メールアドレスらしき文字列を見つけたら警告する（要件定義の入力。伏せる範囲は N50） | 警告 |
| H3 | `PreToolUse` | `Edit`・`Write` | **合格の条件を守る**: 仕様書と、確定したテストの期待値の書き換えを止める。生成物の DDL とマイグレーションの書き換えも止める（下） | 止める |
| H12 | `PreToolUse` | `Edit`・`Write` | **書いてよい場所を絞る**: `agent_type` ごとに書いてよいパス（§5 の表）以外への書き込みを止める | 止める |
| H4 | `PreToolUse` | `Bash` | force push・本番の AWS への書き込み・秘密情報の読み出しを止める。H3・H12 で守るパスへ Bash で書き込むコマンドも止める（下） | 止める |
| H5 | `PostToolUse` | `Edit`・`Write` | 整形・lint・Gherkin の構文の検査（非同期） | 警告 |
| H13 | `PostToolUse` | MCP の道具（`mcp__…`） | チケット・チャット・議事録の出力から（RFP は伏せない。D-19）顧客名・個人の名前・メールアドレス・電話番号を伏せ字に置き換えてから AI に渡す（`updatedToolOutput`。[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1。伏せる範囲は N50） | 置き換える |
| H6 | `Stop` | — | 速い検査（型・lint・単体テスト）を走らせ、落ちていれば終わらせずに続けさせる。**公式の決まりで、連続 8 回続けさせると打ち切られる**（環境変数で上限を変えられる） | 続けさせる |
| H7 | `SubagentStop` | レビュアー | 出力が決めた JSON の形か、エビデンスのファイルがあるか | 続けさせる |
| H8 | `TaskCompleted` | Agent Teams | 担当の成果物のファイルがあり、ID のつながりの検査（[設計チーム](13-design-team.md) §4）が通ったときだけ完了にする | 止める |
| H9 | `TeammateIdle` | Agent Teams | 担当の成果物が未提出なら続けさせる | 続けさせる |
| H10 | `PreCompact` | — | 途中の状態（ループの回数・残りのシナリオ）を書き出す | — |
| H11 | `SessionEnd` | — | 実行の記録（使った知識の版・回数・費用・人の介入）を残す（X-09） | — |

**H3 を置くのは、ループの合格の条件を、ループの中の AI が変えられないようにするためである。** AI のエージェントは、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る、という近道を取ることが報告されている（この頁の「出典」の aq.dev の記事）。

| H3 が守るもの | 止める相手 |
|---|---|
| `specs/features/**`・`specs/design/**`（データの対応表を含む）・`specs/unit/**`・`tests/golden/**` | `agent_type` が `implementer`・`review-*`・`release-engineer`・`legacy-analyst`・`migration-mapper` |
| 確定したテストの期待値（`tests/steps/`・`tests/unit/` のうち、PR の本文の状態の表で「確定」とした版） | 同じ。`test-writer` はループの段 3 では書けるが、確定のあとは止める（[BDD のループ](09-bdd-loop.md) §4.4） |
| 生成物の `db/schema.sql`・`db/migrations/**`（[設計チーム](13-design-team.md) §6） | 全員 |
| 現新比較方針書と非互換の一覧の「許容」「意図」の列（合意の後。パスは案: `04-plan/compare-policy.yaml`・`docs/02-design/08-migration/incompatibilities.yaml`） | 全員（AI） |

H4 が Bash で止める書き込みは、`specs/`・確定したテストへの `sed -i`・リダイレクトなどだ。コマンドの文字列で見分けるため漏れは残り、最後は CODEOWNERS と `spec-check` がマージの段で止める。

---

## 7. 設定（`settings.json`）と外部接続（`.mcp.json`・claude.ai のコネクタ）

**チケット・チャット・Microsoft 365・AWS への外部接続は、読み取りだけにする案である。**

| 設定 | 中身（案） |
|---|---|
| `permissions.deny` | `Bash(git push --force*)`・本番の AWS への書き込みのコマンド・`.env` などの読み出し |
| `permissions.allow` | テストの実行・lint・`gh` の読み取り |
| 環境変数（Actions） | `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`（本リポジトリの決まり: ヘッドレスで Subagent の完了を待たずに終わるのを防ぐ） |
| 環境変数（手元） | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`（要件定義・設計の人の手元だけ） |

| 外部接続（MCP） | 使うチーム | 権限（案） | 確かめたこと |
|---|---|---|---|
| GitHub | 全チーム | `gh` コマンドで足りるなら MCP を使わない | — |
| チケット（Backlog・Jira）・チャット（Slack） | 要件定義 | 読み取り。プロジェクト・チャンネルを限る | 公式の MCP サーバーがある（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1） |
| Microsoft 365（SharePoint・OneDrive・Outlook・Teams） | 要件定義 | 読み取り。書き込みの道具は組織の設定で止める | claude.ai のコネクタで読む案（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1。下）。Anthropic の公式の Plugin の一覧に Microsoft 365 の Plugin は無い。手元のファイルは Plugin `document-skills` |
| Playwright | 実装（E2E の調査） | 検証環境だけ | — |
| AWS（IaC の MCP・AWS MCP Server） | 設計・実装 | 読み取り（AWS MCP Server は read-only mode がある） | [環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §1 |

- **`.mcp.json` に書く MCP サーバーは版を固定する。** 固定していなかったため再現できなくなった実例がある
- **Microsoft 365 は `.mcp.json` に書かない。** claude.ai のコネクタとして claude.ai の組織の設定で管理し、版は案件の側で固定できない。道具の名前と出力の形が変わっても H13 が効くかは、実行の記録で見る
- コネクタが Agent Teams のチームメイトのセッションでも使えるかは確かめていない（確認事項一覧の AI-08-32）

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| Claude Code 公式ドキュメント（agent-teams・sub-agents・hooks・skills・memory・headless・github-actions） | curl で Markdown を取得（2026-12-18） | この頁・[エージェントチームとハーネス](08-agent-teams.md) §3 |
| [Executable Specs as Guardrails for AI Coding Agents（aq.dev。ベンダーの記事）](https://aq.dev/guides/executable-specs-for-ai-coding-agents/) | curl（14,174 字） | §6 の H3 の理由 |
| [Microsoft 365 connector（Claude の公式ドキュメント）](https://claude.com/docs/connectors/microsoft/365) | curl（15,724 字） | §7・[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1 |
| [anthropics/claude-plugins-official（marketplace.json）](https://github.com/anthropics/claude-plugins-official) | curl（190,849 バイト。Microsoft・Office・Teams・SharePoint などで検索し、Microsoft 365 の Plugin が無いことを確かめた） | §7 |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-15** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | ハーネスの部品（置き場所・CLAUDE.md・ルール・Skill・Subagent・hooks・設定と外部接続） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「要件定義チーム」](11-requirements-team.md) / [インプリメント設計「設計チーム」](13-design-team.md) / [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) / [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) |
