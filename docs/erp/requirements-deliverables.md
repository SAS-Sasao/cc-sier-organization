# 成果物一覧 — 要件定義までと要件定義から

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
  <a href="architecture/00-overview.html"><title>アーキテクチャ全体像を開く</title>
  <rect x="226" y="106" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">アーキテクチャ全体像</text>
  </a>
  <a href="architecture/01-business.html"><title>ビジネスアーキテクチャを開く</title>
  <rect x="226" y="138" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ビジネスアーキテクチャ</text>
  </a>
  <a href="architecture/02-system.html"><title>システム構成を開く</title>
  <rect x="226" y="170" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システム構成</text>
  </a>
  <a href="architecture/03-infrastructure.html"><title>インフラ構成を開く</title>
  <rect x="518" y="106" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インフラ構成</text>
  </a>
  <a href="architecture/04-data.html"><title>データモデルを開く</title>
  <rect x="518" y="138" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データモデル</text>
  </a>
  <a href="architecture/05-data-future.html"><title>データの置き場所と管理を開く</title>
  <rect x="518" y="170" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データの置き場所と管理</text>
  </a>
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
  <a href="architecture/06-ai-driven-future.html"><title>AI 駆動開発の将来像を開く</title>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の将来像</text>
  </a>
  <text x="228" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント設計のサブ 10 本</text>
  <a href="implementation/01-claude-code.html"><title>AI 駆動開発の環境を開く</title>
  <rect x="226" y="304" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の環境</text>
  </a>
  <a href="implementation/02-knowledge-generation.html"><title>知識からデータモデル・アプリ構成を作るを開く</title>
  <rect x="226" y="336" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">知識からデータモデル・アプリ構成を作る</text>
  </a>
  <a href="implementation/03-github.html"><title>GitHubを開く</title>
  <rect x="226" y="368" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GitHub</text>
  </a>
  <a href="implementation/04-cloud.html"><title>クラウドを開く</title>
  <rect x="226" y="400" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">クラウド</text>
  </a>
  <a href="implementation/05-product-standards.html"><title>プロダクトの標準を開く</title>
  <rect x="226" y="432" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プロダクトの標準</text>
  </a>
  <a href="implementation/06-docs-generation.html"><title>ドキュメント生成を開く</title>
  <rect x="518" y="304" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ドキュメント生成</text>
  </a>
  <a href="implementation/07-change-intake.html"><title>顧客からの改修受付を開く</title>
  <rect x="518" y="336" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">顧客からの改修受付</text>
  </a>
  <a href="implementation/08-agent-teams.html"><title>エージェントチームとハーネスを開く</title>
  <rect x="518" y="368" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">エージェントチームとハーネス</text>
  </a>
  <a href="implementation/09-bdd-loop.html"><title>BDD のループを開く</title>
  <rect x="518" y="400" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">BDD のループ</text>
  </a>
  <a href="implementation/10-harness-lessons.html"><title>ハーネスの知見集を開く</title>
  <rect x="518" y="432" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ハーネスの知見集</text>
  </a>
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="pre-project-plan.html"><title>事前整理の計画を開く</title>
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
  <a href="diagram-inventory.html"><title>図の棚卸しを開く</title>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">図の棚卸し</text>
  </a>
  <a href="open-questions.html"><title>未決事項台帳を開く</title>
  <rect x="250.1" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="259.1" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">未決事項台帳</text>
  </a>
  <a href="pj-operation-guide.html"><title>PJ 運営ガイドを開く</title>
  <rect x="364.62" y="502" width="117.191" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="373.62" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">PJ 運営ガイド</text>
  </a>
  <rect x="489.811" y="502" width="92.1" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="498.811" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">成果物一覧</text>
  <a href="revision-history.html"><title>改版履歴を開く</title>
  <rect x="589.911" y="502" width="77.68" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="598.911" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">改版履歴</text>
  </a>
  <a href="verification-items.html"><title>確認事項一覧を開く</title>
  <rect x="675.591" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="684.591" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">確認事項一覧</text>
  </a>
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">学習</text>
  <text x="12" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも読む</text>
  <a href="basics/00-curriculum.html"><title>学習ロードマップを開く</title>
  <rect x="150" y="554" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">学習ロードマップ</text>
  </a>
  <a href="basics/01-erp-toha.html"><title>ERP とは何かを開く</title>
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ERP とは何か</text>
  </a>
  <a href="basics/02-kaikei.html"><title>会計の基本を開く</title>
  <rect x="412.494" y="554" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="421.494" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">会計の基本</text>
  </a>
  <a href="basics/03-master-rireki.html"><title>マスタと履歴を開く</title>
  <rect x="512.594" y="554" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="521.594" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">マスタと履歴</text>
  </a>
  <a href="basics/04-invoice-denchoho.html"><title>インボイス制度と電子帳簿保存法を開く</title>
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インボイス制度と電子帳簿保存法</text>
  </a>
  <a href="basics/05-data-tenant.html"><title>全データ保有とマルチテナントを開く</title>
  <rect x="150" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">全データ保有とマルチテナント</text>
  </a>
  <a href="basics/06-erp-landscape.html"><title>世の中の ERP と GrowthNow の差別化を開く</title>
  <rect x="379.88" y="586" width="283.598" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="388.88" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">世の中の ERP と GrowthNow の差別化</text>
  </a>
  <a href="basics/30-seisan-gyomu.html"><title>生産管理の業務を開く</title>
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務</text>
  </a>
  <a href="basics/31-seisan-kinou.html"><title>生産管理システムに必要な機能を開く</title>
  <rect x="800.418" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="809.418" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理システムに必要な機能</text>
  </a>
  <a href="basics/32-seisan-flow.html"><title>生産管理の業務フローを開く</title>
  <rect x="150" y="618" width="164.2" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務フロー</text>
  </a>
  <a href="basics/33-seisan-yogo.html"><title>生産管理の用語集を開く</title>
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の用語集</text>
  </a>
  <a href="basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**この文書で受け持つ成果物**: 「E-4 ドキュメント運用ルール」。

<!-- /diagram:o-01 -->

---

**目的**: PM と各成果物の担当が、ある成果物を、いつ、どの文書に書き、いまどこまで材料があるかを引くための一覧である。

**背景**: 要件定義で作る文書は、読み手（社内合意・投資判断・開発指示）ごとに必要な粒度が違う。そこで先に成果物を割り、それぞれの読み手を決める（§0）。案件は未確定で、特定顧客向けではなく自社製品の要件定義を前提にする。

**伝えること**:

1. 成果物は、1/29 までに素案（または線引きだけ）を揃えるもの（§1）と、2 月から作るもの（§2）に分ける。1/31 は、2 月に要件定義を始められる状態にする期限である（D-10）
2. 要件定義書も概要設計書も、1 冊の本ではなく文書の群である。固まった章から順に、設計へ送る（§4。束ね方は案）
3. いまどこまであるかは、§1・§2 の表の「状態」の列で見る。🟡 は、叩き台か材料となる文書があることを示す

## 全体の見取り図

| 見る所 | 引けること |
|---|---|
| 凡例 | 文書 ID・成果物 ID・状態の印の意味 |
| §0 なぜ先に一覧を作るか | 3 種類の読み手と、要る粒度 |
| §1 要件定義までに作る成果物 | 1/29 までの到達と、材料になる文書・状態 |
| §2 要件定義から作る成果物 | 要件定義で作るものと、概要設計で作るもの（案） |
| §3 集計 | 段階ごと・状態ごとの件数 |
| §4 文書への束ね方（図 R-03） | どのフェーズで作り、何に依存し、どの文書の群に入るか（案） |
| §5 HTML と MS365 | 形式の方針案と、詳しい頁 |

本書は「何を出すか」を受け持つ。「どう進めるか」は[PJ 運営ガイド](pj-operation-guide.md)、「どう作るか」は[システムインプリメント設計](system-implementation-design.md)、図で出すものは[図の棚卸し](diagram-inventory.md)が受け持つ。

---

## 凡例（ID・タグ・記号）

<details class="legend" open>
<summary>凡例 — 文書 ID・成果物 ID・タグ・記号</summary>

ERP の文書と成果物には、次の ID とタグを付けている。**同じ凡例を [ERP トップ](index.html) にも載せている。**

**文書 ID**（ファイル名は変えず、各文書の管理の表とカードに出す）

| 接頭辞 | 意味 | 範囲 | 置き場所 |
|---|---|---|---|
| **PM** | PJ 運営（Project Management）。計画・台帳・一覧 | `PM-01` PJ 運営ガイド / `PM-02` 事前整理の計画 / `PM-03` 成果物一覧 / `PM-04` 未決事項台帳 / `PM-05` 図の棚卸し / `PM-06` 改版履歴 / `PM-07` 確認事項一覧 / `PM-08` 図の描き方 | `docs/erp/` 直下 |
| **AR** | アーキテクチャ（ARchitecture）。ERP 製品をどう作るか | `AR-00`〜`AR-06`・`AR-09`〜`AR-18`（07・08 は欠番） | `architecture/` |
| **AI** | AI 駆動開発。開発の仕組み（インプリメント設計） | `AI-00` 親 / `AI-01`〜`AI-17` サブ | `system-implementation-design.md` と `implementation/` |
| **LB** | 学習（ERP 入門。Learning Basics）。番号はファイル名の番号と同じ | `LB-00`〜`LB-61` | `basics/` |

AI 駆動開発の将来像（`AR-06`）と、そこから分けた 3 本（`AR-09`〜`AR-11`）は、置き場所はアーキテクチャだが、領域のタグは「AI 駆動開発」である。

**タグ**

| タグ | 値 | 意味 |
|---|---|---|
| **領域** | ERP 製品 / AI 駆動開発 / PJ 運営 / 学習 | 何についての文書か |
| **段階** | 事前整理 / 要件定義 / 概要設計 / 常設 | いつ作る・使うか。常設は段階を問わず使い続けるもの（台帳・運営・学習） |
| **成果物** | A-1〜G-5 | その文書が受け持つ（材料になる）成果物。本書の成果物の ID で書く |

成果物タグの補い:

- **本書 §1・§2 の「材料・受け持つ文書」列が正本**で、各文書のタグはそこから逆に書き出す
- **学習（LB）の文書に付くタグは材料の意味で、その文書が成果物そのものではない**

**成果物 ID**: A 企画・投資判断 / B 業務要件 / C 機能要件 / D 非機能要件 / E 方式・前提 / F 管理 / G 概要設計（案）

**ほかの ID**（紛れやすいもの）

| ID | 意味 | 例 |
|---|---|---|
| Q-NN | 未決事項（[未決事項台帳](open-questions.md)） | Q-40 |
| D-NN | 決定事項（未決事項台帳 §2） | D-10 |
| N + 番号 | 文書の中で挙げた、未決事項台帳に未起票の論点（ハイフンなし） | N27 |
| 図 ID | 図の棚卸しの ID。**2 桁で書く**（A-01、O-01） | A-16 |

> **図の A-01 と成果物の A-1 は別物である。** 図はアーキテクチャ図（A-01〜）、成果物は企画（A-1〜）。図 ID は 2 桁、成果物 ID は 1 桁で区別する。

**状態**: ✅ 済 / 🟡 叩き台・材料となる文書あり / ⚪ 未着手
**読み手**: 合 = 社内合意 / 投 = 投資判断 / 開 = 開発指示
**旧必須度**: 1/31 の意味の決定（D-10）より前の、1 月の必須度。◎ 1 月必須 / ○ 1 月に素案 / △ 2 月以降

</details>

---

## 0. なぜ先に一覧を作るか

**読み手が 3 種類いて、必要な粒度が違う**ためである。

| 読み手 | 知りたいこと | 粒度 |
|---|---|---|
| **社内合意** | 何を作るのか、何を作らないのか | 範囲と境界 |
| **投資判断** | いくらかけて、いつ、いくら返るのか | 数字と根拠 |
| **開発指示**（概要設計へ） | どう作るのか | 機能・データ・IF |

1 冊に混ぜると、投資判断者には細かすぎ、開発者には粗すぎる文書になる。

---

## 1. 要件定義までに作る成果物（事前整理 〜1/29）

2 月に要件定義を始めるために、**1/29 までに素案（または線引きだけ）を揃えるもの**。ここで作るのは素案で、**確定させるのは要件定義・概要設計**である。週ごとの段取りは [事前整理の計画](pre-project-plan.md) にある。

<!-- deliverables:pre -->
| ID | 成果物 | 目的 | 読み手 | 事前整理での到達 | 材料・受け持つ文書 | 状態 | 旧必須度 |
|---|---|---|---|---|---|---|---|
| A-1 | 事業背景・目的 | なぜ作るのか。ブループリントの文章化 | 合 投 | 素案 | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)（ID なし・組織の決定記録） | 🟡 | ◎ |
| A-2 | ターゲット市場・顧客像 | 233 万社のどこを狙うのか（D-16 で決定: 既存顧客はアップセル、新規は AX 系から。社数は未調査） | 合 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`。分けた頁: [DX レベルの判定](architecture/17-dx-level.md)） | 🟡 | ◎ |
| A-3 | 競合比較表 | D365(BC) / 現状クラウド / kintone / 国産会計クラウド | 合 投 | 素案 | [ERP 入門「世の中の ERP と GrowthNow の差別化」](basics/06-erp-landscape.md)（`LB-06`） | 🟡 | ◎ |
| A-4 | **価格・収益モデルと根拠** | @8,000 円を正当化する価値の定義（Q-14: その価値は何か・Q-41: 課金単位は何か） | 投 | 素案（価格の試算） | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| A-5 | 目標と達成シナリオ | 120 億/5 年を分解（新規 / 単価向上 / 移行） | 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| A-6 | 開発費・要員・期間の概算 | 投資判断の分母。開発費と運用費の両方 | 投 | 試算 | — | ⚪ | ○ |
| A-7 | プロダクトロードマップ | どの順で出すか。MVP の定義 | 合 投 開 | 素案（MVP の範囲） | — | ⚪ | ◎ |
| A-8 | ブランディング素案 | 約束する価値・名前・トーン | 合 投 | 素案 | — | ⚪ | ○ |
| A-9 | マーケティング素案 | 誰にどう届けるか | 合 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`。分けた頁: [DX レベルの判定](architecture/17-dx-level.md)） | 🟡 | ○ |
| B-1 | **スコープ定義（対象 / 対象外）** | 境界の明示。これが無いと際限なく広がる | 合 開 | 対象・対象外の線だけ | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)の対象 4 領域（ID なし・組織の決定記録）・[アーキテクチャ全体像](architecture/00-overview.md)（`AR-00`） | 🟡 | ◎ |
| C-4 | **概念データモデル** | 「全データを保有」の実体 | 開 | 叩き台 | [データモデル](architecture/04-data.md)（`AR-04`。分けた頁: [エンティティの一覧](architecture/14-entity-list.md)・[取引の仕分けと項目](architecture/15-transaction-items.md)）・[データの置き場所と管理](architecture/05-data-future.md)（`AR-05`） | 🟡 | ◎ |
| C-5 | **外部 IF 一覧** | 内部 8 / 外部 11 / 商流 3 | 合 開 | 済 | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)§2（ID なし・組織の決定記録） | ✅ | ◎ |
| D-2 | **マルチテナント要件** | 分離水準。後から変えられない | 開 | 方式の候補だけ | [ERP 入門「全データ保有とマルチテナント」](basics/05-data-tenant.md)（`LB-05`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`）・データモデル（`AR-04`）・[インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md)（`AI-05`）・[テナント分離の実装](architecture/18-tenant-isolation.md)（`AR-18`） | 🟡 | ◎ |
| E-1 | アーキテクチャ方針 | 概要設計への橋渡し | 開 | ブループリント | アーキテクチャ全体像（`AR-00`）・[システム構成](architecture/02-system.md)（`AR-02`）・データモデル（`AR-04`）・データの置き場所と管理（`AR-05`） | 🟡 | ◎ |
| E-2 | 技術スタック前提 | 本番 AWS・PoC は Vercel（D-12 で決定）/ 画面は TypeScript（枠組みは未決）/ Claude Code × GitHub | 開 | 前提の素案 | システム構成（`AR-02`）・インフラ構成（`AR-03`） | 🟡 | ◎ |
| E-3 | **AI 駆動開発の方式**（インプリメント設計） | 開発の仕組みの全体。どこで何を AI に任せるか | 開 | 素案 | [システムインプリメント設計](system-implementation-design.md)（`AI-00`）・[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md)（`AI-02`）・インプリメント設計「プロダクトの標準」（`AI-05`）・[インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`）・[インプリメント設計「BDD のループ」](implementation/09-bdd-loop.md)（`AI-09`）・[インプリメント設計「ハーネスの知見集」](implementation/10-harness-lessons.md)（`AI-10`）・[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)（`AR-06`） | 🟡 | ◎ |
| E-4 | ドキュメント運用ルール | HTML と MS365 の使い分け | 合 開 | 素案 | [PJ 運営ガイド](pj-operation-guide.md)（`PM-01`）§6・本書（`PM-03`）§5・[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md)（`AI-06`） | 🟡 | ◎ |
| E-5 | **AI 駆動開発標準** | 使うツールと機能の標準化。Skill / Subagent / Memory / Plugin の作り方と置き場所 | 開 | 素案（章 3・4・6・7） | システムインプリメント設計（`AI-00`）・[インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md)（`AI-01`）・インプリメント設計「エージェントチームとハーネス」（`AI-08`。分けた頁: [インプリメント設計「ハーネスの部品」](implementation/15-harness-parts.md)） | 🟡 | ◎ |
| E-8 | **アーキテクチャ全体図（ブループリント）** | 正本の所在・連携方式・ゾーン構成 | 合 開 | ブループリント | アーキテクチャ全体像（`AR-00`） | 🟡 | ◎ |
| F-1 | **未決事項台帳** | 何が決まっていないか | 合 開 投 | 期限の引き直しは保留（N24。期限を過ぎた 32 件〔2026-12-31 時点〕の期限は変えていない） | [未決事項台帳](open-questions.md)（`PM-04`） | 🟡 | ◎ |
| F-2 | 前提・制約一覧 | 要件が成立する条件 | 合 開 | 素案 | — | ⚪ | ○ |
<!-- /deliverables:pre -->

> **法令要件（B-4）は §2 に置いた。** 電子帳簿保存法・インボイスは「後から足せない」ため、旧必須度は ◎ である。
> ただし事前整理では**対応水準の論点（Q-04）を未決事項台帳に残すところまで**とし、中身は 2 月の業務要件で書く。

**E-3 と E-5 の違い**

- AI 駆動開発の方式（E-3）は、開発の仕組み全体の**方式**（どこで何を AI に任せるか。システムインプリメント設計が親）
- AI 駆動開発標準（E-5）は、使うツールの**標準**（Skill・Subagent などの作り方と置き場所。インプリメント設計「AI 駆動開発の環境」）

<details>
<summary>E-5 AI 駆動開発標準 — 章立て（◎）</summary>

| 章 | 内容 | 必須度 |
|---|---|---|
| 0 | 位置づけ | ○ |
| 1 | リポジトリ初期構成標準 | ○ |
| 2 | CLAUDE.md・rules/ の作成・改訂ルール | ○ |
| **3** | **Subagent カタログ標準** | **◎** |
| **4** | **Skill カタログ標準** | **◎** |
| 5 | Memory 運用標準 | ○ |
| **6** | **権限設計標準** | **◎** |
| **7** | **完了判定・受入判定の規律** | **◎** |
| 8 | 秘密情報管理標準 | ○ |
| 9 | ハーネスの配布標準（D-20） | ○ |
| 10 | AI 実行コスト管理 | ○ |

**章 3・4・6・7 が核**で、残りは ○ でよい。[インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md) と重複させず、そこを参照する。

</details>


---

## 2. 要件定義から作る成果物（2 月〜）

2 月の PJ 開始後に書き始めるもの。**材料となる文書がすでにあるもの（🟡）は、そこから書き起こす。**

### 2.1 要件定義で作る

<!-- deliverables:rd -->
| ID | 成果物 | 目的 | 読み手 | 段階 | 材料・受け持つ文書 | 状態 | 旧必須度 |
|---|---|---|---|---|---|---|---|
| B-2 | 業務一覧（会計 / HCM・GW / 勤怠 / 経費 / 明細） | ERP 全体像の把握。括弧内は例示で、範囲は製品の括り方の決定（D-09: ERP = 販売・生産・店舗、HCM ほか） | 合 開 | 要件定義 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| B-3 | To-Be 業務フロー（主要シナリオ） | O2C / P2P / 月次決算 / 給与サイクル | 開 | 要件定義 | ビジネスアーキテクチャ（`AR-01`）・[ERP 入門「生産管理の業務フロー」](basics/32-seisan-flow.md)（`LB-32`。生産のみ） | 🟡 | ○ |
| B-4 | **法令要件一覧** | 電帳法・インボイス・労基・社保。**後から足せない**（Q-04: 対応水準） | 合 開 | 要件定義 | [ERP 入門「インボイス制度と電子帳簿保存法」](basics/04-invoice-denchoho.md)（`LB-04`。学習） | 🟡 | ◎ |
| B-5 | 帳票・画面一覧 | 作る量の見積もり根拠 | 開 投 | 要件定義 | — | ⚪ | △ |
| B-6 | 用語集（ユビキタス言語） | 業務用語と技術用語の対応表 | 合 開 | 要件定義 | [ERP 入門「生産管理の用語集」](basics/33-seisan-yogo.md)（`LB-33`。生産のみ） | 🟡 | ○ |
| C-1 | 機能一覧（FBS） | 機能の網羅と階層 | 合 開 投 | 要件定義 | [ERP 入門「生産管理システムに必要な機能」](basics/31-seisan-kinou.md)（`LB-31`。生産のみ） | 🟡 | ◎ |
| C-2 | ユースケース / ユーザーストーリー | 誰が何をするか | 開 | 要件定義 | — | ⚪ | ○ |
| C-3 | **権限・ロール定義** | 職務分離。会計では統制要件そのもの | 開 | 要件定義 | — | ⚪ | ○ |
| C-6 | **アプリ改修機構の要件**（キントーン化） | 顧客がどこまで変えられるかの線引き（Q-01） | 合 開 | 要件定義 | [インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md)（`AI-07`） | 🟡 | ◎ |
| C-7 | 組み込み分析の要件 | 「BI 不要」の水準。指標定義の置き場所 | 合 開 | 要件定義 | — | ⚪ | ◎ |
| D-1 | 非機能要求一覧 | IPA 非機能要求グレードを下敷きにする | 開 投 | 要件定義 | — | ⚪ | ○ |
| D-3 | セキュリティ・監査要件 | 監査証跡、アクセス制御 | 開 合 | 要件定義 | [インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md)（`AI-05`） | 🟡 | ○ |
| D-4 | 性能・規模要件 | 830 社 / 18 万 Lic を前提にした規模感 | 開 | 要件定義 | — | ⚪ | ○ |
| D-5 | 移行要件 | 現行レガシーからの AX マイグレーション | 開 投 | 要件定義 | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`。分けた頁: [インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md)）（マイグレのチームの受け持ちとデータ移行の印） | ⚪ | ○ |
| D-6 | 運用・保守要件 | 法改正対応のランニング含む | 投 開 | 要件定義 | — | ⚪ | △ |
| E-6 | **GitHub 運用標準** | リポジトリ構成・ブランチ・権限・PR・Actions・Pages | 開 | 要件定義 | [インプリメント設計「GitHub」](implementation/03-github.md)（`AI-03`） | 🟡 | ○ |
| E-7 | **クラウド標準（AWS / Vercel）** | 環境構成・IaC・命名・ネットワーク・監視・コスト管理 | 開 | 要件定義 | [インプリメント設計「クラウド」](implementation/04-cloud.md)（`AI-04`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`） | 🟡 | ○ |
| F-3 | WBS・体制図 | 誰がいつ何をやるか（2 月の PJ 計画） | 合 投 | 要件定義 | [事前整理の計画](pre-project-plan.md)（`PM-02`。事前整理の分）・[PJ 運営ガイド](pj-operation-guide.md)（`PM-01`）§2 | 🟡 | ○ |
| F-4 | 変更管理ルール | 要件が動いたときの手続き | 合 | 要件定義 | — | ⚪ | △ |
<!-- /deliverables:rd -->

> **GitHub 運用標準（E-6）とクラウド標準（E-7）は 2 月以降に書く。** ただし材料（インプリメント設計「GitHub」「クラウド」）は事前整理の間にある。
> E-6 は章 1・2（ブランチ運用 / コミット・PR 規約）から書ける。E-7 は、インフラの問い（Q-20）が D-12（本番 AWS・PoC は Vercel）で決まったため、章 1〜3 を書ける。
> AI 駆動開発標準（E-5）は §1（事前整理で素案）にある。

<details>
<summary>E-6 GitHub 運用標準 — 章立て（○）</summary>

| 章 | 内容 |
|---|---|
| 0 | 位置づけ |
| **1** | **リポジトリ構成とブランチ運用** |
| **2** | **コミット・PR 規約** |
| 3 | レビューと auto-merge 基準 |
| 4 | Issue / Projects 運用 |
| 5 | GitHub Actions 標準（CI/CD） |
| 6 | 権限とシークレット管理 |
| 7 | GitHub Pages 配信ルール |

章 1・2 が実質 ◎、章 5〜7 は 2 月以降でも可。本リポジトリの Git の運用ルール（`.claude/rules/git-workflow.md`）から流用できる。

</details>

<details>
<summary>E-7 クラウド標準（AWS / Vercel）— 章立て（○）</summary>

| 章 | 内容 |
|---|---|
| 0 | 位置づけ |
| **1** | **選択基準（AWS / Vercel の使い分け）** |
| **2** | **データ所在とテナント分離方針** |
| **3** | **認証基盤方針** |
| 4 | IaC 標準 |
| 5 | 環境分離（開発 / 検証 / 本番） |
| 6 | セキュリティ・監査要件への対応 |

章 0〜3 が実質 ◎、章 4〜6 は △。
**章 1 は AWS と Vercel の使い分けの問い（Q-20）そのもの**（D-12 で決定: 本番 AWS・PoC は Vercel）で、[システム構成](architecture/02-system.md) §3 に「データ層は AWS 一本」という材料がある（理由は[インフラ構成](architecture/03-infrastructure.md) §7）。

</details>

### 2.2 概要設計で作る（案）

要件定義を受けて方式を決める文書。名前と範囲は案で、2 月の PJ 計画で見直す。

- G-1〜G-3 は、フェーズ × 成果物の図（図 R-03）の概要設計の列（論理データモデル・外部 IF 設計・アーキテクチャ方針）にあたる
- テナント分離方式（G-4）と移行方式（G-5）は、概要設計書のテナントと移行の章に対応する

<!-- deliverables:bd -->
| ID | 成果物 | 目的 | 読み手 | 段階 | 材料・受け持つ文書 | 状態 | 旧必須度 |
|---|---|---|---|---|---|---|---|
| G-1 | 論理データモデル（案） | C-4 を受けた共通マスタ・テナント方式 | 開 | 概要設計 | [データモデル](architecture/04-data.md)（`AR-04`） | 🟡 | — |
| G-2 | 外部 IF 設計（案） | C-5 を受けた項目・電文・エラー処理 | 開 | 概要設計 | — | ⚪ | — |
| G-3 | アーキテクチャ方針・確定版（案） | E-1・E-8 の確定。サービス HUB の方式（D-22。比較は[サービス HUB の作り方](architecture/12-service-hub.md)）の確定を含む | 開 | 概要設計 | [アーキテクチャ全体像](architecture/00-overview.md)（`AR-00`）・[システム構成](architecture/02-system.md)（`AR-02`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`）・[データの置き場所と管理](architecture/05-data-future.md)（`AR-05`） | 🟡 | — |
| G-4 | テナント分離方式（案） | D-2 を受けた分離の実装方式 | 開 | 概要設計 | [ERP 入門「全データ保有とマルチテナント」](basics/05-data-tenant.md)（`LB-05`）・データモデル（`AR-04`）・[インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md)（`AI-05`）・テナント分離の実装（`AR-18`） | 🟡 | — |
| G-5 | 移行方式（案） | D-5 を受けた移行の手順と順番 | 開 | 概要設計 | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`。分けた頁: [インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md)）（移行の方式・対応表・現新比較） | ⚪ | — |
<!-- /deliverables:bd -->

---

## 3. 集計

§1・§2 の表から数えた値。

<!-- deliverables:summary -->
| 段階 | 件数 | ✅ 済 | 🟡 叩き台・材料あり | ⚪ 未着手 |
|---|---|---|---|---|
| §1 要件定義まで（事前整理） | 21 | 1 | 16 | 4 |
| §2.1 要件定義から | 19 | 0 | 10 | 9 |
| §2.2 概要設計（案） | 5 | 0 | 3 | 2 |
| **合計** | 45 | 1 | 29 | 15 |

群ごとの件数: A 9 / B 6 / C 7 / D 6 / E 8 / F 4 / G 5（計 45）
<!-- /deliverables:summary -->

---

## 4. 文書への束ね方（案）

45 件を 45 ファイルにすると読めないので、6 つの文書の群に束ねる案である（§4.2 の表の下の「詳細」）。

### 4.1 要件定義書も概要設計書も「文書群」である

**どちらも 1 冊の本ではなく、章ごとに版を切る文書の集まりである。** 要件定義書の章が固まってから、その章を受けて概要設計書の章を書く（§4.2 の図）。**固まった章から順に設計へ送る**のが前提で、全章を同時に確定させるのは現実的ではない。

| 1 冊扱いにすると | 実際に困ること |
|---|---|
| 全章が揃うまで設計に進めない | **期間（2 月以降。WBS・体制図〈F-3〉で決める）を全部直列に使ってしまう** |
| 版が 1 つしか切れない | どの章が確定済みかを区別できない |

### 4.2 フェーズ × 成果物

**図 R-03** フェーズ × 成果物

**どのフェーズで作るか**と**何に依存するか**を示す図。横がフェーズ、縦が成果物の系統で、矢印は「これが決まらないと次が書けない」向きを指す。成果物名は正式決定前の呼び名である。

<!-- diagram:r-03 -->

<svg viewBox="0 -28 1084 762" class="fit" data-name="14" role="img" aria-label="フェーズと成果物の対応。横は企画、業務要件、システム要件、概要設計（基本設計）、詳細設計へ。縦は企画・投資判断、業務、システム、データ、外部 IF、方式・標準、管理の 7 系統。矢印は「これが決まらないと次が書けない」向きで、企画書から業務要件定義書、そこからシステム要件定義書と概念データモデル、システム要件定義書から概念データモデルと外部 IF 一覧、概念データモデルから論理データモデル、外部 IF 一覧から外部 IF 設計、論理データモデルと外部 IF 設計からアーキテクチャ方針、そこから詳細設計・実装へ進む。標準ドキュメントと管理ドキュメントは全フェーズで使う。成果物名は正式決定前の呼び名。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aR03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bR03" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M124 0 H306 L315 17 L306 34 H124 L133 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M316 0 H498 L507 17 L498 34 H316 L325 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M508 0 H690 L699 17 L690 34 H508 L517 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M700 0 H882 L891 17 L882 34 H700 L709 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M892 0 H1074 L1083 17 L1074 34 H892 L901 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="40" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="40" width="116" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="132" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="132" width="116" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="224" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="224" width="116" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="316" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="316" width="116" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="408" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="408" width="116" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="500" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="500" width="116" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="600" width="1084" height="66" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="600" width="116" height="66" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="124" y="505" width="954" height="90" rx="4" fill="color-mix(in srgb,var(--accent) 10%,var(--bg2))" stroke="none"/>
  <rect x="124" y="605" width="954" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 10%,var(--bg2))" stroke="none"/>
  <path d="M301 86 L412 86 L412 139" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M493 178 L604 178 L604 231" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M412 217 L412 362 L523 362" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M604 309 L604 323" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M523 270 L503 270 L503 454 L523 454" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M685 362 L715 362" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M685 454 L715 454" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M877 362 L892 362 L892 536 L877 536" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M796 493 L796 511" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <path d="M877 564 L907 564" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aR03)"/>
  <text x="221.5" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">企画</text>
  <text x="413.5" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務要件</text>
  <text x="605.5" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システム要件</text>
  <text x="797.5" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">概要設計（基本設計）</text>
  <text x="989.5" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">詳細設計へ</text>
  <text x="8" y="22" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">成果物の系統</text>
  <text x="9" y="91" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">企画・投資判断</text>
  <text x="9" y="183" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務</text>
  <text x="9" y="275" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">システム</text>
  <text x="9" y="367" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ</text>
  <text x="9" y="459" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">外部 IF</text>
  <text x="9" y="555" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">方式・標準</text>
  <text x="9" y="638" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">管理</text>
  <text x="138" y="538" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">標準ドキュメント（全フェーズで使う）</text>
  <g><title>GitHub</title><rect x="382.9" y="522.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(385.7,524.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>AWS</title><rect x="406.9" y="522.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(409.7,524.8) scale(0.36) translate(-0,-0)"><g id="R03i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="R03i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="R03i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Vercel</title><rect x="430.9" y="522.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(433.7,524.8) scale(0.6) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <text x="138" y="556" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">E-5 AI 駆動開発標準 ／ E-6 GitHub 運用標準 ／</text>
  <text x="138" y="574" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">E-7 クラウド標準（AWS / Vercel）</text>
  <text x="138" y="629.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">管理ドキュメント（全フェーズで使う）</text>
  <text x="138" y="647.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">F-1 未決事項台帳 ／ PJ 運営ガイド ／ F-3 WBS・体制図</text>
  <rect x="139" y="47" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="220" y="73.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">企画書 A-1〜A-9</text>
  <text x="220" y="90.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">背景・市場・競合</text>
  <text x="220" y="107.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">価格・ロードマップ</text>
  <rect x="331" y="139" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="412" y="157" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務要件定義書</text>
  <text x="412" y="174" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務一覧・業務フロー・</text>
  <text x="412" y="191" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法令要件</text>
  <text x="412" y="208" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">B-2〜B-4 ほか</text>
  <rect x="523" y="231" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="604" y="257.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">システム要件定義書</text>
  <text x="604" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能一覧・権限・非機能</text>
  <text x="604" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C-1・C-3・D-1 ほか</text>
  <rect x="523" y="323" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="604" y="349.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">概念データモデル</text>
  <text x="604" y="366.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">主要エンティティと関連</text>
  <text x="604" y="383.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C-4</text>
  <rect x="715" y="323" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="796" y="349.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">論理データモデル</text>
  <text x="796" y="366.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通マスタ・テナント方式</text>
  <text x="796" y="383.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G-1（案）</text>
  <rect x="523" y="415" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="604" y="433" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外部 IF 一覧</text>
  <text x="604" y="450" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">内部 8 / 外部 11 /</text>
  <text x="604" y="467" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">商流 3</text>
  <text x="604" y="484" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C-5</text>
  <rect x="715" y="415" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="796" y="441.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外部 IF 設計</text>
  <text x="796" y="458.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">項目・電文・エラー処理</text>
  <text x="796" y="475.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G-2（案）</text>
  <rect x="715" y="511" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="796" y="537.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">アーキテクチャ方針</text>
  <text x="796" y="554.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体図 A-01 の確定版</text>
  <text x="796" y="571.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G-3（案）</text>
  <rect x="907" y="511" width="162" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="988" y="546" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">詳細設計・実装</text>
  <text x="988" y="563" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ここから先</text>
  <text x="418" y="274" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">法令要件</text>
  <text x="10" y="686" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">成果物名は正式決定前の呼び名。（案）の付く ID は、概要設計の成果物の案</text>
  <text x="10" y="716" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 712 L84 712" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aR03)"/>
  <text x="90" y="716" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">これが決まらないと次が書けない</text>
</svg>

<!-- /diagram:r-03 -->

| # | 読み取り |
|---|---|
| 1 | **業務要件が決まらないと、システム要件もデータモデルも書けない。** ここが最上流 |
| 2 | **概念データモデルは 2 フェーズにまたがる。** システム要件で輪郭を決め、概要設計で論理モデルにする |
| 3 | **標準ドキュメントと管理ドキュメントは特定フェーズの成果物ではない。** 全フェーズで参照・更新し続けるため、図では帯で描く |

<details>
<summary>詳細: 文書群への束ね方と読み手・形式</summary>

| 文書群 | 含む成果物 | 読み手 | 形式 |
|---|---|---|---|
| ① 企画・投資判断 | A-1〜A-9 | 合意・投資判断 | MS365（PowerPoint） |
| ② 要件定義書（複数） | B-1〜B-6 / C-1〜C-7 / D-1〜D-6 / F-2 | 合意・開発 | MD 原本 → PowerPoint（D-29） |
| ③ 概要設計書（複数） | G-1〜G-5（案）。②を受けて作成 | 開発 | MD 原本 → PowerPoint（D-29） |
| ④ 方式・標準 | E 群（アーキテクチャ文書とインプリメント設計が受け持つ） | 開発 | HTML（Git 管理） |
| ⑤ 未決事項台帳 | F-1 | 全員 | HTML（随時更新） |
| ⑥ PJ 運営ガイド | F-3 / F-4 | 合意 | HTML（Git 管理） |

</details>

<details>
<summary>詳細: 衝突する成果物の組み合わせ</summary>

矢印で表せない関係が 1 つある。**双方向に衝突するもの**である。

| 組み合わせ | 何が衝突するか |
|---|---|
| **C-4 ⟷ C-6** | 概念データモデルとアプリ改修機構。顧客が自由に項目を足せるほど、統一されたデータモデルは成立しない |

**片方だけ先に決めると、もう片方で破綻する。** 未決事項台帳の**改修の線引き（Q-01）とデータの持ち方（Q-02）は対で決める**。

</details>

### 4.3 章ごとの版の切り方

| 版 | 意味 | 設計へ送ってよいか |
|---|---|---|
| v0.x | 書きかけ（事前整理の素案はここ） | 送らない |
| **v0.5** | **内容は固まったが未決が残る** | **送ってよい。未決を明記すること** |
| v1.0 | 未決も解消 | 送ってよい |

> **v0.5 を設けるのが肝である。** v1.0 を待つと設計へ入れない。未決を抱えたまま送り、何が未決かを [未決事項台帳](open-questions.md) で追えるようにする。

---

## 5. HTML と MS365 の使い分け

**方針案**: 原本は Markdown で Git に置き、HTML を自動生成する。MS365 が要る文書は、**その Markdown から書き出す**（手で二重管理しない）。形式ごとの役割、文書ごとの使い分け、HTML と MS365 の比較は、[PJ 運営ガイド](pj-operation-guide.md) §6 にある。

> **Markdown → Word/PowerPoint の自動変換は未検証**（Q-12: 社内フォーマットを変換で再現できるか）。
> 社内フォーマット（表紙・改訂履歴・承認欄）が決まっていれば、変換は現実的でない可能性がある。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 成果物一覧（事前整理・要件定義・概要設計） |
| 文書 ID | **PM-03** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | E-4 |
| 対象 | GrowthNow（データドリブン ERP） |
| 期限 | 2027-01-31 = **2 月に要件定義を始められる状態にする期限**（D-10）。要件定義・概要設計は 2 月以降 |
| 更新日 | 2027-01-02 |
| 前提 | **案件は未確定。** 特定顧客向けではなく自社製品の要件定義 |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [未決事項台帳](open-questions.md) / [システムインプリメント設計](system-implementation-design.md) / [図の棚卸し（5W2H）](diagram-inventory.md) |
