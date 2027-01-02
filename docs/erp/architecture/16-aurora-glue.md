# 16 Aurora と Glue への反映 — スキーマと用語の定義を、どの経路と承認の順番で入れるか（素案）

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [インフラ構成](../architecture/03-infrastructure.md)から分けた頁。図では、元の文書を太い枠で示す。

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
  <rect x="518" y="106" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">インフラ構成</text>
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

**目的**: 反映の仕組みを作る担当が、何をどの経路で Aurora と Glue Data Catalog（AWS のデータの台帳）に入れ、誰が承認するかを確かめる頁である（素案）。

**背景**: Aurora は外と通信しない区画に置くので、GitHub から直接は届かない。そこで、定義を入れる経路と承認を先に決めておく。[AI 駆動開発の将来像](06-ai-driven-future.md) の ⑥「反映」に当たる。AI が作ったかどうかで経路を変えず、製品の開発では PoC 段階から同じ経路を使う。

**伝えること**:

1. 定義（構造・リファレンス値・意味）は GitHub の PR を通す案で、業務の値は GitHub に置かない。このうち意味は、原本を GitHub に置くかがまだ未決である（N7）
2. Aurora へは VPC の中で 1 回だけ動くタスクが書き（推しの案）、Glue へは Actions が API で書く
3. 同じ版を開発・検証・本番の順に当てる。移行ツール（N15）と本番の承認者（N17）は未決である

## 全体の見取り図

**図 A-13** Aurora と Glue への入口と経路（検証段階以降の形）

左の 5 つの入口から右の AWS へ読む。定義（①②③）は GitHub を通り、業務の値（④⑤）は通らない。Aurora へは VPC の中のタスクが書き、Glue へは API で書く。

<!-- diagram:a-13 -->

<svg viewBox="0 -28 1084 668" class="fit" data-name="14" role="img" aria-label="Aurora と Glue Data Catalog への入口は 5 つ。定義の 3 つは GitHub の PR と Actions を通り、業務の値と初期移行は GitHub を通らずに製品の入口から Aurora に入る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA13" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="0" width="296" height="332" rx="8" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="521" y="0" width="562" height="556" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="530.0" y="6.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(533.1,9.1) scale(0.395) translate(-0,-0)"><g id="A13i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A13i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A13i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="530.0" y="7.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(532.8,9.8) scale(0.36) translate(-0,-0)"><g id="A13i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A13i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A13i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="532" y="150" width="352" height="324" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <path d="M184 76 L216 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 156 L216 156" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 234 L216 234" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M376 93 L388 93" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M376 213 L388 213" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M496 93 L508 93 L508 50 L700 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M496 213 L516 213 L516 84 L700 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M750 100 L750 130 L680 130 L680 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M920 74 L986 74 L986 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 259 L722 259" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 360 L544 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 360 L722 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 516 L544 516" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M570 484 L570 466" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 435 L722 435" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M864 360 L898 360" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA13)"/>
  <text x="0" y="16" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口（何を入れるか）</text>
  <text x="218" y="20" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub（定義の原本と承認）</text>
  <g><title>GitHub</title><rect x="414.0" y="4.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(417.1,7.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="560" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS（環境ごとのアカウント: 開発・検証・本番）</text>
  <rect x="0" y="40" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">① 構造</text>
  <text x="92" y="72" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/migrations/</text>
  <text x="92" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版番号つき SQL</text>
  <text x="92" y="106" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">表・列・制約・RLS・権限</text>
  <rect x="0" y="120" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="143.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">② リファレンス値</text>
  <text x="92" y="160.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/reference/*.yaml</text>
  <text x="92" y="177.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">区分・コード体系・税率</text>
  <rect x="0" y="198" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="221.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">③ 意味（カタログ）</text>
  <text x="92" y="238.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">catalog/*.yaml</text>
  <text x="92" y="255.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">用語集・フォーム・参照リンク</text>
  <rect x="216" y="40" width="160" height="226" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="222.0" y="129.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(225.1,132.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>PostgreSQL</title><rect x="222.0" y="154.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(225.1,157.6) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="310" y="72.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Pull Request</text>
  <text x="310" y="89.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">①②③ を同じ PR で</text>
  <text x="310" y="106.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">審査する</text>
  <text x="310" y="123.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions validate:</text>
  <text x="310" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い捨ての</text>
  <text x="310" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PostgreSQL に</text>
  <text x="310" y="174.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">当てて検査</text>
  <text x="310" y="191.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">V1〜V8・SQL の</text>
  <text x="310" y="208.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">静的検査</text>
  <text x="310" y="225.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS が</text>
  <text x="310" y="242.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認</text>
  <rect x="388" y="60" width="108" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="442" y="80.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">deploy-db</text>
  <text x="442" y="97.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ後</text>
  <text x="442" y="114.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">①②</text>
  <rect x="388" y="180" width="108" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="442" y="200.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">sync-catalog</text>
  <text x="442" y="217.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">deploy-db の</text>
  <text x="442" y="234.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後。③</text>
  <rect x="700" y="34" width="220" height="66" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS IAM</title><rect x="706.0" y="43.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(709.1,46.6) scale(0.24688) translate(-0,-0)"><g id="A13i2Icon-Architecture/48/Arch_AWS-Identity-and-Access-Management_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i2Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A13i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M12,47 L52,47 L52,18 L12,18 L12,47 Z M54,17 L54,48 C54,48.552 53.553,49 53,49 L11,49 C10.447,49 10,48.552 10,48 L10,17 C10,16.448 10.447,16 11,16 L53,16 C53.553,16 54,16.448 54,17 L54,17 Z M35,39 L47,39 L47,37 L35,37 L35,39 Z M45,35 L49,35 L49,33 L45,33 L45,35 Z M35,35 L41,35 L41,33 L35,33 L35,35 Z M22.5,37.5 C22.5,37.776 22.725,38 23,38 C23.275,38 23.5,37.776 23.5,37.5 C23.5,37.224 23.275,37 23,37 C22.725,37 22.5,37.224 22.5,37.5 L22.5,37.5 Z M25.5,37.5 C25.5,38.522 24.882,39.401 24,39.788 L24,42 L22,42 L22,39.788 C21.118,39.401 20.5,38.522 20.5,37.5 C20.5,36.122 21.621,35 23,35 C24.379,35 25.5,36.122 25.5,37.5 L25.5,37.5 Z M16,42.995 L29.995,43 L29.996,41 L27,41 L27,39 L29.997,39 L29.998,37 L27,37 L27,35 L29.999,35 L30,33.005 L16.005,33 L16,42.995 Z M18,31.001 L28.001,31.004 L28.002,26 C28.002,24.976 27.2,24.273 26.722,23.945 C25.847,23.345 24.174,23 23.002,23 L23,23 C20.873,23 18.003,24.232 18.002,26 L18,31.001 Z M14.293,44.701 C14.105,44.513 14,44.259 14,43.994 L14.005,32 C14.005,31.447 14.453,31 15.005,31 L16,31 L16.002,26 C16.003,22.911 19.876,21 23,21 L23.002,21 C24.567,21 26.653,21.473 27.854,22.295 C29.239,23.246 30.003,24.562 30.002,26 L30.001,31.005 L31,31.006 C31.266,31.006 31.52,31.111 31.707,31.299 C31.895,31.487 32,31.741 32,32.006 L31.995,44 C31.995,44.553 31.547,45 30.995,45 L15,44.994 C14.734,44.994 14.48,44.889 14.293,44.701 L14.293,44.701 Z M47,30 L49,30 L49,28 L47,28 L47,30 Z M35,30 L44,30 L44,28 L35,28 L35,30 Z" id="A13i2AWS-Identity-and-Access-Management_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>GitHub</title><rect x="706.0" y="68.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(709.1,71.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>OpenID Connect</title><rect x="731.0" y="43.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(734.1,46.6) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="836.5" y="54.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">IAM ロール</text>
  <text x="836.5" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GitHub の OIDC で引受</text>
  <text x="836.5" y="88.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">環境ごとに別ロール</text>
  <text x="544" y="170" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">VPC（環境ごと）</text>
  <text x="544" y="190" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">プライベートサブネット</text>
  <text x="722" y="190" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">隔離（外と通信しない）</text>
  <rect x="544" y="204" width="154" height="110" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon ECS</title><rect x="550.0" y="235.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(553.1,238.6) scale(0.24688) translate(-0,-0)"><g id="A13i3Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i3Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A13i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A13i3Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS Secrets Manager</title><rect x="550.0" y="260.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(553.1,263.6) scale(0.24688) translate(-0,-0)"><g id="A13i4Icon-Architecture/48/Arch_AWS-Secrets-Manager_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i4Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A13i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M31.24,34.64 C31.24,35.059 31.581,35.4 32,35.4 C32.419,35.4 32.76,35.059 32.76,34.64 C32.76,34.221 32.419,33.88 32,33.88 C31.581,33.88 31.24,34.221 31.24,34.64 L31.24,34.64 Z M29.24,34.64 C29.24,33.118 30.478,31.88 32,31.88 C33.521,31.88 34.76,33.118 34.76,34.64 C34.76,35.808 34.027,36.804 33,37.205 L33,40 L31,40 L31,37.205 C29.972,36.803 29.24,35.808 29.24,34.64 L29.24,34.64 Z M39,31 L25,31 L25,41 L39,41 L39,39 L37,39 L37,37 L39,37 L39,35 L37,35 L37,33 L39,33 L39,31 Z M27,29 L36.999,29 L37,25 C37,24.135 36.424,23.141 35.457,22.341 C34.443,21.501 33.152,21 32.003,21 L32.001,21 C29.618,21 27.001,23.093 27,25 L27,29 Z M39,25 L38.999,29 L40,29 C40.553,29 41,29.448 41,30 L41,42 C41,42.552 40.553,43 40,43 L24,43 C23.447,43 23,42.552 23,42 L23,30 C23,29.448 23.447,29 24,29 L25,29 L25,25 C25.001,21.971 28.469,19 32.001,19 L32.003,19 C33.628,19 35.351,19.657 36.732,20.801 C38.174,21.994 39.001,23.525 39,25 L39,25 Z M15.489,43.95 L17.11,42.777 C15.029,39.902 13.859,36.538 13.676,33 L16,33 L16,31 L13.678,31 C13.871,27.483 15.04,24.14 17.11,21.281 L15.489,20.108 C13.172,23.311 11.873,27.058 11.678,31 L10,31 L10,33 L11.676,33 C11.861,36.962 13.16,40.731 15.489,43.95 L15.489,43.95 Z M42.747,46.918 C39.88,48.993 36.527,50.162 33,50.35 L33,48 L31,48 L31,50.35 C27.471,50.162 24.118,48.994 21.25,46.918 L20.078,48.538 C23.289,50.862 27.049,52.161 31,52.35 L31,54 L33,54 L33,52.35 C36.951,52.16 40.709,50.862 43.919,48.538 L42.747,46.918 Z M21.25,17.14 C24.118,15.064 27.471,13.895 31,13.707 L31,16 L33,16 L33,13.707 C36.527,13.896 39.88,15.065 42.747,17.14 L43.919,15.52 C40.709,13.196 36.951,11.897 33,11.707 L33,10 L31,10 L31,11.707 C27.048,11.897 23.289,13.196 20.078,15.52 L21.25,17.14 Z M52.319,31 C52.125,27.058 50.826,23.311 48.509,20.108 L46.887,21.281 C48.958,24.14 50.127,27.483 50.319,31 L48,31 L48,33 L50.322,33 C50.138,36.538 48.969,39.902 46.887,42.777 L48.509,43.95 C50.838,40.731 52.136,36.962 52.322,33 L54,33 L54,31 L52.319,31 Z M45.026,20.416 L51.185,14.256 L49.771,12.842 L43.612,19.002 L45.026,20.416 Z M18.971,43.642 L12.811,49.802 L14.225,51.216 L20.386,45.056 L18.971,43.642 Z M23.246,21.833 L11.586,10.173 L10.172,11.587 L21.832,23.247 L23.246,21.833 Z M43.303,41.89 L53.826,52.413 L52.412,53.827 L41.888,43.304 L43.303,41.89 Z" id="A13i4AWS-Secrets-Manager_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="635" y="220.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">マイグレーション</text>
  <text x="635" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">用タスク</text>
  <text x="635" y="255.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Fargate・</text>
  <text x="635" y="272.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 回だけ</text>
  <text x="635" y="289.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">接続情報は</text>
  <text x="635" y="306.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Secrets Manager</text>
  <rect x="544" y="328" width="154" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon ECS</title><rect x="550.0" y="349.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(553.1,352.1) scale(0.24688) translate(-0,-0)"><g id="A13i5Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i5Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A13i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A13i5Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="635" y="347" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務アプリ・</text>
  <text x="635" y="365" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ハブサービス</text>
  <text x="635" y="382" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS（図 E-01）</text>
  <rect x="544" y="404" width="154" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="621" y="422.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取込ワーカー</text>
  <text x="621" y="439.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数と合計を</text>
  <text x="621" y="456.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">照合して登録</text>
  <path d="M722.0,211.0 A71.0,7.0 0 0 1 864.0,211.0 V459.0 A71.0,7.0 0 0 1 722.0,459.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M722.0,211.0 A71.0,7.0 0 0 0 864.0,211.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon Aurora</title><rect x="728.0" y="318.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(731.1,321.1) scale(0.24688) translate(-0,-0)"><g id="A13i6Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i6Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A13i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A13i6Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="728.0" y="343.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(731.1,346.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="807" y="269" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Amazon</text>
  <text x="807" y="287" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Aurora</text>
  <text x="807" y="304" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PostgreSQL</text>
  <text x="807" y="321" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub / sales</text>
  <text x="807" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">production</text>
  <text x="807" y="355" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm / ext</text>
  <text x="807" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting</text>
  <text x="807" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">integration</text>
  <text x="807" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ロール: 所有者・</text>
  <text x="807" y="423" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリ・読み取り</text>
  <rect x="898" y="204" width="180" height="236" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Glue</title><rect x="904.0" y="311.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(907.1,314.1) scale(0.24688) translate(-0,-0)"><g id="A13i7Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i7Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A13i7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A13i7AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1002" y="249.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AWS Glue</text>
  <text x="1002" y="267.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Data Catalog</text>
  <text x="1002" y="284.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">VPC の外（API で書く）</text>
  <text x="1002" y="301.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">技術メタ: 自動検出</text>
  <text x="1002" y="318.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（取り込みはプレビュー）</text>
  <text x="1002" y="335.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務文脈: 用語集・</text>
  <text x="1002" y="352.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">フォーム・参照リンク</text>
  <text x="1002" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（③ で書く）</text>
  <text x="1002" y="386.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アカウント ×</text>
  <text x="1002" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">リージョンに 1 つ</text>
  <path d="M544.0,490.0 V550.0 H698.0 V490.0 H608.7 L599.4,484.0 H547.0 L544.0,490.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="550.0" y="509.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(553.1,512.1) scale(0.24688) translate(-0,-0)"><g id="A13i8Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i8Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A13i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A13i8Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A13i8Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="635" y="507.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">S3 取込バケット</text>
  <text x="635" y="524.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">VPC エンドポイント</text>
  <text x="635" y="541.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">経由</text>
  <text x="218" y="290" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検証・本番は GitHub Environments の</text>
  <text x="218" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">承認後に動く。OIDC のトークンに</text>
  <text x="218" y="324" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">環境名が入り、ロールを環境ごとに絞る</text>
  <rect x="0" y="325" width="184" height="70" rx="4" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="347.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">④ 業務の値</text>
  <text x="92" y="364.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先・品目・従業員・伝票</text>
  <text x="92" y="381.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者・外部システム</text>
  <rect x="0" y="486" width="184" height="60" rx="4" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="503.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">⑤ 初期移行</text>
  <text x="92" y="520.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存アプリ・顧客の旧システム</text>
  <text x="92" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一括のファイル</text>
  <text x="216" y="444" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">④⑤ は GitHub を通さない。</text>
  <text x="216" y="463" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成 §6.2: 顧客の値を置かない）</text>
  <text x="216" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">④ は流れ 3〜5、⑤ は流れ 9（インフラ構成 §2）</text>
  <text x="604" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">OIDC で引き受け</text>
  <text x="688" y="145" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ecs:RunTask</text>
  <text x="992" y="150" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">③ API</text>
  <text x="360" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">画面・API（CloudFront → ALB）</text>
  <text x="360" y="508" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ファイル（一括）</text>
  <text x="712" y="500" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">①② はこのタスクが Aurora に当てる: ①DDL → ②upsert</text>
  <text x="712" y="517" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">破線 = Glue が Aurora から自動検出（プレビュー）</text>
  <text x="10" y="578" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,568.0 A13.0,4.0 0 0 1 76.0,568.0 V580.0 A13.0,4.0 0 0 1 50.0,580.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,568.0 A13.0,4.0 0 0 0 76.0,568.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M113.9,568.0 V584.0 H139.9 V568.0 H124.8 L123.3,564.0 H116.9 L113.9,568.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="145.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <path d="M259.92 574 L293.92 574" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA13)"/>
  <text x="299.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流し込む経路</text>
  <path d="M389.92 574 L423.92 574" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA13)"/>
  <text x="429.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">自動検出（プレビュー・未確認）</text>
  <text x="1078" y="602" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="611" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="263.56" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="611" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="348" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="611" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="438.44" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="611" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="545.32" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="611" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="654.12" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="611" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="626.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="611" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="626.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="611" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="958.68" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="611" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="1041.56" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-13 -->

⑥ 反映は、GrowthNow 専用の部品を作る流れ（図 A-10）のソリューションの段と、[インプリメント設計「クラウド」](../implementation/04-cloud.md) §3「AI 駆動開発で AWS を使うところ」に当たる。AI 駆動開発の将来像の生成の段階 G3 は、「AI が作った DDL をこの経路に乗せる」段階である。

**前提**: [インフラ構成](03-infrastructure.md) §0 の仮置きに従う。PoC 段階の記述は AWS で PoC をする場合の形である（PoC 段階は Vercel。D-12）。1 つの DB を全テナントで共有する形は未決である（Q-03）。

**決まっていないこと**

| 未決 | 番号 | 効く所 |
|---|---|---|
| 移行ツールを何にするか | N15 | §2 |
| リファレンス値（②）と業務の値（④）の境目 | N16 | §1・§2 |
| 本番の適用の承認者と、作業の時間帯 | N17 | §4 |
| Glue のカタログを全環境に持つか | N18 | §3 |
| Aurora の自動検出の一般提供を待つか、クローラで始めるか | N19 | §3 |
| 定義の原本を GitHub に置くか（③ の前提。[データの意味の管理](13-data-meaning.md) §3.1） | N7 | §1 |

---

## 1. 入口は 5 つ

**GitHub を通すのは定義（①②③）だけで、業務の値（④⑤）は置かない。**

| 入口 | 入れるもの | 原本 | 通り道 | 入れる先 | 段階（[インフラ構成](03-infrastructure.md) §7.2） |
|---|---|---|---|---|---|
| ① 構造 | 表・列・制約・索引、RLS（行レベルセキュリティ）のポリシー、ロールと権限 | GitHub `db/migrations/`（版番号つきの SQL） | PR → Actions `deploy-db` → OIDC → ECS の 1 回実行タスク | Aurora の全スキーマ（PoC 段階は RDS PostgreSQL） | PoC |
| ② リファレンス値 | 区分・コード体系・税率・通貨・祝日など、製品として持つ値 | GitHub `db/reference/*.yaml` | ① と同じタスクの後半で upsert | Aurora（置き場所は [データモデル](04-data.md) の N1 で未決） | PoC |
| ③ 意味 | 用語集、フォーム（データモデルの区分・決める人・正本・履歴）、参照リンク | GitHub `catalog/*.yaml` | PR → Actions `sync-catalog` → OIDC → Glue の API | Glue Data Catalog | 検証 |
| ④ 業務の値 | 取引先・品目・組織・従業員・伝票 | 製品（Aurora が正本） | 画面・API・ファイル取込（[インフラ構成](03-infrastructure.md) §2 の 3〜5） | Aurora | PoC |
| ⑤ 初期移行 | 既存アプリ・顧客の旧システムの値 | 移行元 | S3 取込バケット → 取込ワーカー（同 §2 の 9。件数と合計を照合） | Aurora | 検証〜本番 |

業務の値を GitHub に置かない理由は 3 つ。

- 顧客のデータを開発の道具に持ち込まない（[インフラ構成](03-infrastructure.md) §6.2「本番のデータを開発に持ち込まない」）
- 量と頻度が違う。定義は月に数回の PR、業務の値は毎日の入力
- 承認する人が違う。定義はアーキ担当・スチュワード、業務の値は各業務の担当（[エンティティの一覧](14-entity-list.md) §2「決める（業務）」）

③ は**定義の原本を GitHub に置く前提**で、置くかは未決である（N7）。PR の検査 V1〜V8 は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5 の機械検査だ。

**② と ④ の境目は未決（N16。[データモデル](04-data.md) の N1（全テナント共通のコードを置くスキーマ）と一緒に決める）。** 本書では「全テナントに共通、または製品として出荷する値（税率・通貨など）」を ②、「テナントごとに顧客が決める値（勘定科目の追加・品目分類など）」を ④ と置いた。

---

## 2. Aurora に構造を入れる（①②）

**Aurora は隔離サブネットにあり外と通信しない**（[インフラ構成](03-infrastructure.md) §6.1）ため、Actions の実行環境からは届かない。**VPC の中で SQL を流す役**が要り、案 A を推す。

| 案 | 中身 | 良い点 | 弱い点 | 判定 |
|---|---|---|---|---|
| **A ECS 1 回実行タスク** | Actions が `aws ecs run-task` で、マイグレーション用のタスクを 1 回だけ動かす。アプリと同じイメージに移行ツールを入れる | 業務アプリと同じ経路を通る（PoC 段階は公開サブネット → DB、検証段階以降はプライベート → 隔離）。**GitHub に DB の接続情報を置かない**。基盤が増えない | タスクの終了を待って結果を拾う処理を書く。ログは CloudWatch Logs で見る | **推す** |
| B VPC 内のランナー | ジョブそのものを VPC の中で動かす | ワークフローに SQL の実行を直接書ける | 動かす基盤が 1 つ増える。ランナーに広い権限が付きやすい | 次点 |
| C RDS Data API | HTTPS の API で SQL を送る | ネットワークの経路が要らない | Aurora のどの構成で使えるか、DDL を流せるかを**確認していない** | 保留 |
| D 人が踏み台から流す | 作業者が手で流す | すぐできる | 記録が残らず、承認と実行が切れる | 採らない（PoC 段階の初回だけ可） |
| E アプリの起動時に流す | コンテナの起動時にマイグレーションを流す | 仕組みが要らない | 複数のタスクが同時に流す。失敗するとアプリが起動しない | 採らない |

**PoC 段階の扱い**: コンテナは公開サブネット（[インフラ構成](03-infrastructure.md) §5）、DB は RDS PostgreSQL（同 §7.2）である。**マイグレーション用タスクも PoC 段階では公開サブネット（パブリック IP あり、ALB からの通信は受けない）で動かし、検証段階でプライベートへ移す**。

**タスクの中の手順（案 A）**

1. タスクのロールで、Secrets Manager から**移行用のロール**の接続情報を読む
2. ロックの待ち時間に上限をかける（業務を止めないため。値は未定）
3. 適用済みの版を表で管理し、**未適用の版だけを順に当てる**。版に紐づくデータの移し替え（`db/data/`）があれば、その版の構造の後に当てる
4. ② の YAML を upsert する（同じ内容を何度流しても結果が同じになるように書く）
5. 当てた版と件数を出力し、Actions が拾って記録に残す

**DB のロールを分ける**

| ロール | 使うもの | 権限 | 行レベルセキュリティ |
|---|---|---|---|
| 所有者（移行用） | マイグレーションのタスクだけ | 表の作成・変更、ポリシーの定義、② の upsert | **表の所有者は既定で RLS を素通りする**（表の下） |
| アプリ用 | 業務アプリ・ハブサービス（MDM）・ワーカー | 自分のスキーマの読み書き（[インフラ構成](03-infrastructure.md) §4.1 の「他からの扱い」に従う） | かかる。**所有者にしない** |
| 読み取り用 | 分析への抽出・調査 | 読むだけ | かかる |
| ジョブを選ぶ用（案） | 次に動かすジョブを選ぶ処理だけ | ジョブの 2 つの表の、選ぶのに要る列だけ。業務の表は読めない | かかる。ジョブの 2 つの表だけ、全社の行が見えるポリシーを置く（[テナント分離の実装](18-tenant-isolation.md) §5.2） |

- **所有者のロールでは業務の値（④）を読み書きしない。** 業務の値を直すときは、アプリ用のロールで 1 社ずつ流す（案。[テナント分離の実装](18-tenant-isolation.md) §3.4）。② のリファレンス値の upsert だけはこのロールで行う（全テナント共通の値を RLS の対象にするかは [データモデル](04-data.md) の N1・N16 で決める）
- 所有者にも RLS をかけるには `FORCE ROW LEVEL SECURITY` を付ける。素通りするロールの種類と出典は [インフラ構成](03-infrastructure.md) §10 にある

**移行ツールは未決**（N15）。条件は「版の順序と適用履歴を持つ」「SQL をそのまま書ける（RLS のポリシーを書くため）」「当てずに差分を見られる」の 3 つと置いた。[インプリメント設計「設計チーム」](../implementation/13-design-team.md) §6 は、エンティティ定義の YAML から DDL を生成し、次の版のマイグレーションを差分から Actions で作る案を出した。この案を採るなら、条件に「あるべき姿の DDL との差分から次の版を作れる」が加わる。

| 候補 | 合う場合・注意 |
|---|---|
| Alembic | 言語（Q-38）が Python の場合。SQLAlchemy のモデルを入力にするため、差分から作る案では、生成器がモデルを出す場合に限る |
| Flyway など | 言語に依らない場合。差分から版を作れるかは確かめていない |
| Atlas・sqldef | 差分から作る案を採る場合に候補に入る。Atlas は RLS のポリシーを有償版でだけ扱う |

---

## 3. Glue に意味を入れる（③）

Glue Data Catalog に入るものは 2 種類あり、**入れ方が違う。**

| 種類 | 中身 | 入れ方 | 状態 |
|---|---|---|---|
| 技術メタ | 表・列・キー・制約・RLS の設定 | **Glue が Aurora から自動検出する**。こちらから書かない | Aurora PostgreSQL のスキーマ情報の取り込みは**プレビュー**（東京は対象。[データの意味の管理](13-data-meaning.md) §5.1） |
| 業務文脈 | 用語集・フォーム・参照リンク | **Actions `sync-catalog` が GitHub の YAML から書く** | 業務文脈は一般提供で、東京で使える（[データの意味の管理](13-data-meaning.md) §5.1）。試してはいない |

- **Glue は VPC の外の API なので、Actions から OIDC で直接呼べる。** Aurora と違い、VPC の中に処理を置く必要がない
- **自動検出が間に合わないときの代わりは、Glue のクローラ（JDBC 接続で VPC の中の Aurora を読む）だ。** ただし、クローラが作る従来型のテーブルに業務文脈（フォーム・用語集）を付けられなければ代わりにならない（未確認）。一般提供を待つかクローラで始めるかは未決（N19）
- **技術メタを migrations から自前で書く案は採らない。** DB の実体とずれたときに、どちらが正しいか分からなくなるためだ

**順番の問題がある。** `sync-catalog` は `deploy-db` の成功後に動くが、自動検出が新しい表を取り込む前に走ると、フォームを付ける相手の資産がまだない。そこで、**資産が見つからない表は失敗にせず保留にし、次の実行で付ける。** 付け漏れは点検の段（システムテーブルで「フォームの無い表」を抜き出す、[データの意味の管理](13-data-meaning.md) §3）で拾う。

**Glue の既定のカタログはアカウント × リージョンに 1 つ**（[データの意味の管理](13-data-meaning.md) §5.2 による）なので、環境ごとに 3 つできる。原本は GitHub なので 3 つに同じ内容を書けるが、検証・開発のカタログまで要るかは未決（N18）。

---

## 4. 反映の順番と承認

**図 A-14** スキーマ変更を反映する順番

上の帯は左の PR から右の点検へ進み、横の行が担い手である。同じ版を開発・検証・本番の順に当て、DB が成功してからカタログを同期する。下の帯は、表の変え方の 3 回のリリースを示す。

<!-- diagram:a-14 -->

<svg viewBox="0 -28 1084 624" class="fit" data-name="14" role="img" aria-label="スキーマ変更を反映する順番。同じ版を開発、検証、本番の順に当て、DB が成功してからカタログを同期する。人は PR と環境ごとの承認を受け持つ。本番は全テナントに同時に効く。下は表の変え方の 3 回のリリース。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA14" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M158 0 H337 L346 15 L337 30 H158 L167 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M342 0 H521 L530 15 L521 30 H342 L351 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M526 0 H705 L714 15 L705 30 H526 L535 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M710 0 H889 L898 15 L889 30 H710 L719 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M894 0 H1073 L1082 15 L1073 30 H894 L903 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="38" width="1084" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="38" width="150" height="76" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,67.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="114" width="1084" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="114" width="150" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="202" width="1084" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="202" width="150" height="76" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="278" width="1084" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="278" width="150" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="364" width="1084" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M251 107 L251 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 107 L619 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 107 L803 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M332 158 L354 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M516 158 L538 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M700 158 L722 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M435 195 L435 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M435 271 L435 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 195 L619 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 271 L619 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 195 L803 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 271 L803 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M884 314 L906 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M987 285 L987 107" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA14)"/>
  <path d="M246 431 L278 431" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M514 431 L546 431" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <text x="254" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR</text>
  <text x="438" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">開発</text>
  <text x="622" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証</text>
  <text x="806" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">本番</text>
  <text x="990" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">点検</text>
  <text x="31" y="81" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="9" y="154.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="9" y="171.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <g><title>GitHub</title><rect x="118.0" y="134.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,137.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="118.0" y="160.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,163.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="9" y="245" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Aurora</text>
  <g><title>Amazon Aurora</title><rect x="118.0" y="229.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,232.1) scale(0.24688) translate(-0,-0)"><g id="A14i0Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A14i0Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A14i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A14i0Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="9" y="310.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Glue Data</text>
  <text x="9" y="327.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Catalog</text>
  <g><title>AWS Glue</title><rect x="118.0" y="303.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,306.1) scale(0.24688) translate(-0,-0)"><g id="A14i1Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A14i1Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A14i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A14i1AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="170" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="251" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">アーキ担当・</text>
  <text x="251" y="81" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">スチュワード</text>
  <text x="251" y="98" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS で承認</text>
  <rect x="538" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検証の承認者</text>
  <text x="619" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Environments で承認</text>
  <rect x="722" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">本番の承認者</text>
  <text x="803" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">作業の時間帯を決めて承認</text>
  <rect x="906" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">スチュワード</text>
  <text x="987" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">登録漏れを直す</text>
  <rect x="170" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>PostgreSQL</title><rect x="176.0" y="147.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(179.1,150.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="265" y="137" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">validate</text>
  <text x="265" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い捨ての DB に</text>
  <text x="265" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全版を当て直す</text>
  <text x="265" y="188" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">V1〜V8 も見る</text>
  <rect x="354" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="435" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">deploy-db（開発）</text>
  <text x="435" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">main へのマージで自動</text>
  <rect x="538" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">deploy-db（検証）</text>
  <text x="619" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発で成功した版だけ</text>
  <rect x="722" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">deploy-db（本番）</text>
  <text x="803" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">適用前にスナップショット</text>
  <path d="M354.0,216.0 A81.0,7.0 0 0 1 516.0,216.0 V264.0 A81.0,7.0 0 0 1 354.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M354.0,216.0 A81.0,7.0 0 0 0 516.0,216.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="435" y="251" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">開発の DB</text>
  <path d="M538.0,216.0 A81.0,7.0 0 0 1 700.0,216.0 V264.0 A81.0,7.0 0 0 1 538.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M538.0,216.0 A81.0,7.0 0 0 0 700.0,216.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="619" y="251" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検証の DB</text>
  <path d="M722.0,216.0 A81.0,7.0 0 0 1 884.0,216.0 V264.0 A81.0,7.0 0 0 1 722.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><path d="M722.0,216.0 A81.0,7.0 0 0 0 884.0,216.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="803" y="242.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">本番の DB</text>
  <text x="803" y="259.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全テナントに同時に効く</text>
  <rect x="354" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="435" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">sync（開発）</text>
  <rect x="538" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">sync（検証）</text>
  <rect x="722" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">sync（本番）</text>
  <rect x="906" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="301" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">システムテーブル</text>
  <text x="987" y="319" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">で点検</text>
  <text x="987" y="336" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">フォームの無い表を抜く</text>
  <text x="10" y="386" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">表の変え方</text>
  <text x="106" y="386" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 回のリリースで列を消さない。どの環境でも同じ順で当てる</text>
  <rect x="10" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="128" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">1 拡張</text>
  <text x="128" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">列・表を足す。古い列は残す</text>
  <text x="128" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリは新旧の両方に書く</text>
  <rect x="278" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="396" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">2 移行</text>
  <text x="396" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存の行を小分けに埋め戻す</text>
  <text x="396" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む先を新しい列へ切り替える</text>
  <rect x="546" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="664" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">3 縮約</text>
  <text x="664" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">古い列を消す。全アプリが</text>
  <text x="664" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい列だけを使ってから</text>
  <text x="820" y="416" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">本番で「戻す版」は流さない。</text>
  <text x="820" y="432" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">誤りは次の版で直す</text>
  <text x="820" y="454" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RLS のポリシーは表を作る版に書く</text>
  <text x="820" y="476" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 つの版に 1 つの目的</text>
  <text x="10" y="538" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,528.0 A13.0,4.0 0 0 1 76.0,528.0 V540.0 A13.0,4.0 0 0 1 50.0,540.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,528.0 A13.0,4.0 0 0 0 76.0,528.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <rect x="113.92" y="526" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="145.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全テナントに効く所</text>
  <path d="M271.92 534 L305.92 534" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA14)"/>
  <text x="311.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">反映の順</text>
  <path d="M377.92 534 L411.92 534" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA14)"/>
  <text x="417.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">点検の結果を人へ返す</text>
  <text x="1078" y="560" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="569" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="263.56" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="569" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="348" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="569" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="438.44" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="569" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="545.32" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="569" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="654.12" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="569" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="584.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="569" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="584.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="569" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="958.68" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="569" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="1041.56" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-14 -->

| 環境 | いつ動くか | 承認 | Aurora | Glue |
|---|---|---|---|---|
| 開発 | main へのマージで自動 | PR の承認（CODEOWNERS） | 適用 | 同期 |
| 検証 | 開発で成功した後 | GitHub Environments の承認者 | 適用 | 同期 |
| 本番 | 検証で成功した後 | 本番の承認者。作業の時間帯を決める（N17） | **適用前にスナップショットを取り**、適用 | 同期 |

- **環境ごとに IAM ロールを分け、信頼ポリシーで OIDC のトークンの `sub` を絞る。** GitHub のトークンは、Environments を使うジョブでは `sub` が `repo:{組織}/{リポジトリ}:environment:{環境名}` になる（GitHub Docs「OpenID Connect」、2026-12-15 取得）。これで開発のジョブが本番のロールを引き受けられなくなる
- **本番の適用は全テナントに同時に効く。** 1 つの DB を共有するプール方式なので（[インフラ構成](03-infrastructure.md) §7）、テナントごとに順に出すことはできない。一部の会社を専用の DB にする案を採ると、本番の中に DB が 2 つ以上でき、当てる順番が要る（[テナント分離の実装](18-tenant-isolation.md) §6.2）
- **戻すときは前に進めて直す。** 本番で「戻す版」を流さず、誤りは次の版で直す。スナップショットからの復元は最後の手段で、**全テナントが同じ時点に戻る**（[インフラ構成](03-infrastructure.md) §7.1「バックアップ・復元でできないこと」）
- PoC 段階は開発のアカウントだけなので、検証・本番の行は検証段階・本番段階から使う

**表の変え方は「拡張 → 移行 → 縮約」に揃える**（図 A-14 の下段）。列の名前や型を変えるときも 1 回のリリースでは消さず、足す・埋め戻す・消すの 3 回に分ける。業務アプリが新旧どちらの版の DB でも動く時間を作るためだ。
大きな表に索引を足すときはロックを避ける作り方（PostgreSQL の `CREATE INDEX CONCURRENTLY`）を使う。トランザクションの中では使えない理解で（未確認）、版の書き方に影響する。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（インフラ構成から分けた） |
| ドキュメント種別 | 手順の頁（**素案。1 つも動かしていない**） |
| 文書 ID | **AR-16** |
| 元の文書 | **AR-03** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | Aurora と Glue Data Catalog への導入と反映（入れる物・原本・経路・承認の順番） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インフラ構成](03-infrastructure.md)（元の頁） / [テナント分離の実装](18-tenant-isolation.md) / [データモデル](04-data.md) / [データの意味の管理](13-data-meaning.md) / [AI 駆動開発の将来像](06-ai-driven-future.md) / [インプリメント設計「クラウド」](../implementation/04-cloud.md) / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) / [インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) |
