# インプリメント設計 05 プロダクトの標準 — どのモジュールでも揃える 8 つの単位と、先に決める理由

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
  <rect x="226" y="432" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">プロダクトの標準</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**渡す物**: 要件定義書へ「D-2 マルチテナント要件」「D-3 セキュリティ・監査要件」、概要設計書へ「G-4 テナント分離方式」。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

---

**目的**: 設計の担当が、どのモジュールでも揃える標準の項目と、決めないと起きることを引くための頁である（素案）。

**背景**: 開発環境の標準は後から直せるが、製品の標準を後から直すと、顧客のデータ移行が発生する。

**伝えること**:

1. テナント分離・監査証跡・API など 8 つの単位は、モジュールごとに決めず、製品で共通に決める
2. 概要設計までに決める見込みである
3. マスタの配信方式（Q-33）とイベント配信基盤（Q-34）は未決である

## 全体の見取り図

**図 O-08** 標準化の 2 軸（開発環境とプロダクト）

2 つの標準化を左右の列で比べる。上の行から順に、対象・単位・変えると何が起きるか・決める時期を読む。本書が扱うのは右の列である。

<!-- diagram:o-08 -->

<svg viewBox="0 -28 1084 524" class="fit" data-name="12" role="img" aria-label="開発環境の標準化とプロダクトの標準化の比べ。開発環境はいつでも直せる。12 の単位があり、変えると開発のやり方が変わる。走りながら直してよい。プロダクトは後から直せない。8 の単位があり、変えると顧客のデータが影響を受けて移行が必要になる。概要設計までに決める。先に決めるのはプロダクトの側。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aO08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bO08" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="56" width="1084" height="66" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="56" width="104" height="66" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="122" width="1084" height="214" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="122" width="104" height="214" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="336" width="1084" height="56" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="336" width="104" height="56" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="392" width="1084" height="56" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="392" width="104" height="56" fill="var(--bg4)" stroke="var(--border)"/>
  <text x="10" y="29" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">比べる点</text>
  <rect x="114" y="0" width="400" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">開発環境の標準化</text>
  <text x="314" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いつでも直せる</text>
  <rect x="534" y="0" width="544" height="48" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="806" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">プロダクトの標準化</text>
  <text x="806" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後から直せない</text>
  <text x="9" y="94" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">対象</text>
  <rect x="114" y="62" width="400" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="120.0" y="65.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(123.08,68.58) scale(0.66) translate(-0,-0)"><path d="M12 6.2V3.4M4.6 6.8H19.4Q21 6.8 21 8.4V18.4Q21 20 19.4 20H4.6Q3 20 3 18.4V8.4Q3 6.8 4.6 6.8ZM9 16.4H15" fill="none" stroke="#3b4754" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.2 1.9a1.8 1.8 0 1 0 3.6 0a1.8 1.8 0 1 0-3.6 0ZM7 11.8a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0-3.2 0ZM13.8 11.8a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0-3.2 0Z" fill="#3b4754"/></g></g>
  <g><title>GitHub</title><rect x="120.0" y="90.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(123.1,93.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="328" y="84.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)" class="nm">Claude Code・GitHub・</text>
  <text x="328" y="100.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)" class="nm">クラウドの使い方</text>
  <rect x="534" y="62" width="544" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="806" y="92.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)" class="nm">製品のデータ構造・API・イベント</text>
  <text x="9" y="234" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">単位</text>
  <rect x="114" y="129" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">CLAUDE.md</text>
  <rect x="250" y="129" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">settings.json</text>
  <rect x="386" y="129" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">.mcp.json</text>
  <rect x="114" y="180" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="207.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">rules/</text>
  <rect x="250" y="180" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="207.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">skills/</text>
  <rect x="386" y="180" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="207.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">agents/</text>
  <rect x="114" y="231" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="258.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">hooks/</text>
  <rect x="250" y="231" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="258.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">plugins/</text>
  <rect x="386" y="231" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="258.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">memory</text>
  <rect x="114" y="282" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="309.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">agent-teams</text>
  <rect x="250" y="282" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="309.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">keybindings</text>
  <rect x="386" y="282" width="128" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="309.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">statusline 他</text>
  <rect x="534" y="129" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="668" y="148" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通マスタ DB</text>
  <text x="668" y="165" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スキーマ・命名・全社 ID の採番</text>
  <rect x="810" y="129" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="944" y="148" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通トランザクション</text>
  <text x="944" y="165" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伝票明細どうしの関連</text>
  <rect x="534" y="180" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="668" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">イベント定義</text>
  <text x="668" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">名前・項目・版・互換性</text>
  <rect x="810" y="180" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="944" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">API 規約</text>
  <text x="944" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">OpenAPI・エラー・認可</text>
  <rect x="534" y="231" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="668" y="250" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">テナント分離の実装</text>
  <text x="668" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">判定の置き場所・漏れない保証</text>
  <rect x="810" y="231" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="944" y="250" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">監査証跡の形式</text>
  <text x="944" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">誰が・いつ・何を</text>
  <rect x="534" y="282" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="668" y="301" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">法令要件の実装</text>
  <text x="668" y="318" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">電帳法・インボイス</text>
  <rect x="810" y="282" width="268" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="944" y="301" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">マスタの履歴</text>
  <text x="944" y="318" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">有効期間 / バイテンポラル</text>
  <text x="9" y="369" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">変えると</text>
  <rect x="114" y="342" width="400" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="368.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">開発のやり方が変わる</text>
  <rect x="534" y="342" width="544" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="806" y="360" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">顧客のデータが影響を受ける</text>
  <text x="806" y="377" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行が必要になる</text>
  <text x="9" y="425" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">決める時期</text>
  <rect x="114" y="398" width="400" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="314" y="424.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">走りながら直してよい</text>
  <rect x="534" y="398" width="544" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="806" y="424.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">概要設計までに決める</text>
  <text x="114" y="468" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">先に決めるのは右側。取り返しがつかないのは右側だから</text>
  <text x="10" y="490" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="478" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">本書が扱う側</text>
</svg>

<!-- /diagram:o-08 -->

左の列の内訳は、[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) の図 O-05（標準化の単位）にある。

---

## 1. 扱う仕組み

**本書が受け持つのは、次の 5 つの仕組みである。** 番号の L は工程の仕組み、X は工程をまたぐ仕組みを指す。仕組みごとの受け持ちは [システムインプリメント設計](../system-implementation-design.md) §4.2 にある。

| 仕組み（番号） | 書いてある所と、決まっていないこと |
|---|---|
| 共通データ構造（X-11） | 本書 §2 |
| イベント定義（X-12） | 本書 §2 |
| マスタ統合（L-19） | 方式案は [システム構成](../architecture/02-system.md) |
| イベント連携（L-20） | イベント配信基盤に何を使うかは未決（Q-34） |
| 既存アプリ統合（L-21） | 既存アプリの中身（Q-29）が未確認。統合か連携かは未決（Q-30） |

---

## 2. 標準化の単位

**先に決めるのは、取り返しがつかないプロダクトの側である。** 次の 8 つを、モジュールの都合でなく製品の標準として決める。

| 単位 | 標準化すること | 決めないと起きること |
|---|---|---|
| **共通マスタ DB** | スキーマ名・テーブル命名・全社 ID の採番・コード対応表の形 | モジュールごとに別のマスタができ、統合が成立しない |
| **共通トランザクション** | 伝票明細の関連（元明細 → 先明細 → 関係種別） | 分納・合算計上を表現できず、追跡が切れる |
| **イベント定義** | 名前・項目・版の付け方・互換性の壊し方 | 片方を直すともう片方が壊れる |
| **API 規約** | OpenAPI・エラーの返し方・認可の単位 | アダプタごとに作法が違い、保守できない |
| **テナント分離の実装** | テナント判定の置き場所・漏れない保証 | 1 箇所の書き忘れで他社データが見える |
| **監査証跡の形式** | 誰が・いつ・何を・どう変えたか | 監査で答えられない。後付けは困難 |
| **法令要件の実装** | 電帳法・インボイスの保存と記載事項 | データモデルからやり直しになる |
| **マスタの履歴** | 有効期間かバイテンポラルか、全マスタで統一するか | 時点指定で引くと層ごとに答えが違う |

**共通マスタ DB が標準化の単位になるのは、GrowthNow が複数のモジュールを 1 つの製品として売るためである。** 販売管理が持つ得意先と、会計が持つ取引先が別物なら「全データを保有」は名乗れない。共通マスタをハブに置く方式を採るなら、次を製品の標準として固定する。個別のモジュールの都合で決めさせると、後から統一できない。

| 決めること | 例 |
|---|---|
| スキーマの分け方 | `hub`・`integration`・各アプリのスキーマ（仮の割り当て。中身は [インフラ構成](../architecture/03-infrastructure.md) §4.1） |
| 全社 ID の形 | 取引先 `BP-00042` のような、モジュール非依存の識別子 |
| コード対応表 | 販売の `C-015` と会計の `V-098` を同じ全社 ID に結ぶ表 |
| 請求先・納入先・支払先 | **同一法人でも別に識別する**（1 つにまとめると請求と配送が破綻する） |
| 配信方式 | マスタを同期 API / イベント / CDC / 共有スキーマのどれで配るか（未決。Q-33） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-05** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | D-2・D-3・E-3・G-4 |
| 対象 | 製品のデータ構造・API・イベント・テナント分離・監査証跡など、後から直せない標準 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](../architecture/04-data.md)（共通マスタの仕分け） / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) / [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)（直せる側の標準） |
