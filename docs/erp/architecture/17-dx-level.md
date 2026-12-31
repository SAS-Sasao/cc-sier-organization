# 17 DX レベルの判定 — DX 推進指標の 9 問で聞き取り、入口の事業へ振り分ける手順（案）

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [ビジネスアーキテクチャ](../architecture/01-business.md)から分けた頁。図では、元の文書を太い枠で示す。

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
  <rect x="226" y="138" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ビジネスアーキテクチャ</text>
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

**目的**: 企画と営業の担当が、顧客の DX レベルをヒアリングで聞き取り、どの入口の事業から提案するかを決めるための頁である（**案。設問の絞り込みと振り分けは、オーナー未確認**）。

**背景**: 狙う相手は DX レベル 3 以下の企業である（D-16）。そのレベルを測る物差しに、経済産業省と情報処理推進機構（IPA）の「DX 推進指標」を使う。

**伝えること**:

1. 聞くのは、35 問から絞った 9 問である（絞り込みは案）
2. 設問を戦略・体制と IT システムの 2 つの群で見て、どちらもレベル 3 以下なら狙う範囲とし、2 つのレベルの組み合わせで 4 通りの入口に振り分ける（案）
3. レベルを決めるしきい値、群の分け方、レベル 4 以上の扱い、ヒアリングの担い手は未決である（N40）

## 全体の見取り図

**図 Y-07** DX レベルの判定と入口への振り分け（案）

上の段が成熟度レベル 0〜5 で、レベル 3 以下が狙う範囲である。下の流れは、戦略・体制と IT システムの 2 群のレベルで 4 つの入口に分ける。データと人材の設問の使い方は §2 の表にある。

<!-- diagram:y-07 -->

<svg viewBox="0 -28 1084 654" class="fit" data-name="14" role="img" aria-label="DX レベルの判定と入口への振り分けの案。上は成熟度レベル 0〜5 の段で、レベル 3 以下が狙う範囲、4 と 5 を入れるかは未決。下は判断の流れで、戦略・体制と IT システムの 2 群のレベルで 4 つの入口に分ける。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aY07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bY07" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="140" width="354.4" height="26" rx="4" fill="color-mix(in srgb,var(--warn) 16%,var(--bg3))" stroke="var(--muted)"/>
  <rect x="364.8" y="140" width="354.4" height="26" rx="4" fill="color-mix(in srgb,var(--ok,#3b7d56) 16%,var(--bg3))" stroke="var(--muted)"/>
  <rect x="729.6" y="140" width="354.4" height="26" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <path d="M18 373 L34 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M210 373 L233 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M383 373 L430 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M308 404 L308 462" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aY07)"/>
  <path d="M490 345 L490 290 L564 290" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M490 401 L490 456 L564 456" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 290 L698 290 L698 253 L748 253" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 290 L698 290 L698 327 L748 327" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 456 L698 456 L698 419 L748 419" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 456 L698 456 L698 493 L748 493" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <text x="0" y="16" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">成熟度レベル（全設問に共通の考え方）と、狙う範囲</text>
  <rect x="0" y="84" width="172" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="86" y="105" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 0</text>
  <text x="86" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未着手</text>
  <rect x="182.4" y="74" width="172" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="268.4" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 1</text>
  <text x="268.4" y="117" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一部の部門で散発的</text>
  <rect x="364.8" y="64" width="172" height="70" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="450.8" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 2</text>
  <text x="450.8" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略・一部の部門</text>
  <rect x="547.2" y="54" width="172" height="80" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="633.2" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 3</text>
  <text x="633.2" y="107" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略・各部門</text>
  <rect x="729.6" y="44" width="172" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="815.6" y="85" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 4</text>
  <text x="815.6" y="102" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">不断の見直し・部門横断</text>
  <rect x="912" y="34" width="172" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="998" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レベル 5</text>
  <text x="998" y="97" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社会価値を創出</text>
  <text x="177.2" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DX が進んでいない</text>
  <text x="542" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存システムの移行の対象（オーナー決定 12/18）</text>
  <text x="906.8" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">狙う範囲に入れるかは未決（N40）</text>
  <text x="0" y="204" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">2 群のレベルで、入口へ振り分ける（群への当て方と振り分けは案）</text>
  <rect x="748" y="222" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="240.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AX コンサル → AX マイグレーション</text>
  <text x="916" y="257.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">経営の DX が未着手で、システムも足かせ</text>
  <text x="916" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の見直しから入る</text>
  <rect x="748" y="296" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="314.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AX マイグレーション（道筋 1）</text>
  <text x="916" y="331.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略はあるが、システムが足かせ</text>
  <text x="916" y="348.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行先として GrowthNow</text>
  <rect x="748" y="388" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="406.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AX コンサルティング（道筋 2）</text>
  <text x="916" y="423.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IT の方針はあるが、DX 戦略が不明確</text>
  <text x="916" y="440.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の見直しから GrowthNow へ</text>
  <rect x="748" y="462" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="480.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">既存システムの移行</text>
  <text x="916" y="497.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">戦略もシステムもあるが部門ごとの寄せ集め</text>
  <text x="916" y="514.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GrowthNow へ移す（オーナー決定 12/18）</text>
  <circle cx="10" cy="373" r="8" fill="var(--text)"/>
  <rect x="34" y="333" width="176" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="122" y="351.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">2 群のレベルを</text>
  <text x="122" y="369.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">聞き取る</text>
  <text x="122" y="386.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">戦略・体制: 4・10・17</text>
  <text x="122" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IT: 23・24・25</text>
  <path d="M308 342 L383 373 L308 404 L233 373 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="308" y="377.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">2 群とも 3 以下</text>
  <path d="M490 345 L550 373 L490 401 L430 373 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="490" y="377.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">IT が 0〜1</text>
  <path d="M624 262 L684 290 L624 318 L564 290 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="624" y="294.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">戦略が 0〜1</text>
  <path d="M624 428 L684 456 L624 484 L564 456 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="624" y="460.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">戦略が 0〜1</text>
  <rect x="208" y="462" width="200" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="308" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">狙う範囲に</text>
  <text x="308" y="498" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">入れるかは未決</text>
  <text x="308" y="515" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どちらかが 4 以上。N40</text>
  <text x="406.5" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="316" y="437" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="498" y="283" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="498" y="449" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="706" y="246" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="706" y="343" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="706" y="412" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="706" y="509" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="10" y="558" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="554" r="8" fill="var(--text)"/>
  <text x="74" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <path d="M142.0 545 L156.0 554 L142.0 563 L128.0 554 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="162" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分かれ道</text>
  <rect x="228.0" y="546" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="260" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">狙う範囲（レベル 3 以下。D-16）</text>
  <rect x="470.72" y="546" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="502.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入れるかは未決</text>
  <path d="M604.72 554 L638.72 554" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aY07)"/>
  <text x="644.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">振り分けの流れ（案）</text>
  <path d="M782.72 554 L816.72 554" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aY07)"/>
  <text x="822.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の側</text>
  <text x="0" y="596" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。</text>
  <text x="0" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">設問の絞り込み・群の分け方・振り分けは案で、オーナー未確認。群のレベルを決めるしきい値は未決（N40）。</text>
</svg>

<!-- /diagram:y-07 -->

レベルの付け方は §1、聞く設問は §2、入口の決め方は §3、指標そのものの説明は §4 にある。狙う顧客の条件の全体は [ビジネスアーキテクチャ](01-business.md) §2、道筋 1・2 は同 §1.2 にある。

**出典**: [「DX推進指標」のガイダンス](https://www.meti.go.jp/policy/it_policy/investment/dx-suishin-guidance.pdf)（2026 年 8 月、84 ページ。以下「ガイダンス」）。この頁の p. は PDF のページ番号（下端に印刷されたページ番号より 1 大きい）。

---

## 1. 成熟度レベルの付け方

**35 問は、どれも 0〜5 の同じ考え方で答える**（p.18）。全社戦略の有無と広がりで 3 段にまとめる（**まとめ方は案**。段の文言は p.18 から取った）。

| レベル | 考え方（p.18） | GrowthNow から見た読み（案） |
|---|---|---|
| 0 未着手 / 1 一部の部門での散発的実施 | 全社戦略が無いか明確でない（段のまとめは案） | **DX が進んでいない**。業務の見直しとシステムの入れ替えの両方が要る |
| 2 全社戦略に基づく一部の部門での戦略的実施 / 3 全社戦略に基づく各部門での実施 | 全社戦略はあるが、各部門の取組をまとめたもの | 部門ごとのシステムの寄せ集めが残りやすく、**既存システムを GrowthNow へ移す**余地がある（[ビジネスアーキテクチャ](01-business.md) §3.1 の訴求点 1 の「1 つにする」が効く） |
| 4 全社戦略に基づく不断の見直し・部門横断的な実施 / 5 個社の取組を超え、社会価値を創出している | 全社戦略が浸透し、不断に見直し、部門横断で実施。5 は個社を超えた取組 | 全社最適がすでに進んでいる |

回答の決まり（p.20・p.21）: 要件を**全て**満たすレベルを選ぶ。部門が無い中堅・中小企業は「部門」を役割・チームに読み替えてよい。

---

## 2. ヒアリングで聞く設問（案）

**35 問を全部聞くのは商談の場では多いため、GrowthNow と道筋の判断に効く 9 問に絞る**（絞り込みは案）。設問の文はガイダンス p.24〜p.79 の要旨。

| 群 | 設問 | 要旨 | 何に使うか |
|---|---|---|---|
| 戦略・体制 | 4 / 10 / 17 | 経営者自らが DX 戦略を構築しているか / 全社を巻き込む推進体制があるか / 推進の責任者が組織上に位置づけられ任命されているか | 道筋 2（AX コンサルティング）の要否。商談で誰と話すか |
| IT システム | 23 / 24 / 25 | 情報資産の現状を分析・評価しているか / 技術的負債を生まない全社戦略と対策があるか / 既存の IT システムとデータが新しい技術と短期間に連携できているか | 道筋 1（AX マイグレーション）の要否。GrowthNow の連携・AI の訴求 |
| データ | 5 / 6 | データマネジメントの全社戦略があるか / 経営陣がデータを資産と認識し活用しているか | 訴求点の選び方（守りか攻めか。[ビジネスアーキテクチャ](01-business.md) §3） |
| 人材 | 22 | DX を推進する人材のスキルと量が明確で、確保しているか | 伴走（ビジネスアーキテクチャ §3.1 の訴求点 7）の重み |

定量指標（任意）のうち、データ鮮度・決算処理スピード・業務プロセスのデジタル化率は、受け渡しの削減（ビジネスアーキテクチャ §4）と訴求点（同 §3）の根拠に使える（p.19）。

**採らなかった設問と理由（案）**

| 設問 | 中身 | 採らなかった理由 |
|---|---|---|
| 1〜3・8・9 | 企業間連携、社会課題、ビジネスモデルの変革 | 経営ビジョン・事業の変革の設問で、入口の振り分けに直接は効かない |
| 7 | サプライチェーン内の取引先とのデータ連携 | ERP に効くが、法令・ガイドラインに基づく方針の有無を問う設問。入れるかは N40 で決める |
| 11〜16・18・19 | 外部リソース、役割と権限、投資・予算、マインドセット等 | 体制は 10・17 で代表させた。15（DX の予算を IT の保守予算と別に管理しているか）は投資の余力に効く可能性があり、入れるかは N40 で決める |
| 20・21 | スキルの明確化、リテラシー教育 | 人材は 22 で代表させた |
| 26〜29 | サイバーセキュリティ | 入口の振り分けには使わない |
| 30・31 | 成果指標の設定と評価、取締役会のモニタリング | 導入後の評価に効く。31 は取締役会設置会社が前提 |
| 32〜35 | 対外発信・開示 | 中小企業の商談では聞きにくいと考える（未確認） |

---

## 3. 判定と、入口への振り分け

**レベル 3 以下を狙う範囲とし、レベル 2〜3 も既存システムの移行の対象とする**（D-16）。群に当てはめ、**戦略・体制と IT システムの 2 つの群がどちらもレベル 3 以下の企業を狙う範囲とする**（群への当て方と振り分けは案）。

| 戦略・体制（4・10・17） | IT システム（23・24・25） | 読み | 入口 |
|---|---|---|---|
| 0〜1 | 0〜1 | 経営の DX が始まっておらず、システムも足かせ | AX コンサルティング → AX マイグレーション |
| 2〜3 | 0〜1 | 全社戦略はあるが、システムが足かせ | AX マイグレーション（道筋 1） |
| 0〜1 | 2〜3 | IT の方針はあるが、DX 戦略・推進体制が明確でない | AX コンサルティング（道筋 2） |
| 2〜3 | 2〜3 | 戦略もシステムもあるが、部門ごとの寄せ集め | **既存システムの移行**で GrowthNow へ（D-16）。道筋 1 に含めて請けるか、直接の導入として受けるかは未確認 |
| どちらかが 4 以上 | — | 少なくとも片方の群で全社最適が進んでいる | 狙う範囲に入れるかは未決（N40） |

- 既存顧客にも同じヒアリングを当て、売り方の順と入口の事業を挟むかの判断に使う（案）
- 聞くのは**顧客の自己申告**で、IPA への提出とは別。提出済みなら結果とベンチマークレポートを見せてもらう（案）
- AX コンサルティングの中で自己診断と提出を支援すれば、顧客はベンチマークと融資の金利の優遇を受けられる可能性がある。訴求に使える（案。融資の条件は公庫の側で確かめていない）
- **しきい値（群の何問がそのレベルなら群のレベルとするか）、群の分け方、レベル 4 以上の扱い、ヒアリングの担い手は未決**（N40）

---

## 4. DX 推進指標の作り

経営者と社内の関係者が DX の現状と課題を共有するための**自己診断の指標**で、規模・業種を問わず全事業者が対象（p.4・p.6・p.9）。デジタルガバナンス・コード 3.0 の 5 つの柱ごとに設問があり、「望ましい方向性」に基づく **35 問**（設問 1〜35）を**成熟度レベル 0〜5 で答える**（p.13・p.17。35 問は p.24〜p.79 で数えた）。使うのは 2026 年 2 月の改訂版である。

| 項目 | 中身（ガイダンスの記載） |
|---|---|
| 5 つの柱 | 1 経営ビジョン・ビジネスモデル / 2 DX 戦略 / 3 DX 戦略の推進（3-1 組織づくり・3-2 デジタル人材・3-3 IT システム・サイバーセキュリティ）/ 4 成果指標と見直し / 5 ステークホルダーとの対話（p.13） |
| 設問の種類 | 定性指標が 2 種類。「認定基準」に基づく設問（している／していない。DX 認定を取っていない事業者は回答必須）と、「望ましい方向性」に基づく設問（レベル 0〜5）。ほかに定量指標（任意）（p.13・p.16・p.17・p.19） |
| 提出すると | IPA に提出すると、全国や業界内での位置づけが分かるベンチマークレポートを受け取れる。提出した中小企業者は、設備投資等の資金について日本政策金融公庫から基準利率より 0.2% 低い利率で融資を受けられる（p.8・p.9） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（ビジネスアーキテクチャから分けた） |
| ドキュメント種別 | 手順の頁（**案**） |
| 文書 ID | **AR-17** |
| 元の文書 | **AR-01** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 顧客の DX レベルの判定（聞く設問・レベルの付け方・入口の事業への振り分け） |
| 決めたいこと | しきい値・群の分け方・レベル 4 以上の扱い・ヒアリングの担い手（N40）の判断材料。**決定ではない** |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ビジネスアーキテクチャ](01-business.md)（元の頁） / [アーキテクチャ全体像](00-overview.md) / [未決事項台帳](../open-questions.md) |
