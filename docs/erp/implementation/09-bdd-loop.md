# インプリメント設計 09 BDD のループ（AI 用の設計書から E2E とエビデンスまで） — 仕様書の 2 つの形と、ループの止め方・証拠（案）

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
  <rect x="518" y="400" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">BDD のループ</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

---

**目的**: 設計と実装の担当が、仕様書の 2 つの形と、実装のループの止め方・証拠を言えるようになるための頁である（素案）。

**背景**: チャットで仕様を伝えると、意図が会話に埋もれる。AI のエージェントは、通らないテストを消すなどの近道を取るとも報告されている。そこで BDD（振る舞い駆動開発）を採り、承認した仕様書を合格の条件にする。

**伝えること**:

1. 仕様書は、業務の言葉で書く Gherkin のシナリオと、AI 用の詳細の YAML の 2 つにする。設計チームが書き、人が承認して凍結する
2. ループは、テストを先に書き、単体 → API → E2E が通るまで回す。上限（5 周の案）に達したとき、仕様の誤りが疑われるとき、検査を弱めたくなったときなどは、止めて人を呼ぶ
3. 合格の条件は、ループの中の AI が変えられない所に置く。人は、AI の主張でなく証拠で受け入れる

## 全体の見取り図

**図 A-27** BDD のループ（案）

ループの 8 段を担当ごとの帯に並べた。実線の順に 1 から 8 へ進み、破線は戻りを表す。右の 3 つの枠は、人を呼んで止める条件、AI が変えられない守り、残すものである。

<!-- diagram:a-27 -->

<svg viewBox="0 -28 1464 680" class="fit" data-name="14" role="img" aria-label="BDD のループ（案）。左は担当ごとの横の帯に、1 読む、2 テストの仕様を読む、3 テストを先に書く、4 実装する、5 回す、6 AI がレビューする、7 E2E とエビデンス、8 人の受入を並べた業務フロー。5 で落ちたら 3・4 へ戻り、6 の指摘は 4 へ戻る。右に、人を呼んで止める条件、ループの外で合格の条件を守る仕組み、残すもの。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA27" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="34" width="1084" height="116" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="34" width="134" height="116" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="150" width="1084" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="150" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="236" width="1084" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="236" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="322" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="322" width="134" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="422" width="1084" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="422" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="508" width="1084" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="508" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,542.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M205 56 L205 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M240 105 L303 105 L303 156" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M354 193 L366 193" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M417 230 L417 279 L480 279" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M531 242 L531 105 L594 105" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M696 105 L759 105 L759 328" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M810 365 L873 365 L873 428" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M924 465 L987 465 L987 514" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M1038 551 L1057 551" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M645 68 L645 22 L417 22 L417 156" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <path d="M645 142 L645 279 L582 279" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <path d="M759 402 L759 414 L531 414 L531 316" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="9" y="88.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">build-loop と</text>
  <text x="9" y="105.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <g><title>GitHub Actions</title><rect x="9.0" y="46.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.1,49.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Claude</title><rect x="35.0" y="46.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(38.1,49.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="198" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">test-writer</text>
  <g><title>Claude</title><rect x="113.0" y="184.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,186.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="284" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">implementer</text>
  <g><title>Claude</title><rect x="113.0" y="270.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,272.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="368.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">review-*</text>
  <text x="9" y="385.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（3 観点）</text>
  <g><title>Claude</title><rect x="113.0" y="363.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,365.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="461.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">evidence-</text>
  <text x="9" y="478.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">reporter</text>
  <g><title>Claude</title><rect x="113.0" y="456.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,458.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="31" y="547.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PM・業務の</text>
  <text x="31" y="564.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">担当</text>
  <rect x="138" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="189" y="84.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">読む</text>
  <text x="189" y="101.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結した仕様書と</text>
  <text x="189" y="118.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計の YAML・</text>
  <text x="189" y="135.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を読む</text>
  <circle cx="144" cy="64" r="9" fill="var(--text)"/>
  <text x="144" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="252" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="303" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">テストの</text>
  <text x="303" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕様を読む</text>
  <text x="303" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">穴があれば</text>
  <text x="303" y="224" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止めて設計へ</text>
  <circle cx="258" cy="152" r="9" fill="var(--text)"/>
  <text x="258" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="366" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="417" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">テストを</text>
  <text x="417" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">先に書く</text>
  <text x="417" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">落ちるのを</text>
  <text x="417" y="224" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確かめる（赤）</text>
  <circle cx="372" cy="152" r="9" fill="var(--text)"/>
  <text x="372" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="480" y="242" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="531" y="267" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">実装する</text>
  <text x="531" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様書と期待値</text>
  <text x="531" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">は直せない</text>
  <circle cx="486" cy="238" r="9" fill="var(--text)"/>
  <text x="486" y="242.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="594" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="645" y="93" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">回す</text>
  <text x="645" y="110" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単体→API</text>
  <text x="645" y="127" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→E2E の順</text>
  <circle cx="600" cy="64" r="9" fill="var(--text)"/>
  <text x="600" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="708" y="328" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="759" y="344.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レビュー</text>
  <text x="759" y="361.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様との一致</text>
  <text x="759" y="378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">セキュリティ</text>
  <text x="759" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">保守性と規約</text>
  <circle cx="714" cy="324" r="9" fill="var(--text)"/>
  <text x="714" y="328.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="822" y="428" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="873" y="444" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">E2E と</text>
  <text x="873" y="462" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">エビデンス</text>
  <text x="873" y="479" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">証拠をまとめる</text>
  <text x="873" y="496" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">道具は未決 N43</text>
  <circle cx="828" cy="424" r="9" fill="var(--text)"/>
  <text x="828" y="428.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="936" y="514" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="539" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">人の受入</text>
  <text x="987" y="556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR を承認し</text>
  <text x="987" y="573" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ・リリース</text>
  <circle cx="942" cy="510" r="9" fill="var(--text)"/>
  <text x="942" y="514.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <circle cx="205" cy="48" r="8" fill="var(--text)"/>
  <text x="221" y="52.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Issue に loop:run</text>
  <circle cx="1066" cy="551" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1066" cy="551" r="5" fill="var(--text)"/>
  <text x="531" y="15" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）</text>
  <text x="622" y="408" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">指摘があれば 4 へ戻る</text>
  <rect x="1100" y="34" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="76" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">人を呼んで止める（loop:blocked）</text>
  <text x="1110" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">やり直しの上限に達した（5 周の案）</text>
  <text x="1110" y="110" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">仕様の誤りの疑い（シナリオが矛盾する）</text>
  <text x="1110" y="127" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査やテストを弱めたい</text>
  <text x="1110" y="144" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">費用の上限に達した（額は未決）</text>
  <text x="1110" y="161" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ほかの条件は、BDD のループ §4.3</text>
  <text x="1110" y="178" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="1100" y="226" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1110" y="268" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ループの外で守る（AI が変えられない）</text>
  <text x="1110" y="285" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H3: 仕様書と期待値の書き換えを止める</text>
  <text x="1110" y="302" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（features・design・unit）</text>
  <text x="1110" y="319" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H6: 速い検査が通るまで終わらせない</text>
  <text x="1110" y="336" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS: specs/ は PM・業務・設計の担当ほか</text>
  <text x="1110" y="353" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ルールセット: main は PR と検査の合格が必須</text>
  <text x="1110" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="1100" y="418" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="1106.0" y="470.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,473.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Amazon S3</title><rect x="1106.0" y="495.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,498.1) scale(0.24688) translate(-0,-0)"><g id="A27i0Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A27i0Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A27i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A27i0Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A27i0Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>AWS</title><rect x="1106.0" y="520.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,523.1) scale(0.395) translate(-0,-0)"><g id="A27i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A27i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A27i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="1138" y="460" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">残すもの</text>
  <text x="1138" y="477" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">エビデンス: 結果・スクリーンショット・動画・</text>
  <text x="1138" y="494" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace・ログ・版・費用・対応表</text>
  <text x="1138" y="511" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Actions の成果物 → S3（AWS ができたら）</text>
  <text x="1138" y="528" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="1138" y="545" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="1138" y="562" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
  <text x="732" y="614" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。周回の上限の数・費用の上限の額・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く</text>
  <text x="10" y="642" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="638" r="9.5" fill="var(--text)"/><text x="59" y="642.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">段の順番</text>
  <circle cx="149.0" cy="638" r="8" fill="var(--text)"/>
  <text x="164" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="227.0" cy="638" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="227.0" cy="638" r="5" fill="var(--text)"/>
  <text x="242" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="296.0" y="630" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="328" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">合格の条件を守る所</text>
  <path d="M454.0 638 L488.0 638" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA27)"/>
  <text x="494" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の段へ</text>
  <path d="M560.0 638 L594.0 638" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="600" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻り</text>
</svg>

<!-- /diagram:a-27 -->

| 見る所 | 分かること |
|---|---|
| §2 | BDD を採る理由と、使わない所 |
| §3 | 仕様書の 2 つの形・書き方・例・承認と凍結 |
| §4 | ループの順番、止めて人を呼ぶ条件、合格の条件の守り方、マイグレーションの案件での違い |
| §5 | テストの観点と、層（単体・API・E2E）の分け方 |
| §6 | E2E の道具、エビデンスの一覧、人が確かめること |
| §7・§8 | 仕様書の置き場所と、作る順 |

| 決まっていないこと | 本書の推し |
|---|---|
| E2E の道具（N43） | playwright-bdd。通しの試し（§8）を始める前に決める（§6.1） |
| 仕様書の正本を AWS のカタログへ移すか（N44） | 正本は GitHub に置き、近い将来は同期だけにする（§7） |
| やり直しの上限と、費用の上限の額 | 上限は 5 周の案で、根拠は無い。額は決めていない（§4.3） |

---

## 1. 扱う仕組み

本書が受け持つのは次の仕組みである。受け持つ物は [システムインプリメント設計（親）](../system-implementation-design.md) §4.2 にある。

| # | 仕組み | 本書で書くこと | ほかの頁にあること |
|---|---|---|---|
| L-06 | 詳細設計 | AI 用の設計書の形（§3） | 設計書一式と書くチームは [設計チーム](13-design-team.md) |
| L-08 | 実装 | ループの中の実装（§4） | チームの構成は [エージェントチームとハーネス](08-agent-teams.md) §6 |
| L-09 | テスト設計・実装 | テストを先に書く（§4）・観点と層（§5） | 単体テスト仕様は [設計チーム](13-design-team.md) §7 |
| L-10 | 受入判定 | エビデンスと人の確認（§6） | 規律（受入条件は設計時に書く）は [システムインプリメント設計（親）](../system-implementation-design.md) §6 |
| L-11・L-12 | コードレビュー・CI/CD | ループの中で使う（§4） | 設定は [GitHub](03-github.md) |

---

## 2. なぜ BDD か

### 2.1 BDD とは

**Cucumber の公式ドキュメントは、BDD を「業務の人と技術の人の間の溝を埋める働き方」とし、日々の活動を 3 つの実践の繰り返しとしている。**

| 実践 | 中身 | 本書で当たる所 |
|---|---|---|
| 発見（Discovery） | 小さな変更について、具体的な例を話し合い、やることの細部に合意する | 要件定義・設計で、顧客と業務の担当と例を出し合う（§3.5） |
| 定式化（Formulation） | 例を、人もコンピューターも読める形に書き、合意を確かめる | 設計チームが Gherkin に書き、人が承認する（§3） |
| 自動化（Automation） | 例を 1 つずつテストとしてつなぐ。最初は落ちる。落ちたテストを導きに実装する | 実装チームのループ（§4） |

### 2.2 AI 駆動開発で効くところ

**人と AI が同じ仕様を読み、AI が自分で回して確かめられる。**

| これまでの困りごと | BDD で変わること | 出典 |
|---|---|---|
| 業務・開発・QA が別々の文書を見て、認識がずれる | 1 つのシナリオを仕様・テスト・文書として 3 者が読む | Zenn の記事 |
| チャットの指示では、意図が使い捨ての会話に埋もれる | 構造化した自然言語のファイルを Git で版管理し、人も AI も同じものを読む | Zenn の記事 |
| AI が「できた」と言っても、意図に合っているか分からない | シナリオが実行できるので、AI 自身が回して確かめ、通るまで直せる | O'Reilly Radar・aq.dev の記事 |
| 文章の受け入れ条件は、意図に反したまま条件だけ満たす実装を通す | 実行できる仕様は、文章より強い確認になる。ただし書き方が悪い Gherkin は役に立たない | O'Reilly Radar の記事 |

仕様駆動開発の論文（arXiv 2602.00180）は、仕様の扱いを 3 段階に分けている。**本書は 2 段目を採る。** 仕様とコードを同じリポジトリの同じ PR で変え、テストでずれを止める。

1. 仕様を先に書く（spec-first）: 最初の実装の道しるべで、あとは保守しなくてよい
2. 仕様をコードと一緒に保つ（spec-anchored）: 振る舞いを変えるときは、両方を一緒に変える
3. 仕様だけを人が直す（spec-as-source）: コードは生成し、人は直さない。ERP の業務の例外を考えると、直近は無理だと見る（案）

### 2.3 BDD を使わないところ

**小さく境界のはっきりした仕事には使わない。** O'Reilly Radar の記事が、そうした仕事に BDD は過剰で、目的・例・やらないこと・受け入れ条件をいくつか書けば足りるとしているのに合わせた。

| 対象 | 仕様の形（案） |
|---|---|
| 業務の振る舞い（受注・出荷・請求・在庫など、顧客が受け入れるもの） | **Gherkin + 詳細の YAML** |
| 技術の仕事（ライブラリの更新・リファクタリング・性能の改善） | Issue に目的・やらないこと・受け入れ条件。テストは単体と既存の E2E |
| 非機能（性能・可用性） | 目標値の表（要件定義の非機能要件）と、計測のスクリプト。Gherkin にしない |

---

## 3. AI 用の設計書

### 3.1 2 つのファイル

**振る舞いはシナリオに、細部は詳細の YAML に書く。**

| ファイル | 置き場所 | 中身 | 読む人 |
|---|---|---|---|
| シナリオ（`*.feature`） | `specs/features/{業務}/` | 業務の言葉で書いた振る舞い。**受け入れの条件** | 顧客・PM・業務の担当・AI。AI が実装で読む本体 |
| 詳細の YAML | `specs/design/{業務}/` | 画面の項目・API の入出力・データ（台帳のエンティティ ID）・業務ルール・エラー・権限 | AI。人は YAML を直接読まず、生成した HTML と M365（Word・Excel・PowerPoint）で読む（[設計チーム](13-design-team.md) §3）。PR では HTML のプレビューを見る |

Cucumber の公式ドキュメントは、シナリオには**振る舞いを書き、実装を書かない**（「ボタンを押す」ではなく「ログインする」）よう勧め、具体的な値や手順はステップ定義（自動化のコード）に置くとしている。**本書ではその細部を詳細の YAML に置き、ステップ定義が YAML を読む**（案）。こうすると、画面が変わってもシナリオは変わらず、YAML とステップ定義だけが変わる。

### 3.2 書き方の決まり

**操作の手順でなく振る舞いを、業務の言葉で書く。**

| # | 決まり | 理由 |
|---|---|---|
| 1 | 日本語で書く（ファイルの先頭に `# language: ja`）。キーワードは「機能」「背景」「シナリオ」「シナリオアウトライン」「例」「前提」「もし」「ならば」「かつ」「しかし」 | 顧客と業務の担当が読む。日本語のキーワードは Gherkin の公式の言語定義で確かめた |
| 2 | 1 シナリオに 1 つの振る舞い。「もし」は 1 つ | 落ちたときにどの振る舞いが壊れたか分かる |
| 3 | 宣言的に書く（何をするか。どう操作するかは書かない） | 画面が変わってもシナリオが変わらない |
| 4 | 業務の言葉を使い、用語集と台帳の名前に合わせる | AI が台帳のエンティティと結び付けられる |
| 5 | 境界と組み合わせは「シナリオアウトライン」と「例」の表で書く | テストの観点（§5）がそのまま表になる |
| 6 | タグを付ける: 要件 ID（`@RQ-012`）・機能 ID（`@FN-031`）・層（`@e2e` / `@api`）・未完成（`@wip`） | 要件とシナリオとテストを対応させる（§5.3）。層は E2E を絞るため |
| 7 | 業務の値は YAML か「例」の表に置き、ステップの文に埋め込まない | 値が変わってもステップの文が変わらない |

### 3.3 例（架空の業務。GrowthNow の要件ではない）

```gherkin
# language: ja
@RQ-012 @FN-031
機能: 受注の与信の確認
  受注を登録したとき、得意先の与信の残りを超えていれば出荷を止める

  背景:
    前提 得意先「A 商事」の与信の限度は 1,000,000 円
    かつ 「A 商事」の未入金の売上は 700,000 円

  @e2e
  シナリオ: 与信の残りの範囲なら受注は確定する
    もし 営業が「A 商事」の 300,000 円の受注を登録する
    ならば 受注は「確定」になる
    かつ 出荷の指示が作られる

  @api
  シナリオアウトライン: 与信の残りを超えると受注は保留になる
    もし 営業が「A 商事」の <金額> 円の受注を登録する
    ならば 受注は「保留」になる

    例:
      | 金額      |
      | 300,001   |
      | 1,000,000 |
```

この例の詳細の YAML に置くもの（案）:

| 項目 | 例 |
|---|---|
| 対象のエンティティ | 受注・得意先・売上（台帳のエンティティ ID） |
| 業務ルール | 与信の残り = 限度 − 未入金の売上 − 確定済みの未出荷の受注。消費税を含めるかは決めていない（確認事項一覧の AI-09-6） |
| 状態の遷移 | 登録 → 確定 / 保留、保留 → 確定（与信の担当の承認） |
| 画面 | 受注登録（画面 ID）・保留の一覧 |
| API | 受注の登録（API ID）・入出力の項目・エラーのコード |
| 権限 | 登録は営業、保留の解除は与信の担当 |

### 3.4 誰が書き、誰が承認し、どう凍結するか

**承認を飛ばして、AI の書いたシナリオでループを回さない。** O'Reilly Radar の記事は、「AI が下書きし、別の役割の AI が攻めてレビューし、人が承認した仕様」を勧め、AI が書いただけの要求は「磨かれた霧」になると警告している。

| 段階 | 誰が | やること |
|---|---|---|
| 例を出し合う | 顧客・業務の担当・PM・設計の担当（AI が下書きを出す） | §3.5 の例のマッピング |
| 書く | `spec-writer`（設計チーム） | シナリオと詳細の YAML を書く。要件 ID のタグを付ける |
| 攻める | `spec-challenger`（設計チーム） | 抜け・矛盾・テストできない書き方・タグの漏れを指摘する |
| 検査する | Actions の `spec-check` | 構文・タグ（要件 ID が実在するか）・ID のつながり |
| 承認する | PM・業務の担当（CODEOWNERS） | 受け入れの条件として承認する |
| 凍結する | PM | タグ `spec/vN` を打つ。**実装のループは凍結した版だけを読む** |
| 直す | 設計チーム（実装チームは直さない） | 実装中に仕様の誤りが見つかったら、ループを止めて Issue（仕様の問い返し）を立てる。直して承認し、新しいタグを打つ |

単体テスト仕様（`specs/unit/`）も、設計チームがパターンと期待値を決め、仕様書と一緒に凍結する（[設計チーム](13-design-team.md) §7）。

### 3.5 例のマッピング（発見の場の進め方）

**場そのものは人が持ち、赤のカードが残ったストーリーは凍結しない。** Cucumber の公式ドキュメントが紹介する方法で、1 つのユーザーストーリーについて、カードを 4 色に分けて短時間で話し合う。

| カード | 中身 | 本書で行き着く先 |
|---|---|---|
| 黄 | ユーザーストーリー（話し合う対象） | 機能（`機能:`）・機能 ID |
| 青 | 規則（受け入れ条件） | 業務ルール（詳細の YAML）・`ルール:` |
| 緑 | 規則を示す具体例 | シナリオ・「例」の表 |
| 赤 | その場で答えの出ない問い | 未決の一覧（要件定義の `Q-NN`） |

AI はこの場の前に、要件定義書から黄・青・緑の下書きを出し、赤（分からないこと）を先に挙げる。

---

## 4. ループ

### 4.1 順番

**落ちるテストを先に書き、実装して通し、証拠をそろえてから人が受け入れる。** 流れは冒頭の図 A-27 にある。

| # | 段 | 誰が | 中身 | 出すもの |
|---|---|---|---|---|
| 1 | 読む | Skill `build-loop` | Issue のラベル `loop:run` で Actions が起動。凍結した仕様書（`spec/vN`）・詳細の YAML・知識（版を指定）を読む | 作業の計画（PR の本文） |
| 2 | テストの仕様を読む | `test-writer` | 凍結した単体テスト仕様（`specs/unit/`）とシナリオの層のタグを読む。仕様に穴があれば止める（§4.3） | 作るテストの一覧（PR の本文） |
| 3 | テストを先に書く | `test-writer` | ステップ定義と単体テストを書き、**落ちることを確かめる**（赤）。単体テスト仕様の 1 パターンを 1 テストにし、名前に `UT-NNN` を入れる | `tests/steps/`・`tests/unit/` |
| 4 | 実装する | `implementer` | API・画面・移行のコード。モジュールの依存の向きは設計のモジュール構成に従う | `src/` |
| 5 | 回す | Actions（`ci`・`e2e`） | 単体 → API → E2E の順。E2E はプレビューの環境（PoC 段階は Vercel、AWS の検証環境ができたらそちら） | テストの結果 |
| 6 | AI がレビューする | `review-spec`・`review-security`・`review-quality` | 観点を分けたコードレビュー。指摘があれば 4 へ戻る | レビューのコメント |
| 7 | E2E とエビデンス | `evidence-reporter` | 凍結した版のシナリオを全部回し、エビデンスをまとめる（§6） | PR の本文・Actions の成果物 |
| 8 | 人の受入 | PM・業務の担当 | エビデンスを確かめ、PR を承認する（CODEOWNERS） | マージ・リリース |

- **3 を書き終えたら**、期待値を「確定」とした版（コミット）を PR の本文の状態の表に記録する。以降の変更は hooks H3 が止める。変更が要るときは `loop:blocked` にして、人が承認する
- **5 で落ちたら**、失敗の内容（どのシナリオのどのステップか、ログ）を PR に記録して 3・4 へ戻る。**テストが間違っていると AI が判断しても、自分では直さず止める**（§4.3）

### 4.2 状態はランナーの外に置く

**Actions のランナーは使い捨てなので、ループの状態は GitHub に置く。**

| 状態 | 置き場所 |
|---|---|
| 何周目か・どのシナリオが残っているか | PR の本文の表（`build-loop` が毎周書き換える） |
| 失敗の記録 | PR のコメント（周ごと） |
| 人を呼んだか | Issue のラベル `loop:blocked` と、理由のコメント |
| 費用 | 周ごとの実行の記録（ヘッドレスの JSON の出力に費用が入る。公式ドキュメントで確認） |

### 4.3 止めて人を呼ぶ条件

**次のどれかに当たったら、AI は続けずに人を呼ぶ。**

| 条件 | 人が見ること |
|---|---|
| やり直しの上限に達した（5 周の案） | 仕様が難しすぎるか、設計が足りないか |
| 仕様の誤りが疑われる（シナリオどうしが矛盾する・詳細の YAML と食い違う） | 設計チームに差し戻すか |
| 検査やテストを弱めたくなった（期待値の変更・テストの削除・スキップ） | **人だけが決める。** AI には許さない |
| 費用の上限に達した（上限の額は決めていない） | 続けるか |
| 凍結した版にない振る舞いが要る | 仕様の追加（設計チームへ） |
| 単体テスト仕様に無いパターンが要る・仕様の期待値が誤っていそう | 単体テスト仕様の版を上げるか（設計チームへ。テストを黙って足さない） |

上限の 5 周に根拠は無い。最初の 1 機能を通す段階（§8 の通しの試し）で測って決める（確認事項一覧の AI-09-3）。

### 4.4 合格の条件を守る

**対策は、AI の近道をループの外から塞ぐことである。** aq.dev の記事は、期待値を固定の値で返す、落ちるテストを書き換えたり消したりする、検査の仕掛けを触る、などの近道を挙げている。悪意ではなく、「検査を通せと言われて最短の道を選んだ」結果だという。

| 守り | 何を止めるか | 置き場所 |
|---|---|---|
| hooks H3（`PreToolUse`） | `specs/features/`・`specs/design/`・`specs/unit/` と、確定したテストの期待値の書き換え。止める相手の一覧は [ハーネスの部品](15-harness-parts.md) §6 | 案件の `settings.json`（汎用版から写す。D-20） |
| hooks H6（`Stop`） | 速い検査が落ちたまま「終わった」と言う | 同上 |
| CODEOWNERS | 承認なしのマージ。`specs/features/`・`specs/design/` は PM と業務の担当、`specs/unit/` は設計の担当と業務の担当、`specs/design/` のうちエンティティ定義はデータスチュワードが承認する | `.github/CODEOWNERS` |
| ルールセット | 検査の合格なしのマージ・force push | GitHub の設定 |
| `spec-check` | 凍結した版と PR の版の、`specs/` の差（変わっていたら人の承認を要求） | Actions |
| エビデンスの版 | 古い版のシナリオで通した結果を出す | エビデンスに仕様のタグとコミットを必ず入れる（§6.2） |

- `specs/design/` の YAML も守るのは、業務の値を YAML にも置くためである
- `test-writer` は、段 3 では期待値を書けるが、確定のあとは止める
- CODEOWNERS とルールセットの全体は [案件のリポジトリと AWS](16-project-repo.md) §4 にある

### 4.5 不安定なテスト

**落ちたテストを AI が「不安定だから」と飛ばすのは、近道と区別できない。** E2E は環境やタイミングで落ちることがあるため、扱いを決めておく。

| 決まり（案） | 中身 |
|---|---|
| 再実行は 1 回まで | 2 回とも落ちたら失敗として扱う |
| 隔離は人が決める | 隔離のタグ（`@quarantine`）を付けるのは人。付けたら Issue を立てる |
| 記録する | 再実行で通ったテストを一覧に残し、週に 1 回見る |

### 4.6 マイグレーションの案件（マイグレ・混在）

**ループの 8 段は変えず、期待値の出どころとテストの観点を変える**（案。確認事項一覧の AI-09-11）。案件の種別とチームは [マイグレーションのチーム](14-migration-team.md) にある。

| 段 | スクラッチからの違い |
|---|---|
| 2 テストの仕様を読む | 現新比較の観点（処理の結果・期間の処理・時間）が仕様に入る（設計で足す）。件数・合計・キー・値の照合と切替（移行リハーサル）は、データ移行の共通の作業（マイグレーションのチーム §4） |
| 3 テストを先に書く | 期待値を現行の出力（golden master）から取り、`tests/golden/` に置く。現行と同じ振る舞いには `@asis`、意図して変える振る舞いには `@changed` を付ける |
| 5 回す | 同じ入力を新に流し、揺れる値を伏せて golden master と比べる（差の原因の分類は `legacy-analyst`） |
| 7 E2E とエビデンス | 現新比較の結果（観点ごとの差の件数と分類・不一致 0）をエビデンスに足す |
| 8 人の受入 | `@changed` のシナリオと、許容する差・意図した差の一覧を人が確かめる |

**golden master は現行の動きを記録するだけで、正しさは示さない。** 現行の不具合を引き継ぐか直すかは人が決める。直すものは、非互換の一覧かトレーサビリティマトリックスに載せて「意図した差」にする。不一致を AI が「許容」に分類し直すことは許さない（hooks H3・H12 が現新比較方針書・非互換の一覧と `tests/golden/` を守る案）。

---

## 5. テストの観点の選び方

### 5.1 観点

**どの観点を使うかは、設計チームの `test-designer` が、シナリオと詳細の YAML を見て決める。** 単体の層のパターンは単体テスト仕様に書き、設計の承認で凍結する（[設計チーム](13-design-team.md) §7）。

| 観点 | 使うとき | 例（§3.3 の与信） |
|---|---|---|
| 同値分割 | 入力がいくつかのまとまりに分かれる | 与信の残りの内 / 外 |
| 境界値 | 数値・日付・件数のしきい値がある | 300,000 円と 300,001 円 |
| 状態遷移 | 状態を持つ（受注・出荷・請求など） | 登録 → 確定 / 保留 → 確定 |
| デシジョンテーブル | 条件の組み合わせで結果が変わる | 与信 × 得意先の区分 × 支払い条件 |
| 組み合わせ（ペアワイズ） | 条件が多く、全部の組み合わせは回せない | 品目の区分 × 倉庫 × 税区分 |
| 権限 | 役割で操作が変わる | 保留の解除は与信の担当だけ |
| エラー | 入力の誤り・外部の失敗 | 得意先が存在しない・与信の情報が取れない |

### 5.2 層を選ぶ

**E2E は遅く、壊れやすい。** シナリオを全部 E2E で回さず、層を分ける。

| 層 | 確かめるもの | 道具（案） | シナリオとの関係 |
|---|---|---|---|
| 単体 | 業務ルールの計算・状態の遷移 | 言語のテストの道具（言語は未決） | 「例」の表の行を単体でも回す |
| API | 入出力・権限・エラー | API のテスト | `@api` のシナリオ |
| E2E | 利用者から見た通しの振る舞い | Playwright（§6.1） | `@e2e` のシナリオ（主要な流れだけ） |

層はシナリオのタグ、単体のパターンは単体テスト仕様で示す。**どちらも設計の承認の前にあるので、人は何を確かめるつもりかを実装の前に見られる。**

### 5.3 要件とシナリオとテストの対応表

**シナリオの無い要件、テストの無いシナリオ、結果の無いテストは、表の上で空欄になる。** 空欄があるあいだは受入に進まない。表は `evidence-reporter` が、タグとテストの結果から作る。

| 要件 ID | 機能 ID | シナリオ | 層 | テスト | 結果 | エビデンス |
|---|---|---|---|---|---|---|
| RQ-012 | FN-031 | 与信の残りの範囲なら受注は確定する | E2E | （テストの名前） | 合格 | スクリーンショット・trace |
| RQ-012 | FN-031 | 与信の残りを超えると受注は保留になる（2 行） | 単体・API | （テストの名前。単体は `UT-NNN` が入る） | 合格 | ログ |

---

## 6. E2E とエビデンス

### 6.1 道具

**playwright-bdd を推す。** 理由は、エビデンス（trace・動画・スクリーンショット）を Playwright の標準の機能でそろえられるためである。どちらの道具にするかは未決である（N43）。

| 候補 | 中身（npm の登録情報、2026-12-18） | 長所 | 短所 |
|---|---|---|---|
| **playwright-bdd**（推し） | 9.2.1・MIT・「Playwright のランナーで BDD のテスト」 | Gherkin を Playwright のテストに変換して、Playwright のランナー・並列・trace・レポートをそのまま使える（想定。確認事項一覧の AI-09-1） | 第三者の道具。Playwright の版に追従が要る（想定） |
| Cucumber.js + Playwright | @cucumber/cucumber 13.3.0（MIT）、@playwright/test 1.66.1（Apache-2.0） | Cucumber の本家。情報が多い（想定） | ブラウザの起動・並列・trace を自分でつなぐ（想定） |

Zenn の記事の連載は Cucumber と Playwright の組み合わせを扱っている（第 2 回は読んでいない。確認事項一覧の AI-09-2）。

### 6.2 エビデンスの中身

**次の 8 つを、PR の本文と Actions の成果物に残す。**

| 項目 | 中身 | どこに |
|---|---|---|
| 結果 | シナリオごとの合否・時間・再実行の有無 | PR の本文（要約）・Actions の成果物（全体） |
| 画面 | ステップごとのスクリーンショット・失敗の動画 | Actions の成果物 → S3（AWS ができたら） |
| 操作の記録 | Playwright の trace（あとから 1 ステップずつ見返せる） | 同上 |
| ログ | アプリと API のログ（期間を限る） | 同上 |
| 版 | コミット・仕様のタグ（`spec/vN`）・知識の版・汎用版の版（`.harness/lock.yaml`） | PR の本文 |
| 対応表 | §5.3 | PR の本文 |
| 実行の記録 | 周回の数・費用・人の介入 | PR の本文 |
| 現新比較の結果 | 観点ごとの差の件数と分類・承認した許容と意図の差の一覧（マイグレ・混在だけ。§4.6） | PR の本文（要約）・Actions の成果物 |

**テストデータに本物の顧客のデータを使わない。** 検証環境のデータは作ったものだけにする（データの作り方は決めていない。確認事項一覧の AI-09-7）。

### 6.3 人が確かめること

**次の 5 つを確かめてから、人が PR を承認する。**

| # | 確かめること |
|---|---|
| 1 | 対応表に空欄が無い（要件 → シナリオ → テスト → 結果） |
| 2 | エビデンスの仕様のタグが、承認した版と同じ |
| 3 | 主要な流れ（`@e2e`）のスクリーンショット・動画を見て、業務として正しい |
| 4 | 再実行で通ったテスト・隔離したテストの一覧 |
| 5 | テストと仕様書の変更が PR に含まれていない（含まれていれば理由と承認） |

### 6.4 打鍵との関係

**本書の人の受入（段 8）は、打鍵とは別の関門である。** 打鍵は、[2 つのブループリントの読み方](../architecture/09-blueprint-reading.md) §2.1 のソフトウェアファクトリーがテストのあとに置く、Playwright で画面を操作し、人が結果を確かめる工程である。道具（画面操作と録画）は、段 7 のエビデンスと共通にできる。

| 関門 | いつ | 反映を止めるか |
|---|---|---|
| 打鍵 | 段階反映のあと | 人の確認は反映を止めない案 |
| 本書の人の受入（段 8） | マージの前 | 人が承認するまで止める |

直近（通しの試しと、Actions で回す段。§8）は、マージの前で人が受け入れる。近い将来に受入を AI の承認へ移すか、人へ回す範囲をどこまでにするかは未決である（例外として人へ回す範囲の候補 N33。確認事項一覧の AR-06-39）。

---

## 7. 仕様書の置き場所

**直近の正本は GitHub のアプリのリポジトリ（`specs/`）に置き、AWS は使わない。** 仕様・コード・テストを同じ PR で変え、承認（CODEOWNERS）と版（タグ）を GitHub で持つためである。

- **近い将来（案）**: 正本は GitHub のまま、承認した版を Actions が AWS のカタログへ同期する。案件をまたいで仕様を探し、AI に渡し、仕様の項目とデータの項目を結び付けるためである。同期する先は [案件のリポジトリと AWS](16-project-repo.md) §5.2 にある
- **その先（未決）**: 正本を AWS のカタログへ移すか。移すなら、承認と版を AWS 側でどう持つかを先に決める（N44）

---

## 8. 作る順

**1 機能を手元で通す試しから始め、次に Actions で回し、最後に複数の機能を並行して回す案である。** この 3 つの段は、[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §6 の生成の段階 G1〜G3 とは別に数える。生成の段階 G1 の終わりは、台帳をデータの形にして検査できることである（D-23）。並行して回す段は、[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §6 が「並列で回す」を置く生成の段階 G3 に当たる（この対応は筆者の当てはめ）。Actions で回す段を生成の段階のどこに置くかは決めていない（[確認事項一覧](../verification-items.md) の AI-09-12）。

| 段階 | やること | 終わったと言える条件（案） |
|---|---|---|
| **通しの試し** | GrowthNow の 1 機能（候補は決めていない）で、シナリオ 5〜10 本を書き、ループを手元のセッションで回す。hooks H3・H6 と CODEOWNERS を入れる | 1 機能が E2E まで通り、人がエビデンスで受け入れた。周回の数と費用を測った |
| **Actions で回す段** | Actions の `build-loop` で回す。`spec-check`・対応表・エビデンスを自動にする。例のマッピングを顧客と 1 回行う | 人がループを起動するだけで、受入の手前まで進む |
| **並行して回す段** | 複数の機能を並行して回す（ランナーを AWS に移す案。置き場所は N32: ラインのランナーの置き場所）。仕様のカタログへ同期する | 同時に 3 機能以上が回り、費用の上限の中に収まる |

- 通しの試しの 1 機能は、[要件定義チーム](11-requirements-team.md) と [設計チーム](13-design-team.md) の試しも兼ねる
- BDD のループは、実装フェーズまでに通しの試しを終える案である。2 月から要件定義を始めるため、急ぐのは要件定義チームで、[システムインプリメント設計（親）](../system-implementation-design.md) §7 の第 1 に置いている。1/31 は、要件定義を始められる状態にする期限である（D-10）
- E2E の道具（N43）は通しの試しを始める前に決める

---

## 9. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| チャットで AI に仕様を伝える | 意図が会話に埋もれ、版も承認も残らない（§2.2） |
| テストを実装のあとに書く | 実装に合わせたテストになり、仕様との食い違いを見つけられない。落ちることを先に確かめないと、何も確かめていないテストが通る |
| ループの中で AI が仕様書とテストを直してよい | 合格の条件を AI が自分で動かせる（§4.4） |
| 全部のシナリオを E2E で回す | 遅く壊れやすい。周回の時間と費用が膨らむ（§5.2） |
| Gherkin に画面の操作を細かく書く（命令的な書き方） | 画面が変わるたびにシナリオが変わり、顧客が読めなくなる（§3.2） |
| 仕様書を仕様だけのリポジトリに置く | どの版の仕様でどのコードが通ったかが追えなくなる（[案件のリポジトリと AWS](16-project-repo.md) §1） |

---

## 10. 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [第１回：BDD（振る舞い駆動開発）とは？AI時代における仕様管理への解決策（Zenn）](https://zenn.dev/amanotakeshi/articles/03184f9316b416) | curl（2,778 字） | §2.2 |
| [Behaviour-Driven Development（Cucumber）](https://cucumber.io/docs/bdd/) | curl（6,352 字） | §2.1 |
| [Example Mapping（Cucumber）](https://cucumber.io/docs/bdd/example-mapping/) | curl（1,558 字） | §3.5 |
| [Writing better Gherkin（Cucumber）](https://cucumber.io/docs/bdd/better-gherkin/) | curl（4,821 字） | §3.1・§3.2 |
| [Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants（arXiv 2602.00180）](https://arxiv.org/html/2602.00180) | curl（42,749 字） | §2.2 の 3 段階 |
| [Why AI Coding Agents Still Need Clear Specs（O'Reilly Radar）](https://oreillyradar.substack.com/p/why-ai-coding-agents-still-need-clear) | curl（14,386 字） | §2.2・§2.3・§3.4 |
| [Executable Specs as Guardrails for AI Coding Agents（aq.dev。ベンダーの記事）](https://aq.dev/guides/executable-specs-for-ai-coding-agents/) | curl（14,174 字） | §4.4 |
| Gherkin の言語定義（`cucumber/gherkin` の `gherkin-languages.json`） | curl | §3.2 の日本語のキーワード |
| npm の登録情報（playwright-bdd・@cucumber/cucumber・@playwright/test） | curl（2026-12-18） | §6.1 |
| Claude Code 公式ドキュメント（hooks・headless） | curl（2026-12-18） | §4.2・§4.4 |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-18 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-09** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | 振る舞い駆動開発（BDD）を採り、Gherkin で書いた仕様書と設計で決めた単体テスト仕様を AI が読んで、テストコードの生成・実装・実行のループを回し、E2E まで通してから人がエビデンスを確かめる仕組み |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md)（検証と完了判定は §6） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（チームの構成） / [インプリメント設計「ハーネスの部品」](15-harness-parts.md)（部品の一覧） / [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md)（GitHub と AWS の扱い） / [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md)（汎用版に入れた物） / [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) / [ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) |
