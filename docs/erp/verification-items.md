# 確認事項一覧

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
  <a href="requirements-deliverables.html"><title>成果物一覧を開く</title>
  <rect x="489.811" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="498.811" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">成果物一覧</text>
  </a>
  <a href="revision-history.html"><title>改版履歴を開く</title>
  <rect x="589.911" y="502" width="77.68" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="598.911" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">改版履歴</text>
  </a>
  <rect x="675.591" y="502" width="106.52" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="684.591" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">確認事項一覧</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも開いて使う。

<!-- /diagram:o-01 -->

---

**目的**: 各頁を直す人と確かめる人が、その頁でまだ確かめていない事を引くための頁である。

**背景**: 本体には成果物として書くべき内容だけを置き、確認していないことはここに集めている。

**伝えること**:

1. 文書ごとに 1 から番号がある。下の一覧で文書の名前を押すと、その節へ飛ぶ
2. 番号は本文から指しているので、振り直さない
3. 人が決める問いは、ここではなく[未決事項台帳](open-questions.md)にある

## 全体の見取り図

分けた頁の中身の確認事項は、番号を変えないために、元の頁の節に残してある。その件数は「ほかに」の所にある。

<!-- items:index -->
| 文書 | 件数（確かめた物を含む） |
|---|---|
| [PJ 運営ガイド](#pm-01) | 15 |
| [事前整理の計画](#pm-02) | 9 |
| [成果物一覧](#pm-03) | 7 |
| [未決事項台帳](#pm-04) | 6 |
| [図の棚卸し](#pm-05) | 8 |
| [改版履歴](#pm-06) | 1 |
| [確認事項一覧](#pm-07) | 1 |
| [図の描き方](#pm-08) | 2（ほかに [図の棚卸し](#pm-05) の節） |
| [アーキテクチャ全体像](#ar-00) | 27 |
| [ビジネスアーキテクチャ](#ar-01) | 45 |
| [システム構成](#ar-02) | 11 |
| [インフラ構成](#ar-03) | 34 |
| [データモデル](#ar-04) | 13 |
| [データの置き場所と管理](#ar-05) | 36 |
| [AI 駆動開発の将来像](#ar-06) | 53 |
| [2 つのブループリントの読み方](#ar-09) | 1（ほかに [AI 駆動開発の将来像](#ar-06) の節に 13） |
| [ソフトウェアファクトリーの検討](#ar-10) | 2（ほかに [AI 駆動開発の将来像](#ar-06) の節に 15） |
| [環境のコード化と、運用保守の AI との協業](#ar-11) | 3（ほかに [AI 駆動開発の将来像](#ar-06) の節に 7） |
| [サービス HUB の作り方](#ar-12) | 2（ほかに [データの置き場所と管理](#ar-05) の節に 7） |
| [データの意味の管理](#ar-13) | 3（ほかに [データの置き場所と管理](#ar-05) の節に 14） |
| [エンティティの一覧](#ar-14) | 1（ほかに [データモデル](#ar-04) の節に 7） |
| [取引の仕分けと項目](#ar-15) | 1（ほかに [データの置き場所と管理](#ar-05) の節に 11） |
| [Aurora と Glue への反映](#ar-16) | 2（ほかに [インフラ構成](#ar-03) の節に 9） |
| [DX レベルの判定](#ar-17) | 1（ほかに [ビジネスアーキテクチャ](#ar-01) の節に 9） |
| [テナント分離の実装](#ar-18) | 17 |
| [システムインプリメント設計](#ai-00) | 11 |
| [インプリメント設計「AI 駆動開発の環境」](#ai-01) | 4 |
| [インプリメント設計「知識からデータモデル・アプリ構成を作る」](#ai-02) | 9 |
| [インプリメント設計「GitHub」](#ai-03) | 5 |
| [インプリメント設計「クラウド」](#ai-04) | 6 |
| [インプリメント設計「プロダクトの標準」](#ai-05) | 5 |
| [インプリメント設計「ドキュメント生成」](#ai-06) | 4 |
| [インプリメント設計「顧客からの改修受付」](#ai-07) | 2 |
| [インプリメント設計「エージェントチームとハーネス」](#ai-08) | 58 |
| [インプリメント設計「BDD のループ」](#ai-09) | 12 |
| [インプリメント設計「ハーネスの知見集」](#ai-10) | 8 |
| [インプリメント設計「要件定義チーム」](#ai-11) | 2（ほかに [エージェントチームとハーネス](#ai-08) の節に 8） |
| [インプリメント設計「要件定義の入力・問合せ・用語集」](#ai-12) | 1（ほかに [エージェントチームとハーネス](#ai-08) の節に 11） |
| [インプリメント設計「設計チーム」](#ai-13) | 2（ほかに [エージェントチームとハーネス](#ai-08) の節に 10） |
| [インプリメント設計「マイグレーションのチーム」](#ai-14) | 1（ほかに [エージェントチームとハーネス](#ai-08) の節に 7） |
| [インプリメント設計「ハーネスの部品」](#ai-15) | 1（ほかに [エージェントチームとハーネス](#ai-08) の節に 8） |
| [インプリメント設計「案件のリポジトリと AWS」](#ai-16) | 3（ほかに [エージェントチームとハーネス](#ai-08) の節に 7） |
| [インプリメント設計「汎用版と試しの結果」](#ai-17) | 2（ほかに [エージェントチームとハーネス](#ai-08) の節に 7） |
| [ERP 入門「学習ロードマップ」](#lb-00) | 10 |
| [ERP 入門「ERP とは何か」](#lb-01) | 5 |
| [ERP 入門「会計の基本」](#lb-02) | 5 |
| [ERP 入門「マスタと履歴」](#lb-03) | 5 |
| [ERP 入門「インボイス制度と電子帳簿保存法」](#lb-04) | 7 |
| [ERP 入門「全データ保有とマルチテナント」](#lb-05) | 6 |
| [ERP 入門「世の中の ERP と GrowthNow の差別化」](#lb-06) | 13 |
| [ERP 入門「生産管理の業務」](#lb-30) | 9 |
| [ERP 入門「生産管理システムに必要な機能」](#lb-31) | 14 |
| [ERP 入門「生産管理の業務フロー」](#lb-32) | 11 |
| [ERP 入門「生産管理の用語集」](#lb-33) | 9 |
| [ERP 入門「メタデータハブ入門」](#lb-60) | 16 |
| [ERP 入門「エージェントのためのデータ基盤」](#lb-61) | 2（ほかに [ERP 入門「メタデータハブ入門」](#lb-60) の節に 8） |
<!-- /items:index -->

---

## 0. この一覧の使い方

- **確認していないことを、文書の本体ではなくここに書く**。本体には成果物として書くべき内容だけを置く
- 項目は文書ごとに 1 から番号を振る。本文から指すときは「確認事項一覧の AR-03-4」のように **文書 ID と番号** で書く
- これから足す項目は、1 文目に、何を確かめていないかを書く
- 確かめたら行を消さず、末尾に「→ 確認済み（日付・方法）」と書き足す
- 決める必要があるもの（問い）は [未決事項台帳](open-questions.md) へ。ここは「事実を確かめていない」ものを置く

<!-- 節の目印 --><a id="pm-01" style="scroll-margin-top:56px"></a>

## PM-01 PJ 運営ガイド（AI 駆動開発前提）

文書: [PJ 運営ガイド（AI 駆動開発前提）](pj-operation-guide.md)

1. 社内の既存 PJ 運営ルール・標準を確認していない。本ガイドと衝突する可能性がある
2. 実際の体制（人員・役割・決裁者）を聞いていない。§2 は一般論に留まり、§2.1 の体制図は役割の箱だけの仮置き（Q-25）
3. MS365 の運用環境（SharePoint / Teams / 承認フロー）を確認していない
4. §12.1・§12.3 の実測値は本リポジトリのもので、GrowthNow 開発には別途計測が要る。値は、2026-08-16 に `status: completed` のタスク記録 237 件のうち、未検証事項を書いていたのは 18 件（7.6%）。2026-08-09 に、統制系（hooks・rules・CLAUDE.md・skills）の変更を含む PR が 60 件中 10 件（16.7%）で、どれも機械レビューも人間レビューも通っていなかった。ERP の文書の PR は、オーナーがマージしていた。Office の生成は Excel だけで、実績は 1 本だった。§14.1 のツールのうち、Claude Code と GitHub は使用中だった（本文から 2027-01-01 に外した値の控え）
5. 工数・コストの実績値を持っていない。§16 は方針のみ
6. 本ガイドは運用して検証していない（v0.1 素案）
7. §1.2 のシステムアーキテクチャ全体図（図 A-01）は、未決事項台帳で未決の 2 点（Q-02: 全データの持ち方 / Q-29: 既存アプリの中身）を 1 つの形で描いている。Q-02 には仮置きの印があり、Q-29（販売管理。ベータ版があるという聞き取りは PM-02-9）には印が無い。詳細は確認事項一覧の AR-00-1
8. §1.1 の全体イメージ詳細（図 A-20）は素案で、ブループリントの読み取りにオーナー未確認の解釈を含む。製品構成や方式の決定は図ではなく未決事項台帳（Q-NN）と各アーキテクチャ文書に従う。システムアーキテクチャ全体図（図 A-01）は、Q-02（全データの持ち方）と Q-03（テナントの分離水準）を 1 つの形（Aurora 1 クラスタ・RLS。RLS は行レベルセキュリティ、[インフラ構成](architecture/03-infrastructure.md) §10）で描いている。同じ図の Java は生産管理の仮置き（Q-38: 言語を Python に統一するか は未決）。詳細は確認事項一覧の AR-00-5〜AR-00-11
9. 2026-12-17 の組み替えで置いた枠だけの章（§5.2 変更の受け付け・§7 コミュニケーション管理・§8 課題管理・§9 障害管理・§10 リスク管理・§13 品質管理・§15 セキュリティ・情報管理・§17 運用・保守への引渡し管理）は、「決めること（案）」を並べただけで、社内の既存の運営ルールと照らしていない。項目の過不足は未確認。中身は 2/1 以降に書く。各フェーズの会議・承認の流れ（§3.1）と、ツールの追加・契約の管理（§14.1）も同じである
10. §2.3 の AI の役割と §14.1 のツールの表は、2026-12-17 時点の他文書（D-11・D-12・2 つのブループリントの読み方 §2.5）からの要約で、実際の運用で確かめていない
11. §13 品質管理と §12 レビュー管理の境界（テストの確認をどちらで扱うか）は仮の線引きで、オーナー未確認
12. §2.1 の体制図（図 H-02）の役割の切り方（決裁者 / PJ 責任者 / PM / 5 つの役割）と、決裁者に「投資判断・顧客合意」を当てたことは執筆者の仮置きで、オーナー未確認。未決事項台帳の「決める人」（企画・業務・アーキ・営業）との対応も決めていない
13. メタ表の「前提」行と §14.1 の開発環境（Ubuntu と Docker）は D-21 で決定した。本番のイメージの土台を Ubuntu とするのは仮置きで、未決事項台帳に記録していない（台帳に載せるかはオーナー判断待ち）
14. §0 で、本ガイドをインプリメント設計の直近と近い将来の形に合わせると位置づけたが、段で書き分けているのは §2.3（AI の役割）だけで、ほかの章（進捗・レビュー・品質など）が近い将来にどう変わるかはまだ書いていない。近い将来の形そのものも素案で、まだ作っていない
15. §2.3 の比較表は 2 つのブループリントの読み方 §2.5 の要約で、GrowthNow 専用の部品（知識の正本 X-13 など）が揃う前の要約である。直近の運営が表のとおりに回るかは確かめていない

<!-- 節の目印 --><a id="pm-02" style="scroll-margin-top:56px"></a>

## PM-02 事前整理の計画 — 2 月の要件定義を始められる状態にする（〜2027-01-29）

文書: [事前整理の計画 — 2 月の要件定義を始められる状態にする（〜2027-01-29）](pre-project-plan.md)

1. オーナーが事前整理に使える時間を確認していない。実働 27 日はカレンダー上の日数
2. 年末年始の休み（12/29〜1/4）と 12/28 の扱いは仮定（年末年始の稼働日は Q-27 で未決）
3. ブランディング・マーケティングを社内の誰が持つか、既にあるブランドの決まりごと（ロゴ・言葉づかい）があるかは確認していない
4. 企画の素案を誰が承認するか（投資判断の会議体）は確認していない
5. 2 月の PJ の体制・期間は未定（1/31 の意味の決定 D-10）。§4 の「2 月以降に書く」は、2 月の計画で組み直す前提
6. 期限が 12/12 の未決 7 件（Q-15・Q-16・Q-24・Q-25・Q-27・Q-31・Q-39）と、柱を止める Q-13（既存顧客の移行か新規開拓か。2026-12-17 に D-16 で決定）・Q-40（MDM に上げる範囲。期限の 12/19 も過ぎて未決）が、P1〜P2 に答えを得られる見込みは確かめていない
7. 費用試算（1-6）に必要な AWS の料金は、まだ取得していない
8. §2.2 の全体イメージ詳細（図 A-20）は素案。描き直す条件として 2-1・2-5 を挙げたが、Q-39（会計・勤怠・経費・明細をどの群に置くか）など[アーキテクチャ全体像](architecture/00-overview.md)の未確認点（確認事項一覧の AR-00-3・AR-00-6）も図に影響する
9. §2.4 の成熟度（ほぼ完成 / ベータ版 / PoC）はオーナーからの聞き取り（2026-12-09）で、実物のコード・画面・データを見ていない。店舗管理と、会計 / 経費 / 明細発行の状況は未確認（Q-31 / Q-39）

<!-- 節の目印 --><a id="pm-03" style="scroll-margin-top:56px"></a>

## PM-03 成果物一覧 — 要件定義までと要件定義から

文書: [成果物一覧 — 要件定義までと要件定義から](requirements-deliverables.md)

1. 社内の要件定義書フォーマットを確認していない。標準テンプレート・承認フローがあれば本一覧の束ね方（§4）は変わる
2. 投資判断の決裁プロセス（誰が、どの数字を見て決めるか）を聞いていない
3. IPA 非機能要求グレードを下敷きにする前提で書いたが、社内でその慣行があるかは未確認
4. 各成果物の工数を見積もっていない。2 月以降の要件定義に何週かかるかは答えられていない
5. 既存の社内資料（他のブループリント・議事録・企画書）の有無を確認していない
6. 「状態」と「材料・受け持つ文書」は文書の主題から判断したもので、中身が成果物の求める水準に達しているかは測っていない。🟡 は「書き起こす材料がある」以上の意味を持たない
7. G 群（概要設計）の範囲と名前は、既存の図から起こした案で、誰とも合意していない

<!-- 節の目印 --><a id="pm-04" style="scroll-margin-top:56px"></a>

## PM-04 未決事項台帳

文書: [未決事項台帳](open-questions.md)

1. 未決の Q（§1）と起票前の候補（§4）で網羅できているかは分からない。要件定義を進めると増えるはず。既存アプリの存在が分かって Q-29〜Q-31 を足したように、まだ出ていない前提が他にもある可能性がある
2. 期限はこちらで割り振った案で、関係者と合意していない。§4 の「決める人・期限」も案
3. 「決める人」の多くがオーナーになっている。実際の決裁者は Q-25（実際の体制）が埋まるまで不明
4. 各問いの難易度・調査工数を見積もっていない
5. 台帳と他の文書で前提が食い違っている箇所がある。システムアーキテクチャ全体図（図 A-01。[アーキテクチャ全体像](architecture/00-overview.md) §1.2）は「マスタはデータ HUB 方式」と、既存の販売管理を使う形を 1 つの形で描いているが（仮置きの印があるのは前者だけ）、台帳では Q-02（全データの持ち方）と Q-29（既存アプリの中身）が未決。販売管理の言語（Python）は仮置きの印つきで描いている（確認事項一覧の AR-00-1）（2027-01-01: 販売管理は Python で動いているため、図の仮置きの印を外した）
6. §5.1 の「効く箇所」は各文書から未決の章を移したときの記載のままで、節の番号を文書の現状と 1 件ずつ突き合わせてはいない。§5.2 の索引は本文に ID が出てくる節を機械で拾ったもので、出てくることと依存していることは同じではない

<!-- 節の目印 --><a id="pm-05" style="scroll-margin-top:56px"></a>

## PM-05 図の棚卸し（5W2H）

文書: [図の棚卸し（5W2H）](diagram-inventory.md)

1. 図の一覧で網羅できているかは分からない（当初 27 件で棚卸し。要件定義を進めると増える）
2. 各図の作成工数を見積もっていない
3. ★★ の図（当初 18 件）が 1 月に間に合うかを検証していない
4. JavaScript を使う図はまだ 1 つも作っておらず、生成器での動作も未検証（SVG のみ確認済み）（2027-01-01: JavaScript で描く図は無いが、図 A-20 の横と縦の切り替えは JavaScript で動く）
5. 印刷・PDF 書き出し時の見え方を確認していない
6. Word / PowerPoint へ図をどう持ち込むかが未定（Q-10 / Q-11 / Q-12）
7. 図が 1 画面に収まることは、表示域 1366×625 と 1536×785 の画面を機械で撮って確かめた。実物のノートパソコンのブラウザと、スマートフォンの実機では見ていない。縮めた後の箱の名前は、図 A-20 を除いて 1366×625 で 9px 以上。補いの字はそれより小さく、横長に並べ直した 11 枚（図 A-01・A-04・A-19・A-22・A-23・A-24・A-27・A-32・E-01・O-09・Y-05）で 7.7〜9.7px、ほかの 8 枚（図 A-10・A-16・A-17・A-26・A-30・A-31・B-10・R-03）で 8.2〜8.97px、図 A-36・A-38 で 7.9px（番号の輪の数字は 7.0px）、図 A-37 で 7.0px になる
8. ブラウザの倍率を上げても、表示域の幅が 1125px 以上で高さが 560px 以上のうちは、図を画面に合わせて縮めたままにする。1536×785 の 125% や 1920×950 の 150% では、図の字が 100% のときとほとんど変わらない。それより倍率を上げるか、図の「拡大」で読む

<!-- 節の目印 --><a id="pm-06" style="scroll-margin-top:56px"></a>

## PM-06 改版履歴

文書: [改版履歴](revision-history.md)

1. 2026-12-17 より前の行は、各文書に残っていた経緯の記述から起こしたもので、git の履歴と 1 件ずつ突き合わせてはいない。日付の分からない行は「—」にした

<!-- 節の目印 --><a id="pm-07" style="scroll-margin-top:56px"></a>

## PM-07 確認事項一覧

文書: [確認事項一覧](verification-items.md)

1. 各文書から移した項目は、移す前の章と件数を照合したところまでで、文言を 1 件ずつ突き合わせてはいない。アーキテクチャ全体像は旧 §5.1・§5.2 の 25 件を重複をまとめて 19 件（移設時の再検証なしなど 3 件を含む）にし、図のアイコンの出典（旧 §5.2 の 13）は本文へ戻したため、件数は一致しない

<!-- 節の目印 --><a id="pm-08" style="scroll-margin-top:56px"></a>

## PM-08 図の描き方 — 手段の選び方と、形・色・書き方の決まり

文書: [図の描き方 — 手段の選び方と、形・色・書き方の決まり](diagram-guide.md)

この頁は図の棚卸しから分けた。中身の確認事項は、上の「図の棚卸し」の節にある。

1. 書き方の決まりの 5 つが、いまの図の SVG の全部に当てはまるかは確かめていない
2. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない

<!-- 節の目印 --><a id="ar-00" style="scroll-margin-top:56px"></a>

## AR-00 00 アーキテクチャ全体像 — 製品の部品と、そのつながり（ブループリント）

文書: [00 アーキテクチャ全体像 — 製品の部品と、そのつながり（ブループリント）](architecture/00-overview.md)

1. システムアーキテクチャ全体図（図 A-01）は、未決事項台帳で未決の 2 点（Q-02 マスタの持ち方 / Q-29 既存販売管理の実態）を 1 つの形で描いている。Q-02 には仮置きの印があり、Q-29 には印が無い。オーナー発言が根拠で、台帳側と揃えていない（`system-architect` の指摘）
2. アプリごとの成熟度（図 A-02）は[事前整理の計画](pre-project-plan.md) §2.4 へ移した。聞き取りで実物を見ていないことは、PM-02-9 にある
3. 店舗管理と、会計 / 経費 / 明細発行の状況は未確認（Q-31 / Q-39）
4. §3 で HUB に上げる範囲（どの取引まで共通化するか）は線引きしていない（Q-40）
5. 全体イメージ詳細（図 A-20）・システムアーキテクチャ全体図（図 A-01）の箱を 1 つずつ突き合わせてはいない。2 つの HUB の分け方はオーナーの言葉からの筆者の解釈を含み（[データの置き場所と管理](architecture/05-data-future.md) §1.0）、サービス HUB の方式（旧 N21）とデータ HUB の置き場所（N27）は未決のまま描いている。全体図でデータ HUB の中に S3（原本）を置いたのは筆者の配置（2027-01-01: サービス HUB の方式は D-22 で決まり、図も合わせた。確定は費用の試算の後）
6. ブループリントの読み取りは目視で、作成者の意図は確かめていない。とくに原本の「勤怠管理・経費管理・明細発行」の列から「現状クラウドサービス 6 億」への矢印の意味（今の 6 億の事業が勤怠・経費・明細の製品か。Q-39: 会計・勤怠・経費・明細をどの群に置くか の手がかり）と、比較の吹き出し（D365・SAS）が「ツール」と製品全体のどちらを指すか
7. 「AI」の雲が何を指すかは解釈していない。「ツール」の箱の中身も未確認。キントーン化の実現方式は決まっていない
8. AI 受託開発を「請負・受託」の段に置いたのと、図 A-20 で「ERP に加わる」と書いたのは筆者の解釈（AI フリー開発が開発手法か製品機能かとは別の論点）
9. 「現状クラウドサービス 6 億」が年額かどうかは確かめていない。原本は「6億（@400円/月）」で、18 万 Lic × 400 円 × 12 か月 = 8.64 億と合わない（[ビジネスアーキテクチャ](architecture/01-business.md) §5）。費用の検算は同書に譲り、本書ではしていない
10. 生産管理の Java はオーナーの見込みによる仮置きで、実物を見ていない（Q-29: 既存アプリの中身）。図の Java の箱は Simple Icons に Java のロゴが無いため OpenJDK のアイコンを使った。実装が OpenJDK 系かは確かめていない
11. 全体イメージ詳細（図 A-20）の中身は既存の文書とオーナーの方針からの転記で、本書で新しく決めたことは無い。公開 API・Webhook の箱は「サードパーティ化」から筆者が補ったもので、どの文書でも設計していない
12. Claude を呼ぶ経路（[インフラ構成](architecture/03-infrastructure.md) §4・§5 の Amazon Bedrock か Anthropic の API か）、「チャット形式のカスタマイズ」が何を指すか、製品の中で Claude Code を動かす形（Agent SDK・ヘッドレス実行など）とマルチテナントの SaaS に組み込むときの利用条件は確かめていない（製品の中の AI を Claude に寄せる決定 D-11 の先）。過去のアーキテクチャ・業務知識を AWS 側に持つときの原本の置き場所も未決（N7 はデータ定義の原本の問いで、知識全体に広げるかは別に決める）
13. Vercel を PoC 段階で使う（D-12）ときの構成と、PoC から本番へ移す扱いは決まっていない。インフラ構成の PoC 段階の構成は AWS のまま書いてある
14. 請負・受託から本体・AX 化への線はイメージだけで、移す対象・時期・方法は設計していない（受託で作ったものをアドオン環境〈Q-01: 顧客改修の線引き〉に載せるのか、顧客を GrowthNow のテナントに移すのか）
15. 過去の受託開発・SES の業務知識を Claude Code に読ませてよい範囲は確かめていない（N31）。顧客との契約（秘密保持）で、顧客名・設計書・業務の決まりのどこまでを社内の知識にしてよいかは案件ごとに違うはずで、棚卸しもしていない
16. Ubuntu は「使うと思う」というオーナーの言葉からの仮置き。Docker を開発環境でどう使うか（Dev Container か、手元の Compose か）は決めていない
17. 本書の大部分は PJ 運営ガイドから移設した内容で、移設のときに再検証はしていない
18. システムアーキテクチャ全体図（図 A-01）は未決事項台帳で未決の Q-02（全データの持ち方）・Q-03（テナントの分離水準）を 1 つの形（Aurora 1 クラスタ・RLS）で描いている。RLS は行レベルセキュリティ（インフラ構成 §10）。方式の決定は図ではなく台帳と各文書に従う
19. システムアーキテクチャ全体図（図 A-01）のデータ HUB の箱の中身（ハブサービス（MDM）と Aurora）はインフラ構成の仮置きで、データ HUB の置き場所（N27）次第で変わる
20. 共通トランザクションの数は、[データモデル](architecture/04-data.md) §3.4 ではエンティティとして 4 件、[取引の仕分けと項目](architecture/15-transaction-items.md) §5 では共通 6 件 + 候補 3 件で、数え方が 2 通りある。システムアーキテクチャ全体図（図 A-01）はデータモデル §3.4 を出典にしている。どちらに揃えるかは決めていない
21. 店舗管理・購買・経費・明細のスキーマは割り当てていない（[インフラ構成](architecture/03-infrastructure.md) §4.1）。勤怠は今のところ `hcm` スキーマに入っている
22. 業務アプリの 4 群（ERP / 会計 / HCM / 勤怠・経費・明細）は、オーナーの回答（2026-12-17）でブループリント原本の配置に合わせた仮置き。インフラ構成 §4.1 の `hcm`（勤怠を含む）や[エンティティの一覧](architecture/14-entity-list.md)の O18・[取引の仕分けと項目](architecture/15-transaction-items.md)の TR-50（勤怠を HCM に置く）との整理は済んでいない（Q-39: 会計・勤怠・経費・明細をどの群に置くか）（2027-01-01: 勤怠と経費は既存のサービスを使うと決まった〈D-27〉。どのサービスかと、置く群は未確認）
23. アーキテクチャの各図の下端の、システム構成のレイヤー（図 A-19）での位置を示す帯は、どの層を点けるかを筆者が図ごとに判断した。オーナーには確かめていない
24. 図に足した製品のアイコンは Simple Icons（v16.41.0、CC0-1.0）と AWS Architecture Icons（2026 年 7 月 31 日の版。Redshift など一部は aws-icons 3.3.0）のパス。ロゴの利用条件（商標の扱い）を各社の規定で確かめていない
25. 全体イメージ詳細（図 A-20）が 1 画面に収まることは、表示域 1366×625 と 1536×785 の画面を機械で撮って確かめた。実物のノートパソコンのブラウザ（タスクバーやブックマークの帯が出た状態）と、スマートフォンの実機では見ていない。補いの字は、表示域 1366×625 で 6.1〜6.4px、A4 の縦に印刷すると約 4.4px（印刷用の幅での計算。紙では見ていない）になる。画面では「拡大」で読む前提
26. アーキテクチャの頁は、どれも作成中だった（頁の一覧から 2027-01-01 に外した値の控え）
27. システムアーキテクチャ全体図（図 A-01）の「社員・店舗スタッフ」と「顧客企業の利用者」は別の人と決まったが（D-28）、それぞれがどの会社に属し、何をする人かは確かめていない。ログインの対象と、課金の数え方（Q-41）に関わる（2027-01-01: 前者は GrowthNow を作る側〈自社〉の人、後者は GrowthNow を契約した会社の人と決まった〈D-28〉。残るのは、自社の人が何の ID で入り、契約した会社の環境で何をするかである。課金の数え方は未決のまま）

<!-- 節の目印 --><a id="ar-01" style="scroll-margin-top:56px"></a>

## AR-01 01 ビジネスアーキテクチャ — 誰に何を売り、120 億に何が要るか（素案）

文書: [01 ビジネスアーキテクチャ — 誰に何を売り、120 億に何が要るか（素案）](architecture/01-business.md)

1. §4 の「いま」の作業内容は想定。顧客の実業務は 1 社も確認しておらず、連携が未実装であることからの推論
2. 削減時間・削減額は 1 件も算出していない。§6.4 の 3 つの入力がどれも無い
3. §4 の箇所 7（勤怠 → 給与）は、給与への連携が実装済みかを確認していない。勤怠をどの群に置くかは未決である（Q-39）（2027-01-01: 勤怠は既存のサービスを使う〈D-27〉。給与への連携が実装済みかは未確認のまま）
4. 会計モジュールの有無が未確認（Q-39: 会計・勤怠・経費・明細をどの群に置くか）。箇所 4・5・8 は会計が GrowthNow の中にある前提で描いている
5. §5・§6 の数字（6 億 / 830 社 / 18 万 Lic / @400 円 / @8,000 円）はブループリントの目視書き起こし（プログラム計画 §1.1）で、桁の誤読がありうる。互いに噛み合ってもいない（Q-15）
6. 120 億が年額か 5 年累計かを確認していない。§5 は年額として計算した
7. §6.1 の 217 Lic / 社は平均で、分布は分からない。少数の大口が平均を引き上げている可能性がある
8. §6.2 の時給 3,000 円・年 600 万円はこちらで置いた仮定
9. §6.3 の「ライセンス＝全従業員」は 217 という数字からの推測
10. 新規顧客の獲得見込み、解約率、移行にかかる期間は扱っていない
11. D365 BC・GEN の価格と機能は[ERP 入門「世の中の ERP と GrowthNow の差別化」](basics/06-erp-landscape.md)の調査に依存しており、本書では再確認していない
12. 顧客がいま販売・生産・会計を何で運用しているかを確認していない（Q-15: 現状クラウドサービスは何のサービスか）。§4 の推論はこれに依存する。既存アプリに実取引のデータがあるかも未確認で、§6.4 の 1 はそれが前提
13. §6.1 の差額は自社のライセンス料だけで、置き換わる他製品の費用を見ていない
14. ブループリントの D365 BC @20,000 円が何の単価かは未確認。同 ERP 入門でも公式価格（¥11,994 / ¥16,491）との差を確認できていない
15. §4.3 の提供側の保守量と、§6.3 の課金単位の素案には裏付けがない
16. §4.2 の区分（2 / 5 / 2 / 1）は、台帳の未決との対応を机上で付けたもので、各箇所の実装の難しさは見ていない。データ HUB 方式そのもの（Q-02: 全データの持ち方）は全箇所の前提
17. §1・§2 のターゲット（国内・中小企業・DX が進んでいない・製造と販売・年商 20 億円以上）と道筋（AX マイグレーション / AX コンサルティング → GrowthNow、勤怠・経費・明細からのアップセル）は 2026-12-17 のオーナーの口頭の発言を、同日にオーナーの了承を得て D-16 として記録したもの。年商 20 億円以上は「くらい」の目安
18. 既存の勤怠・経費・明細の利用企業を現状クラウドサービスの 830 社と同じとみなしたのは、全体イメージ詳細（図 A-20）の矢印とオーナー発言からの読み。契約データで突き合わせていない（Q-15）
19. §1.1 の入口の事業（AX コンサルティング・AX マイグレーション・受託開発・SES）の単価・件数・粗利、GrowthNow へ移る割合は、1 つも確認していない
20. §2.1 の「中小企業」と「年商 20 億円以上」をどう組み合わせるかを確認していない。中小企業基本法の定義（資本金・従業員数）では年商は基準にならない
21. §2.1 の条件に合う国内の企業数、案件で取引のある企業の数と内訳は調べていない
22. §3 の訴求点 7 件は執筆者の素案で、オーナー・営業の確認を受けていない。顧客に聞いて確かめた訴求点は 1 つも無い
23. §1.3 の「対象の時期が違う、という読み方はできる（案）」（入口の AX コンサルティングと製品の「コンサル不要」）はオーナー未確認
24. 図 Y-06 の受託開発・ERP カスタマイズから GrowthNow への点線は、全体イメージ詳細の「将来の移行」の矢印を写した素案。SES から GrowthNow へのつながりは描いていない
25. §1.2 の道筋 3（勤怠・経費・明細からのアップセル）は、執筆者がブループリントの単価の引き上げから読んだ案を、オーナーが「よさそうなら取り入れたい」「既存顧客はアップセルに持っていく想定」として同日に採用したもの。案件で取引のある企業へのアップセルが何を指すか（いまの案件に GrowthNow を加えて提案する、と読んだ）は確認していない。採った理由と、段階的に広げる・条件で絞るという進め方は執筆者の検討で、顧客には確かめていない
26. §1.1 で AI 駆動開発を収益源ではなく原価の側に置いたのは執筆者の整理。オーナーは AI 駆動開発を事業の全体の一つとして挙げており、外販（AI 受託開発以外）にするかは確認していない
27. §2.3 の「いきなり ERP を入れ替えるのではなく、レガシーの移行や業務の見直しを先に請けて関係を作る」は、道筋 1・2 を執筆者が具体化したもので、オーナー未確認
28. [DX レベルの判定](architecture/17-dx-level.md)の DX 推進指標の記載は「DX推進指標」のガイダンス（2026 年 8 月版の PDF）から pypdf で取り出したテキストで読んだ。全文を読んだのは p.1〜p.23・p.26〜p.29・p.33〜p.39・p.43〜p.53・p.57〜p.84。p.24〜p.25・p.30〜p.32・p.40〜p.42・p.54〜p.56（設問のポイント）は設問文だけ。ページ番号は PDF のページ番号。図の中の文字の取り違えは原本の目視で確かめていない
29. 「認定基準」に基づく設問の一覧（している／していない で答える設問）はガイダンスに載っておらず、DX 推進指標の本体（回答用の様式）を見ていない
30. [DX レベルの判定](architecture/17-dx-level.md) §2 の 9 問への絞り込み、同 §3 の群の分け方と入口への振り分けは執筆者の案で、オーナー未確認（レベル 3 以下を狙う範囲とすること自体は 2026-12-18 のオーナー決定）。ガイダンスは「成熟度レベルの把握や特定のレベルへの到達が目的化しないよう留意」と書いており（p.11）、レベルを営業の振り分けに使う使い方はガイダンスの想定する使い方ではない
31. 日本政策金融公庫の金利の優遇（基準利率より 0.2% 低い）はガイダンス p.8 の記載だけで、対象・条件・期限を公庫の側で確かめていない
32. 顧客の自己申告のレベルが実態と合うかは確かめようが無い。商談でのヒアリングに何分かかるか、顧客が答えてくれるかも未確認
33. 設問の番号（1〜35）はガイダンスの 2026 年 2 月改訂版のもの。改訂前の版の番号とは対応しない
34. [DX レベルの判定](architecture/17-dx-level.md) §3 でレベル 2〜3 を狙う範囲に入れたのは 2026-12-18 のオーナーの口頭の発言（「レベル2以上は既存システムの移行としてターゲットにできないかな？少なくともLV3くらいまではターゲットにできそう」）。「くらい」の幅と、レベル 4 を含む企業の扱いは確かめていない
35. [DX レベルの判定](architecture/17-dx-level.md) §1 のレベル 2〜3 の「部門ごとのシステムの寄せ集めが残りやすく」は、ガイダンス p.18 の「全社戦略は存在しているものの、各部門の取組をまとめたもの」からの執筆者の読み。顧客の実際のシステム構成では確かめていない
36. §1.1 で決まっているのは、初期移行費用が本体の導入と請負の AX マイグレーションのどちらからも、受託追加開発が導入後のアドオンと請負の他新規開発のどちらからも発生すること。**確かめていないのは受け方**で、AX マイグレーションを請負の契約で受けるか初期移行費用として受けるか、他新規開発を請負の契約で受けるか受託追加開発として受けるかの 2 点。決まるまで、同じ仕事を、請負の行と収益源の行の両方に足して数えない
37. §1.2 のアップセル・置き換え・クロスセルの 3 つの分け方と、ERP カスタマイズ・AX の取引先を置き換えに置いたのは執筆者の案・読みで、オーナー未確認。オーナーが挙げたのは SES・ERP と無関係の受託の取引先がクロスセルにもなること（2026-12-18 の口頭の見立て）だけ。D-16 の「アップセル」を既存顧客全体を広げる意味と読んだのも執筆者の解釈で、オーナーに確かめていない
38. §1.2 の「SES・受託の窓口は情報システム部門や開発の担当であることが多く」は執筆者の一般論で、自社の取引先では確かめていない
39. §1.2 の SES・受託の守秘義務の懸念は、自社の SES 契約・受託契約の条項を読んでいない。過去の案件の情報を社内で使ってよい範囲は台帳の候補 N31 で未決。N31 は AI 駆動開発での利用だけを問うており、営業での利用は入っていない
40. §3 で訴求点を守りと攻めに分けたのはオーナー指示（2026-12-18）。§3.2 の A1〜A5（決められること）と、守りは DX レベル 0〜1・攻めは 2〜3 に効くという対応は執筆者の案で、顧客にもオーナーにも確かめていない
41. §3.2 A1 の「販売・生産の ERP と勤怠・給与が別の製品だと、受注ごとの人件費は出しにくい」は執筆者の一般論。競合製品の原価計算の機能は調べていない
42. §3.2 A1 の前提の、勤怠の打刻を受注・製造指図の単位で取れるかは、既存の勤怠アプリの仕様を見ていない
43. §3.2・§6.2 の「売上の約 1.0%」（利益の改善で埋めるのに要る幅）は、差額 年 約 1,979 万円（217 Lic × 月 7,600 円 × 12）を年商 20 億円で割った仮定の計算。217 Lic の企業の年商が 20 億円かは確かめていない。利益の改善が実際に起きるかは 1 件も測っていない
44. 2026-12-18 のオーナーの発言（レベル 2〜3 をターゲットに）は問いかけの形だったため、D-16 に決定として記録してよいかをオーナーに確かめ、同日に了承を得た（確認済み）。残る未確認は確認事項 34 の「くらい」の幅とレベル 4 の扱い
45. §8 の原価の計算・指標定義・移行機能は、設計の文書がまだ無い

<!-- 節の目印 --><a id="ar-02" style="scroll-margin-top:56px"></a>

## AR-02 02 システム構成 — 正本の置き場所・連携の規則・データベース・層の分け方

文書: [02 システム構成 — 正本の置き場所・連携の規則・データベース・層の分け方](architecture/02-system.md)

1. 既存 DB の中身を見ていない（§7 の 6 項目。Q-35: 既存 DB の 6 項目）。§5 の B2 推奨は As-Is を確認せずに出している
2. §3 のデータベース構成は `data-architect` の机上の提案で、性能・費用とも実測していない
3. @8,000 円/月に運用費が乗るかは未試算（Q-34）
4. §4 の言語方針は、社内のスキル分布を確認していない（Q-38: 言語の統一）。生産管理が Java であることも実物で確認していない
5. §2 の Transactional Outbox、§3 の在庫の追記台帳方式は、本件で動かして確かめていない
6. DWH（Q-32）は未決。インフラは D-12 で本番 AWS と決まったが、§3・§4 の該当行は仮置きのまま見直していない
7. データ HUB 方式そのもの（Q-02）、顧客改修の線引き（Q-01）、MDM に上げる範囲（Q-40）も未決で、§1・§5・§6 は仮置き
8. 本書の内容は PJ 運営ガイドから移設したもので、移設時に再検証していない
9. §4 とシステム構成のレイヤー（図 A-19）の L4 の 5 つの箱・L5 の 3 区画は、サービス HUB とデータ HUB（図 A-23）と[データの置き場所と管理](architecture/05-data-future.md) §1.0 から筆者が当てはめたもので、オーナーには確かめていない。L7 の Ubuntu は仮置き、L2 の AI は Claude（D-11、経路は未決）
10. 在庫などのいまの値・採番の連番・冪等キーを「サービス HUB のデータ」の区画に置いたのは筆者の当てはめ（N27: データ HUB の置き場所と同期の間隔）。インフラ構成 §4.1 の `hub` スキーマには在庫の移動と残高が入っており、分け方は決まっていない
11. ハブサービス（MDM）の実行をどの層で表すかは決めていない。マスタは L5 の `hub` から配る形で描いたが、システム全体構成（図 E-01）では実行はサービス HUB の列に置いている（旧 N21: サービス HUB の形・N26: マスタを登録・変更する場所）（2027-01-01: 形は D-22 で決まったが、どの層で表すかは決めていない）

<!-- 節の目印 --><a id="ar-03" style="scroll-margin-top:56px"></a>

## AR-03 03 インフラ構成 — 使う技術とサービス、データの流れ、外部とのつなぎ方（仮案）

文書: [03 インフラ構成 — 使う技術とサービス、データの流れ、外部とのつなぎ方（仮案）](architecture/03-infrastructure.md)

1. この構成は机上の案で、1 つも動かしていない。PoC 段階も未実施
2. 費用を試算していない。@8,000 円/月で成立するかは分からない。ALB・NAT Gateway・Transfer Family・Aurora・常駐するコンテナ・インターフェイス型の VPC エンドポイントは使わなくても時間で課金されるが、金額は取得していない
3. §3 のファイル形式は想定で、全銀フォーマット・JP PINT・e-Tax・eLTAX・e-Gov の仕様書を確認していない
4. 各サービスの仕様を公式ドキュメントで確認していない。とくに次の 4 点は前提にしているが未確認
  - Aurora から分析基盤へデータを出す方式（候補を挙げていない）
  - RDS Proxy と行レベルセキュリティの相性。トランザクションの中の `SET LOCAL` なら接続を固定しないことは公式の文書で確かめた（2027-01-02）。実機では測っていない
  - Lambda で顧客の処理を安全に分離できる範囲
  - 東京リージョンで Bedrock の必要なモデルが使えるか
5. 既存アプリの言語・枠組み・DB の構造を見ていない（Q-29: 既存アプリの中身 / Q-35: 既存 DB の 6 項目）。§4 の「Python か Java」はそのため。生産管理の「Java」もオーナーの見込みによる仮置き
6. `tenant_id` が既存テーブルにあるかを確認していない。無ければ §4.1 の前提が崩れ、移行の作業量が変わる
7. §0 と §1.2 の仮置きは決定ではない
8. 性能・可用性・復旧時間の目標を置いていない。複数 AZ にする以外の設計根拠が無い
9. §9 の「見直す条件」は目安で、数値の基準を決めていない
10. 災害対策（別リージョンへの退避）は扱っていない
11. 「Vercel の使用量課金はトラフィック増で跳ねやすい」（§7）は出典未確認
12. §7 の「830 社・18 万ライセンス」はブループリントの記載値で、互いに噛み合っていない（移行対象かは D-16 で決定。Q-15: 現状サービスの数字 が未決）
13. 既存アプリがいま何の基盤・何の DB で動いているかを見ていない。図は移行後の形で、移行期の部品（包む層・CDC）は描いていない
14. §3 の「いつから」と §5 の段階（PoC 段階・検証段階・本番段階）は案で、合意していない
15. Cognito は 1 つのユーザープールにつなげる企業の ID 基盤の数に上限がある（既定 300、引き上げて 1,000。Amazon Cognito Developer Guide「Quotas」、2026-12-10 確認）。830 社がそれぞれつなぐと既定値を超える。何社が SSO を使うかは未確認
16. EventBridge と SQS がイベントの順序を保つかを確認していない。会計のイベントが順序に依存するなら設計が変わる
17. S3 Object Lock で電子帳簿保存法の保存要件を満たせるかは未確認（Q-04: 法令への対応水準）
18. イベント配信を PostgreSQL だけで済ませる案と比べていない（§5.1 / §9）
19. 取引先 EDI の接続手順、ALB への直接アクセスを塞ぐ方法は未確認
20. スキーマの呼び名を `hub` に揃えた際、ほかの文書に古い呼び名（`mdm` / `ods`）が残っていないかは、`docs/erp` の MD と draw.io の全文検索で確かめただけ
21. 証憑の上げ下ろしをアプリ経由にした場合のファイルサイズの上限を見ていない
22. [Aurora と Glue への反映](architecture/16-aurora-glue.md)の経路は 1 つも動かしていない。ECS の 1 回実行タスクから隔離サブネットの Aurora に届くかも、Actions がタスクの終了を待てるかも試していない
23. RDS Data API が Aurora のどの構成で使えるか、DDL を流せるかを確認していない（公式ページを curl したが本文が取れなかった）
24. Glue の業務文脈を書く API の名前と必要な権限、自動検出が新しい表を取り込むまでの時間（間隔）を確認していない
25. Glue のクローラ（JDBC 接続）で Aurora PostgreSQL を読めるかを確認していない（従来からある機能という理解のみ）
26. `CREATE INDEX CONCURRENTLY` がトランザクションの中で使えないことを原文で確かめていない
27. GitHub Environments の承認者（required reviewers）が、このリポジトリのプランと公開範囲で使えるかを確認していない
28. ② と ④ の境目（[Aurora と Glue への反映](architecture/16-aurora-glue.md) §1）、ロールの分け方（同書 §2）、承認の順番（同書 §4）は案で、合意していない
29. Glue のクローラが作る従来型のテーブルに、業務文脈（フォーム・用語集）を付けられるかを確認していない。付けられなければ N19 のクローラ案は代わりにならない
30. 「Glue の既定のカタログはアカウント × リージョンに 1 つ」（[Aurora と Glue への反映](architecture/16-aurora-glue.md) §3）を同書では原文で確かめていない（[データの意味の管理](architecture/13-data-meaning.md) §5.2 の記述に依っている）
31. システム全体構成（図 E-01）ではハブサービス（MDM）の箱をサービス HUB の列に置き「データはデータ HUB」と書き添えたが、システムアーキテクチャ全体図（図 A-01）・全体イメージ詳細（図 A-20）ではデータ HUB の中に描いている。描き方の違いで矛盾ではないつもりだが、読み手が混同しないかは確かめていない
32. コンテナの土台を Ubuntu としたのはオーナーの「使うと思う」からの仮置き。Fargate で使うイメージの版（LTS のどれか）、サイズ・脆弱性対応の手間と比べた検討はしていない。開発環境の Docker の使い方（Dev Container か Compose か）も未決
33. §5 の AWS サービス一覧の Amazon Bedrock の行は、製品の中の AI の経路（D-11）が決まるまで、Bedrock 経由を採る場合の候補として残している
34. システム全体構成（図 E-01）の製品の箱に足したアイコンは Simple Icons（v16.41.0）と AWS Architecture Icons（2026 年 7 月 31 日の版）で、ロゴの利用条件を各社の規定で確かめていない

<!-- 節の目印 --><a id="ar-04" style="scroll-margin-top:56px"></a>

## AR-04 04 データモデル — データを整理する枠と、ハブと個別アプリの仕分け

文書: [04 データモデル — データを整理する枠と、ハブと個別アプリの仕分け](architecture/04-data.md)

1. 既存アプリがいまどのマスタを、どのコード体系で持っているかを見ていない（Q-29: 既存アプリの中身 / Q-35: 既存 DB の 6 項目）。[エンティティの一覧](architecture/14-entity-list.md) §2 の「正本」と[データの置き場所と管理](architecture/05-data-future.md) §2.5 の「今の持ち主」は To-Be の想定
2. 63 件のエンティティの洗い出しは筆者の整理で、業務一覧（成果物 B-2）や既存アプリの画面と突き合わせていない。抜けがありうる（例: 経費、明細発行、プロジェクト、資産）
3. [エンティティの一覧](architecture/14-entity-list.md) §2 の「使うアプリ」の列は想定。とくに店舗管理は既存アプリの有無も分かっていない（Q-31）
4. データ HUB 方式（Q-02）、MDM に上げる範囲（Q-40）、履歴の持ち方（Q-05）、配信方式（Q-33）は未決で、本書はすべて仮置き
5. §6.2 の MDM の方式の分類はモデルの知識によるもので、出典を取得していない
6. データの置き場所と管理 §2.1 の「同じ DB の中で外部キーを張れる」は、行レベルセキュリティを掛けた表どうしで外部キーの検査がどう振る舞うかを確認していない。別クラスタに分かれた段階（射影した写しに外部キーを張る）での整合の取り方も検討していない
7. データの置き場所と管理 §2.2 の「基準日を強制する方法」は未定
8. データの置き場所と管理 §2.4 の食い違い 3（配信方式の段階 1 ではローカルコピーは要らない）は、DB 自体が止まる場合と、読み取り専用のロールでの接続数を考えていない
9. 取引条件（P11）・単位換算（I8）・在庫の管理ルール（I9）をゴールデンにしたのは、2 つ以上のアプリが同じ値で計算するという想定による。§3.2 で個別にした 7 件の「値が別」「照会するだけ」も想定。どちらも実際の業務で確かめていない
10. 個人情報の扱い（従業員・取引先の担当者・銀行口座）を、法令や社内規程と照らし合わせていない
11. 性能（ハブを全アプリが読むときの負荷）と費用は見積もっていない
12. この頁と[エンティティの一覧](architecture/14-entity-list.md)の 4 つの図（汎化したデータモデル・ゴールデンマスタの共通の型・ゴールデンか個別かの判定・どこで何を管理するか。図 A-04〜A-06・A-15）は筆者の整理で、決まったものではない
13. 製品の括り方の決定（D-09）を「ERP の中のアプリどうしの共有も MDM に含む」と読んだのは本書の解釈で、オーナーに確認していない（§1.1）

<!-- 節の目印 --><a id="ar-05" style="scroll-margin-top:56px"></a>

## AR-05 05 データの置き場所と管理 — サービス HUB・データ HUB の役割と、読み書きの経路

文書: [05 データの置き場所と管理 — サービス HUB・データ HUB の役割と、読み書きの経路](architecture/05-data-future.md)

1. どの製品も動かしていない。[データの意味の管理](architecture/13-data-meaning.md)の内容は記事 2 本と公式ドキュメントの読み取りによる
2. Glue の業務文脈・検索が東京で使えることは、[公式文書の対応する地域の表](https://docs.aws.amazon.com/glue/latest/dg/catalog-supported-regions.html)で 2027-01-01 に確認した。実際に呼んで試してはいない。Aurora のスキーマ情報は東京が対象だがプレビューで、一般提供の時期は確認していない
3. Aurora のテーブルが取り込まれる条件（対象になるクラスタ・エンジンの版）を確認していない。公式ドキュメントは Aurora のユーザーガイドを参照するよう書いているが、読んでいない
4. AWS Entity Resolution が東京で使えるかを確認していない（リージョン一覧のページを取得できなかった）
5. 費用を試算していない（[データの意味の管理](architecture/13-data-meaning.md) §5.3）
6. GitHub と Claude の機能（[データの意味の管理](architecture/13-data-meaning.md) §4.2・§4.3 の △）は、一般的な知識と本リポジトリの運用に基づく。最新の仕様を公式ドキュメントで確かめていない
7. Amazon DataZone / SageMaker のカタログと、Glue の業務文脈の使い分けを確かめていない
8. AWS Context が行レベルセキュリティのテナント境界を守るか、確認していない（[データの意味の管理](architecture/13-data-meaning.md) §5.2）
9. Glue のカタログを多数のテナントに使えないという [データの意味の管理](architecture/13-data-meaning.md) §5.2 の判断は、カタログの権限の仕組みを読まずに置いた想定
10. Glue Data Quality を Aurora のテーブルに直接かけられるかを確認していない
11. 記事 2 は re:Invent のセッションの紹介で、デモの数字はすべて架空（記事に明記）。記事 1 の検証は小さなデータ（顧客 40 件・注文 551 件）での 3 問
12. データ管理の段階（[データの意味の管理](architecture/13-data-meaning.md) §3）の時期は案で、合意していない
13. [データの意味の管理](architecture/13-data-meaning.md)の 3 つの図（データ管理の将来像ほか。図 A-07〜A-09）は筆者の整理で、決まったものではない
14. Glue のフォームで項目の選択肢を固定できるか（型・許容値の制約）を確認していない。[データの意味の管理](architecture/13-data-meaning.md) §2 の「選択肢を固定する」はこれを前提にしている
15. 取引 23 件（[取引の仕分けと項目](architecture/15-transaction-items.md) §4）は、既存アプリ（販売のベータ版・生産の PoC・HCM）の実際の中身と照らしていない（Q-29: 既存アプリの中身）。洗い出しは業務の一般的な流れからの想定
16. 件数・同時実行数（[取引の仕分けと項目](architecture/15-transaction-items.md) §4.2 の頻度）は確かめていない。同期 API の性能の要求は決められない
17. 線 1〜3 の時間（1 秒・数分・当日）は案で、業務側の要求として確かめていない（N20）
18. 案 A・B の費用は試算していない。「大きい見込み」「小さい見込み」は動かすものの数からの推測（事前整理の計画 1-6）
19. 与信・承認・操作の記録が、既存アプリのどこにあるか（または無いか）は確認していない
20. POS の売上（TR-40）を、レジが通信できないときにどう扱うか（あとからまとめて送るか）は考えていない
21. 案 B の入口に何を使うか（API Gateway・ALB・自前）と、その費用は確認していない
22. 折衷案の「切り出す条件」は例で、決めていない
23. [サービス HUB の作り方](architecture/12-service-hub.md) §2 の「有利」の判定は筆者の評価で、観点ごとの重みはオーナーと合わせていない
24. TR-03（在庫の移動）を即時にしたのは、引当できる数に効くと考えたため。出荷のように引当済みの在庫を出すだけなら、分の遅れでもよい可能性がある
25. ハブが止まったときに受注を続けられるか（N25）は、両案とも未解決。[システム構成](architecture/02-system.md) §2 の「本番で先に決める 3 点」の 1 は、同期 API を引当・与信に広げると成り立たなくなる可能性がある
26. 照会 API を複数の品目でまとめて引ける形にすれば N+1 を避けられる、というのは想定で、確かめていない
27. 同期 API の候補に挙げた AWS の機能（API Gateway の HTTP API・ECS Service Connect・内部 ALB・RDS Proxy・Cognito）の仕様と費用は、公式の文書で確かめていない。RDS Proxy の接続の固定と、Cognito のトークンへの属性の入れ方だけは確かめた（2027-01-02。テナント分離の実装の節）（[サービス HUB の作り方](architecture/12-service-hub.md) §4）
28. 「SOE 系」を SoE（System of Engagement）と読んだのは筆者の解釈で、オーナーに確かめていない。データ HUB がシステム構成 §4 の L5（共通データ基盤）に当たるという読みも同じ（§1.0）
29. 引当（TR-02）と与信の消費（TR-13）を「約定」、POS の売上（TR-40）を「金銭」に分けたのは筆者の判断で、別の読み方もある（[取引の仕分けと項目](architecture/15-transaction-items.md) §6.2）
30. データ HUB を「共通ヘッダ + 種類ごとの明細」（[取引の仕分けと項目](architecture/15-transaction-items.md) §6.3 の案 3）で持つと全社の取引を引きやすい、というのは想定で、確かめていない
31. サービス HUB に入れる基準を「直接つなぐと絡まるか」に広げても[取引の仕分けと項目](architecture/15-transaction-items.md) §5 の仕分けが変わらない、というのは見立てで、23 件を新しい基準で 1 件ずつ当て直してはいない（§1.0）
32. [取引の仕分けと項目](architecture/15-transaction-items.md) §6 の汎化した列（ヘッダ・明細の列の組）は、既存アプリ（販売のベータ版・生産の PoC・HCM）のテーブルと照らしていない（Q-29: 既存アプリの中身）
33. §1.0 の 3 区分は区分があることまでがオーナーの想定で、各区分に何を入れるか（とくに操作の記録をデータ HUB だけにしたこと、マスタの写しの扱い）は筆者の案
34. オーナーの「SCM 系の共通項目とトランザクション系の共通項目」の「項目」を、共通の取引（処理）と読んだのは筆者の解釈。カラム（列）の意味だった可能性は確かめていない
35. D-13 の「同期が済んだ時点の値を正とする」と D-14 の「訂正はアプリで行い同期で反映する」は筆者の読みで、オーナーに確かめていない。まだ同期していない値の扱いと突き合わせの手順も決まっていない
36. D-15 の「業務ロジックの結果」がどの粒度か（明細の全項目か、ID・数量・金額だけか）、計算途中のデータ（所要量計算の中間、原価計算の配賦の途中など）を本当に残さないでよいか（監査で計算の根拠を問われたときに、アプリ側で再現できるか）は確かめていない。マスタ（D-13）と操作の記録（TR-73）・伝票の連結（TR-70）は「業務ロジックの結果」ではないが、データ HUB に置くままにしている（筆者の判断）

<!-- 節の目印 --><a id="ar-06" style="scroll-margin-top:56px"></a>

## AR-06 06 AI 駆動開発の将来像 — いまの形と、将来の形

文書: [06 AI 駆動開発の将来像 — いまの形と、将来の形](architecture/06-ai-driven-future.md)

1. **GrowthNow 専用の仕組み（`knowledge/`・`model-gen`・検査 V1〜V8・AWS への反映）は、作っていない。** 汎用版の仕組みを回したのは架空の会社の案件だけで、実在の案件で同じように回るかは確かめていない
2. **Claude Code に知識を渡して、[データモデル](architecture/04-data.md)と同じ水準の仕分けができるかは確かめていない。** 確かめるのが再現テスト（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md) §8）
3. CODEOWNERS とルールセットを本リポジトリで使ったことがない（[インプリメント設計「GitHub」](implementation/03-github.md) §3）。承認の流れが実際に回るかは未確認（お試し案件は main を保護しているが、必要な承認の人数は 0 で、承認のレビューの記録も 0 件）
4. GitHub の機能（CODEOWNERS・ルールセット・Projects・Issue テンプレート）の最新の仕様を、公式の文書で確かめていない
5. 汎用版から案件への同期（D-20）は、お試し案件 1 つで 10 回動いた。ほかの案件・顧客へ配る運用は試していない
6. ベクトル検索（§7.1 の B）を採らない判断は、比べて試した結果ではない
7. 1 件 1 ファイルの台帳で、エンティティが何百件になったときに読みやすいかは確かめていない
8. 検査 V4〜V6 は DDL を読む必要があり、どう作るか（DDL の解析か、台帳からの生成か）は決めていない
9. サンプルデータの作り方（§3.3）は決めていない
10. AI の実行費用は試算していない
11. 業務の担当が YAML を直接直せるかは確かめていない（[データの意味の管理](architecture/13-data-meaning.md) §3.1 と同じ弱点）
12. 図 A-10〜A-12（専用の部品を作る流れ・知識のメタモデル・生成の流れ）と、データモデルの汎化したデータモデル（図 A-04）の描き直しはこちらの整理で、決まったものではない
13. **`in_process`・`same_value`・`identity_needed` の 3 項目で、データモデル §3.2 の判定（同じ値を使うか・書くか・識別が要るか）をすべて表せるかは確かめていない**
14. 生成の段階 G1〜G3 とデータ管理の段階 1〜3 の対応は §6 に書いたが、[データの意味の管理](architecture/13-data-meaning.md)の側には書いていない
15. 生成の流れ（図 A-12）は手順 3（データモデル）と 4（アプリ構成）を 1 回の流れに描いているが、推す案（§7.2、インプリメント設計「知識からデータモデル・アプリ構成を作る」§4 の `arch-gen`）はデータモデルの承認後に別の PR で構成を作る。図は 2 周を 1 周に縮めた簡略で、描き分けるかは決めていない
16. GrowthNow 専用の部品を作る流れ（図 A-10）は 2026-12-31 に描き直し、draw.io の原本からの変換ではなくなった。見た目を確かめたのはブラウザ 1 種類（Chromium）だけで、ほかのブラウザでは確かめていない
17. ③ の DDL 案（`proposals/{案件}/`）を ⑥ の `db/migrations/` へ移す手順（承認後に同じ PR で移すか、別の PR にするか）と、`db/` を知識と同じリポジトリに置くか（N11）は決めていない。GrowthNow の製品のプログラム（API・画面・テスト）を、汎用版の実装のループで作れるかは試していない
18. ブループリント（図 A-10）のアイコンは、GitHub・GitHub Actions・Claude が [Simple Icons](https://simpleicons.org/)（v16.41.0、CC0-1.0）、AWS のサービスが AWS Architecture Icons（2026 年 7 月 31 日の版）。ロゴの商標は各社に帰属する。人のアイコンは自作
19. **K9（過去の受託・SES の業務知識）は、オーナーの指示を書き留めただけ**で、どんな知識がどれだけあるか、契約上使ってよいかは確かめていない（N31）。ブループリント（図 A-10）にも描いていない
20. **[ソフトウェアファクトリーの検討](architecture/10-software-factory.md)は記事の読み取りと筆者の当てはめで、動いているのは汎用版の開発の輪だけだ（2027-01-01）。ほかは作っていない・試していない。** 部品の対応（同書 §2）、タスクの切り方（同書 §4）、段と G の対応（同書 §6）はすべて案
21. 各社の数値（OpenAI の PR 約 1,500 本、Cursor の 35%・40% 超など）は各社の自己申告で、裏を取っていない
22. Osmani の記事が引く Dex Horthy の講演、AI Hero の「Dark factory」の項目、GitHub Copilot Memory の詳細は読んでいない。Matt Pocock の用語集（skills）の原典は読んでいない（Qiita・Zenn の紹介から取った）。AI Coding Dictionary の「Software factory」項目は 2026-12-16 時点の版
23. GitHub が用意するランナーの実行時間の上限と費用（GitHub Docs の「最大 59 分」は Copilot のエージェントを Actions 上で動かす場合の値で、claude-code-action の上限ではない）、claude-code-action を Bedrock 東京で動かす設定は、本リポジトリでは確かめていない（Qiita の記事にある構成）
24. Managed Agents が東京で使えるか、データがどこに置かれるかは確かめていない（N32: ラインを AWS 上などへ移すか）
25. 人へ回す例外の範囲・自動で流す既定（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §5）は案で、どの変更なら安全かを実測していない（N33）
26. cc-sier の数値（Skill 16 本・Case Bank 397 件など）は 2026-12-16 の実測。**Case Bank の評価が作業途中で低く固定される不具合があり**、工場の評価にそのまま使えるかは確かめていない
27. 指標（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §7）のうち、費用・誤合格・漏れた欠陥は記録していない。人の介入とレビュー待ちは数えられるが集計していない
28. 「過去の案件の型」（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §3）をどの項目で持つか、何件あれば見積もりに使えるかは決めていない
29. ソフトウェアファクトリー（図 A-24）は工程 6 つのループを、両端を楕円の弧でつないだトラック型で描き、[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §4 の 12 件のタスクをすべては描いていない（レビュー・ラチェット・障害の調査などは工程の中かループに含めた）。2026-12-31 に描き直し、draw.io の原本からの変換ではなくなった。ロゴは Claude・GitHub・GitHub Actions（Simple Icons）と AWS のサービス（AWS Architecture Icons）。モデルの経路（Bedrock か API か）が未決のため、AI の工程には AWS のアイコンではなく Claude のロゴを付けた。Playwright は名前だけで、ロゴは使っていない（2027-01-01: Playwright にもロゴを付けてある）
30. **ベンダー・論者の 11 本（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §1.2）は、調査の Subagent が curl で全文を読み、引用つきの要点を返したものを筆者が読んだ**。L2 のレビューが原文の抽出テキストと抜き取りで照合したが、筆者は全文を読んでいない（Qiita・Zenn の 3 本は筆者が全文を読んだ。字数は作業記録にある）
31. D-11（Claude Code と Claude に寄せる）は製品の中の AI エージェントについての決定で、**開発のラインのモデルにも Claude を使うことは決めていない**（筆者の当てはめ）
32. ソフトウェアファクトリー（図 A-24）の人の仕事・工程・例外の範囲は、オーナーの方向づけを筆者が図と表にしたもの。誰が担うか（体制）は決めていない
33. 知識ベースを AWS（S3・Glue Data Catalog・Aurora）に置く形は、データ管理の段階 2〜3（[データの意味の管理](architecture/13-data-meaning.md) §3）の延長として描いた。**正本を GitHub から AWS へ移すかは未決**。S3 に何をどの形で置くかは設計していない
34. Playwright で製品の画面を打鍵する仕組みは作っていない。本リポジトリでの Playwright の利用は、文書の図の撮影（capture-visual）だけ
35. AWS のアイコン（S3・Glue・Aurora・ECS・CloudWatch）は、AWS Architecture Icons（2026 年 7 月 31 日の版）の SVG を使った。AWS のアイコンの利用条件そのものは確かめていない
36. N7 は「データ定義の原本を GitHub に置くか」の問いで、過去案件（K9）や開発の仕方（K10）を含む知識ベース全体の正本までは対象にしていない。本書で知識ベース全体の正本を N7 に寄せて書いたのは筆者の案で、N7 の範囲を広げるかは決めていない
37. 打鍵を本番で行うか、本番と同じ形の検証環境で行うかは決めていない。ソフトウェアファクトリー（図 A-24）では段階反映の後に置いたが、反映の前の関門にする形もありうる
38. 工程の間のレビュー・承認を AI に任せる形（作り手と別の AI が観点表で講評し、基準を満たせば承認する）は、cc-sier の L2（別の AI の採点で自動マージ）を広げた案。ERP の設計やコードで、AI の承認がどの程度信頼できるかは測っていない（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §7 の指標で測る想定）
39. 打鍵の結果を人が確認するのを、全体への反映の前に待つ（打鍵だけは人の関門）か、待たずに回して後から差し戻すかは決めていない。ソフトウェアファクトリー（図 A-24）と [2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §2 は待たない案で描いた。インプリメント設計「BDD のループ」の人の受入（マージの前・人が承認するまで止める）は、打鍵とは別の関門として置いた。近い将来に受入を AI の承認へ移すかは台帳の候補 N33 の範囲で、決めていない
40. 実行の記録へ向かう矢印は、ソフトウェアファクトリー（図 A-24）では設計・開発・テスト・リリースからだけ描いた（打鍵・運用・関門の結果も記録に入る想定。線は図が込み合うため省いた）
41. [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §2 の AWS Ops Agent の記述は公式情報（2026-12-18 時点）によるもので、触って確かめていない。東京リージョンでの動き、日本語での調査結果、GrowthNow の構成（ECS・Aurora）での調査の質は未確認
42. AWS Ops Agent が X-Ray・CloudTrail のイベントを調査に使うか、Terraform の状態を直接読むか、承認付きの操作以外の機能（PR へのコメント等）が何を書き込むかは公式情報で見つけていない
43. [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §1.2 の表の awslabs の MCP サーバー（CloudWatch・CloudTrail・Billing and Cost Management）が読み取りだけで使えるかは、各サーバーの設定を読んでいない。AWS MCP Server は read-only mode があることを公式の設定手順で確かめただけで、試していない。本リポジトリの MCP 設定に入っているのは AWS IaC MCP サーバーだけ
44. [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §2 の料金の「1 時間で約 30 ドル」は単価からの計算で、1 回の調査に何秒かかるかは測っていない
45. G1・G2 のデータモデル・構成の流れと知識の置き場所では AWS を使わない。環境（⑥）と運用（⑦）の AWS は検証環境ができたときから使う案で、検証環境をいつ作るかは決まっていない（D-12 の時点で「まだ無い」）
46. 近い将来で「本番環境の操作は人の承認のまま」とした範囲（どの操作を本番環境の操作とみなすか、AWS Ops Agent の承認付きの操作とどう対応させるか）は設計していない（N42）
47. awslabs の MCP サーバーを手元で動かして、東京のリージョンの API を読めるかは試していない（[環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §2 の調べる手段の比較）
48. 生成の段階 G1〜G3 の時期（§6）は案で、合意していない。1/31 の意味の決定（D-10）に合わせて G1 を「事前整理の間」と呼んだのは筆者の読みで、月は事前整理の計画 3-3 が持つ。2 月からの要件定義の前半をどの段階で行うか、G1 に置いたタスク「グリル・要件」（要件の Issue を出す）を要件定義に移すかは決まっていない
49. 将来の形（図 A-38）は案で、作っていない。複数の案件で同じ知識を引けるか、言葉の意味で探して役に立つ知識が出るかは試していない。いまの形との違いを、人の読み手が図だけで読み取れるかも確かめていない
50. お試し案件の main への取り込みは所有者のアカウントで行われているが、1 件ごとに人が中身を見たかは、記録からは分からない。実装の記録 3 本には「人は手元にいない」とあり、起動と仕様の答えを人がどこまでしたかも、記録からは分からない
51. 知識を AWS Glue へ渡す仕組み（図 A-37）は、AWS の公式文書の読み取りで描いた案で、動かしていない。登録と検索の費用、参照リンクの先を読む権限の渡し方、本文を直したときに目録とずれないか、日本語の検索がどこまで当たるかは確かめていない
52. Iceberg の表と Athena の組み合わせが、東京でこの使い方に合うかは確かめていない
53. 汎用版の検査と、検査 V1〜V8 の 1 対 1 の対応は確かめていない

<!-- 節の目印 --><a id="ar-09" style="scroll-margin-top:56px"></a>

## AR-09 09 2 つのブループリントの読み方 — 段階・工程ごとの担当・道具・物と、用語

文書: [09 2 つのブループリントの読み方 — 段階・工程ごとの担当・道具・物と、用語](architecture/09-blueprint-reading.md)

この頁は AI 駆動開発の将来像から分けた。中身の確認事項は、上の「AI 駆動開発の将来像」の節の 1・12・16・17・18・29・32・33・36・37・39・40・45 にある。

1. 冒頭の 1 画面だけで、この頁の目的と引き方が伝わるかを、人の読み手では確かめていない

<!-- 節の目印 --><a id="ar-10" style="scroll-margin-top:56px"></a>

## AR-10 10 ソフトウェアファクトリーの検討 — 近い将来のラインの根拠・部品・例外の線引き

文書: [10 ソフトウェアファクトリーの検討 — 近い将来のラインの根拠・部品・例外の線引き](architecture/10-software-factory.md)

この頁は AI 駆動開発の将来像から分けた。中身の確認事項は、上の「AI 駆動開発の将来像」の節の 20〜31・34・36・38 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. §1.2 の出典の要点は、分けたときに短くした。短くした文を、記事の原文とは突き合わせ直していない

<!-- 節の目印 --><a id="ar-11" style="scroll-margin-top:56px"></a>

## AR-11 11 環境のコード化と、運用保守の AI との協業 — IaC で環境をデータにし、運用を AI と分担する

文書: [11 環境のコード化と、運用保守の AI との協業 — IaC で環境をデータにし、運用を AI と分担する](architecture/11-env-and-operation.md)

この頁は AI 駆動開発の将来像から分けた。中身の確認事項は、上の「AI 駆動開発の将来像」の節の 41〜47 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. AWS の機能・提供リージョン・料金は 2026-12-18 時点の公式情報のままで、分けたときに見直していない
3. AWS Ops Agent の調査の記録が Agent Space を作ったリージョンに保存されることは、出典を控えていない（§2.3）

<!-- 節の目印 --><a id="ar-12" style="scroll-margin-top:56px"></a>

## AR-12 12 サービス HUB の作り方 — 1 つにまとめるか、サービスに分けるかと、同期 API の技術

文書: [12 サービス HUB の作り方 — 1 つにまとめるか、サービスに分けるかと、同期 API の技術](architecture/12-service-hub.md)

この頁はデータの置き場所と管理から分けた。中身の確認事項は、上の「データの置き場所と管理」の節の 18・21〜23・25〜27 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. 図 A-17 のイベントの通り道から Aurora への破線は、何の流れかを書いていない

<!-- 節の目印 --><a id="ar-13" style="scroll-margin-top:56px"></a>

## AR-13 13 データの意味の管理 — 用語・持ち主・使い方を、どこに書き、どの製品で配るか

文書: [13 データの意味の管理 — 用語・持ち主・使い方を、どこに書き、どの製品で配るか](architecture/13-data-meaning.md)

この頁はデータの置き場所と管理から分けた。中身の確認事項は、上の「データの置き場所と管理」の節の 1〜14 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. AWS の機能・提供リージョン・料金は、出典を取得した 2026-12-15 時点のままで、分けたときに見直していない
3. `hub` スキーマの物理設計はまだ無く、§2 のテーブル名は例である

<!-- 節の目印 --><a id="ar-14" style="scroll-margin-top:56px"></a>

## AR-14 14 エンティティの一覧 — 63 のデータの置き場所・区分・決める人を引く

文書: [14 エンティティの一覧 — 63 のデータの置き場所・区分・決める人を引く](architecture/14-entity-list.md)

この頁はデータモデルから分けた。中身の確認事項は、上の「データモデル」の節の 1〜4・9・10・12 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない

<!-- 節の目印 --><a id="ar-15" style="scroll-margin-top:56px"></a>

## AR-15 15 取引の仕分けと項目 — どの取引を共通にするかと、取引テーブルの列のそろえ方

文書: [15 取引の仕分けと項目 — どの取引を共通にするかと、取引テーブルの列のそろえ方](architecture/15-transaction-items.md)

この頁はデータモデルから分けた。中身の確認事項は、上の「データの置き場所と管理」の節の 15〜17・19・20・24・28〜32 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない

<!-- 節の目印 --><a id="ar-16" style="scroll-margin-top:56px"></a>

## AR-16 16 Aurora と Glue への反映 — スキーマと用語の定義を、どの経路と承認の順番で入れるか（素案）

文書: [16 Aurora と Glue への反映 — スキーマと用語の定義を、どの経路と承認の順番で入れるか（素案）](architecture/16-aurora-glue.md)

この頁はインフラ構成から分けた。中身の確認事項は、上の「インフラ構成」の節の 22〜30 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. 移行ツールの候補の表（§2）は、分けたときに文から組み直した。各ツールの公式の文書とは突き合わせ直していない

<!-- 節の目印 --><a id="ar-17" style="scroll-margin-top:56px"></a>

## AR-17 17 DX レベルの判定 — DX 推進指標の 9 問で聞き取り、入口の事業へ振り分ける手順（案）

文書: [17 DX レベルの判定 — DX 推進指標の 9 問で聞き取り、入口の事業へ振り分ける手順（案）](architecture/17-dx-level.md)

この頁はビジネスアーキテクチャから分けた。中身の確認事項は、上の「ビジネスアーキテクチャ」の節の 28〜35・44 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない

<!-- 節の目印 --><a id="ar-18" style="scroll-margin-top:56px"></a>

## AR-18 18 テナント分離の実装 — 他社のデータを見せない・1 社の負荷を広げない・会社が増えても手間を増やさない、をどこで守るか

文書: [18 テナント分離の実装 — 他社のデータを見せない・1 社の負荷を広げない・会社が増えても手間を増やさない、をどこで守るか](architecture/18-tenant-isolation.md)

1. 動かした記録（2027-01-02）: PostgreSQL 17.12 と 16.16（Docker の公式のイメージ）で、T01〜T23・T32・T33 の 25 件が、どれも通った。命令は `python3 run.py <容器の名前> --break`（`tools/erp/tenant-check/`）。T22 の B 社の待ちは、どちらの版も 6 ミリ秒で、別の回では 35 ミリ秒と 46 ミリ秒だった。T24〜T31 の 8 件は未実施。頁の §3.2 の SQL は、書いてある字のまま 17.12 で流した（`page_sql.py`）。手元の小さなデータなので、時間は本番の目安にならない
2. 守りを 1 つずつ外した 29 通りは、2 つの版で同じ試験が落ちた。外した守り → 落ちた試験: 受注の表の RLS を外す → T01・T02・T03・T05・T06・T07・T08・T10・T14・T17・T23／FORCE を外す → T17・T23／FORCE を外し、アプリを所有者にする → T01・T02・T03・T05・T06・T07・T08・T10・T14・T17・T23・T33／アプリのロールに BYPASSRLS を付ける → T01・T02・T03・T04・T05・T06・T07・T08・T09・T10・T13・T14・T15・T19・T23・T33／WITH CHECK を「いつも真」にする → T04・T05・T06・T13・T15・T23／ポリシーの current_setting から true を外す → T06・T07・T23／ポリシーの NULLIF を外す → T07・T23／SET LOCAL の代わりに SET を使う → T07／ビューを管理者（スーパーユーザー）が作り、security_invoker を付けない → T09・T23／履歴の表の RLS を外す → T10・T23／一意制約から `tenant_id` を外す → T11・T23／外部キーから `tenant_id` を外す → T12・T23／ジョブと送信待ちイベントの RLS を外す → T13・T15・T23／ジョブのテナントを、行でなく中身から決める → T14／ジョブを選ぶロールに、業務の表とジョブの全部の列を読ませる → T16・T23／全社共通の表の書き込みを、アプリに渡す → T18・T23／テナントの一覧の RLS を外す → T19・T23／TRUNCATE の権限をアプリに渡す → T20・T23／問い合わせの時間の上限を外す → T21／ジョブを、積んだ順に取る → T22／RLS の無いテナントの表を 1 つ足す → T23／ビューの security_invoker だけを外す（作る人は表の所有者、FORCE は付いたまま） → T23／ビューの security_invoker と、FORCE を外す → T09・T17・T23／`tenant_id` の無い表を 1 つ足す → T23／アプリに、所有者のロールを渡す → T18・T20・T23・T33／TRUNCATE の権限を、全員（PUBLIC）に渡す → T23・T32／別の名前のロールに BYPASSRLS を付ける → T23・T33／アプリのロールの既定に、A 社のテナントを入れる → T06・T07・T23／全社共通の表の書き込みを、全員（PUBLIC）に渡す → T18・T23
3. 汎用版の DDL の生成器（`gen_ddl.py`）の出力と、ひな形の違い（2027-01-02 に 17.12 で確かめた）: テナントの表どうしの外部キーが、合う一意制約が無いというエラーになる／一意制約に `tenant_id` が無い／履歴の表に RLS が付かない／FORCE が無い／テナントが未設定のときはエラーになる／`tenant_id` の型が文字列（36 字）で、ひな形は UUID。汎用版は直していない
4. Aurora のマスターユーザーで、FORCE があっても RLS が効かなかったという記事の報告は、原因も、今の版で起きるかも確かめていない
5. Cognito のトークンを出す直前の Lambda で、どの企業の ID の接続から入ったかを読めるかは、確かめていない
6. Cognito の Essentials と Plus の料金は、取得していない
7. RDS Proxy が接続を固定しないことは公式の文書で確かめただけで、実機と、使う枠組み（ORM など）の SQL では測っていない
8. 1 社を専用の DB へ移す手順は、手元の 2 つの DB で、行き先を切り替える前まで通した（7 つの表の件数と中身の要約が合い、他社の行は 0 件）。得意先 2.1 万件で、書き込みを止めてから確かめ終わるまで約 4.4 秒だった。本番の量での時間と、切り替えた後の戻し方は試していない。書き込みを止める仕組みは無い。`move.sh` は一覧の状態を変えるだけで、そのままアプリのロールから行を足せた。番号の続きを進める段も打っていない
9. Aurora の data groups はプレビューで、触っていない。一般提供の時期・東京リージョン・料金は分からない
10. 会社ごとのレート制限を、どこで数えるかは決めていない。ゲートウェイの台数で割る案は、動かしていない
11. §4 の DB の外の守りと、§5 のレート制限は、どれも動かしていない
12. Redshift の RLS が、Aurora と同じ守りになるかは確かめていない
13. 解約の後に、提供する側が帳簿の書類を持つ義務があるかは確かめていない（国税庁の頁で見たのは、法人の側の保存期間）
14. 参考にした動画は自動字幕の要点経由で、画面の図は見ていない。実務の記事は、書いた人の環境の話で、GrowthNow の構成では確かめていない
15. 冒頭の 1 画面だけで、守る場所・推す形・決まっていないことが伝わるかを、人の読み手では確かめていない
16. CI の検査と T33 は、最初からある管理者だけを除いて、全部のロールを見る。RDS と Aurora では、AWS が置く管理用のロールも除く必要がある見込みだが、確かめていない
17. CI の検査の外部キーは、`tenant_id` の列が入っているかだけを見る。相手の表の `tenant_id` と結んでいるかは見ていない

<!-- 節の目印 --><a id="ai-00" style="scroll-margin-top:56px"></a>

## AI-00 システムインプリメント設計（AI 駆動開発の標準化）

文書: [システムインプリメント設計（AI 駆動開発の標準化）](system-implementation-design.md)

1. §4.2 の受け持ちは、汎用版のリポジトリの部品の名前と説明を読んで当てはめた。1 つずつ動かして確かめてはいない。§7 の順序は見積もりであって実績ではない
2. 社内に既存の開発標準があるかを確認していない（Q-24）。あれば本書と衝突する
3. §4.2 で「決めていない」とした仕組み（L-15・X-04・X-06）に、汎用版の一部の部品が当てはまる可能性は調べていない
4. 必要な仕組み（L-01〜L-21 / X-01〜X-14）の粒度が適切かは未検証。実際に使うと割り直しが要るはず
5. 工数を見積もっていない。§7 の各段階が何日かは不明
6. 当初のサブ設計 7 本（いまは 3 本を足して 10 本）へ分けたときは章を移しただけで、中身は書き換えていない（分割後に内容を見直していない）
7. AI 駆動開発・ソリューション・プロダクトと周辺の 3 つのまとまりに分ける形が、案件が進んで仕組みが増えたときにも保てるかは確かめていない
8. K9（過去の受託・SES の業務知識）を、どの範囲まで Claude Code に読ませてよいかは確かめていない（N31。未決事項台帳には未起票で、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §3.1 に候補として置いた）。どんな知識がどれだけあるかの棚卸しもしていない。§2.3 の「取り込む・取り込まない」は案
9. コンテナの土台の Ubuntu はオーナーの言葉（2026-12-16「使うと思う」）からの仮置き。開発環境は Ubuntu と Docker に決定した（D-21）。本番のイメージの土台は台帳に記録していない（D / Q として起票するかは未判断）。Dev Container か Compose か、Ubuntu のどの版かは決めていない
10. （済み）§4.2 の集計のずれは、集計と判定の列を外したので無くなった（2027-01-01）
11. §2.4 の生成の段階 G1〜G3 と作る順（§7）の対応は筆者の当てはめで、AI 駆動開発の将来像の生成の段階と作る順を突き合わせて決めたものではない

<!-- 節の目印 --><a id="ai-01" style="scroll-margin-top:56px"></a>

## AI-01 インプリメント設計 01 AI 駆動開発の環境（Claude Code）

文書: [インプリメント設計 01 AI 駆動開発の環境（Claude Code）](implementation/01-claude-code.md)

1. 標準化の 12 の単位（図 O-05）の現状は、2026-12-07 前後の実測のままで、数え直していない。標準あり 5: CLAUDE.md（201 行）・rules/（非公式。9 本）・skills/（19 種）・hooks/（26 本）・.mcp.json。一部・基準未定 4: memory（基準未定）・agents/（命名未統一）・settings.json（方針未定）・plugins/（版管理なし）。無し 3: agent-teams・keybindings・statusline 他
2. X-03 ルール体系・X-06 秘密情報管理・X-07 権限設計・X-10 コスト管理は、親（[システムインプリメント設計](system-implementation-design.md)）§3 で必要とした仕組みだが、本書では決めることを書いていない
3. 社内に既存の開発標準があるかを確認していない（Q-24）。あれば本書と衝突する
4. 標準の置き場を汎用版にした（システムインプリメント設計 §4.1）が、decision-cockpit 側の Skill 構成と中身を比べて決めたものではない

<!-- 節の目印 --><a id="ai-02" style="scroll-margin-top:56px"></a>

## AI-02 インプリメント設計 02 知識からデータモデル・アプリ構成を作る

文書: [インプリメント設計 02 知識からデータモデル・アプリ構成を作る](implementation/02-knowledge-generation.md)

1. 本書の部品は、どれも作っていない。Skill・検査・リポジトリの構成はすべて案。土台にする汎用版の仕組みは、架空のお試し案件で動かした
2. Claude Code に知識を渡して、[データモデル](architecture/04-data.md)と同じ水準の仕分けができるかは確かめていない。それを確かめるのが再現テスト（§8）
3. 1 件 1 ファイルの台帳で、エンティティが何百件になったときに読みやすいかは確かめていない
4. 検査 V4〜V6 は DDL を読む必要があり、どう作るか（DDL の解析か、台帳からの生成か）は決めていない
5. 業務の担当が YAML を直接直せるかは確かめていない（[データの意味の管理](architecture/13-data-meaning.md) §3.1 と同じ弱点）
6. `in_process`・`same_value`・`identity_needed` の 3 項目で、データモデル §3.2 の判定（同じ値を使うか・書くか・識別が要るか）をすべて表せるかは確かめていない
7. AI の実行費用は試算していない
8. K9（過去の受託・SES の知識）の取り込み方は書いていない。顧客を特定できない形にする手順（誰が・何を消すか）、契約ごとの可否の確認、`knowledge/past/` を他の知識と同じリポジトリに置いてよいかは、いずれも未決（N31: 読ませてよい範囲）
9. 本リポジトリの Subagent のうち、`data-architect` と `system-architect` は定義がある（`.claude/agents/`）（この頁の表から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="ai-03" style="scroll-margin-top:56px"></a>

## AI-03 インプリメント設計 03 GitHub

文書: [インプリメント設計 03 GitHub](implementation/03-github.md)

1. CODEOWNERS とルールセットを本リポジトリで使ったことがない（§3）。承認の流れが実際に回るかは未確認。使っていないのは、1 人の運用で、承認者を分ける必要がないためである
2. GitHub の機能（CODEOWNERS・ルールセット・Projects・Issue テンプレート）の最新の仕様を、公式の文書で確かめていない
3. §2 の「CI で失敗が成功に偽装された」実例は本リポジトリの workflow のもので、案件リポジトリで同じことが起きるかは確かめていない
4. 顧客や他部署のメンバーが GitHub のアカウントを持てるか（承認者を GitHub 上に置けるか）を確認していない
5. §3 の設定のうち、本リポジトリで使っているのは、Projects（TODO の同期）・ブランチの命名（形は `{組織}/{種別}/{日付}-{概要}`）・Actions の `review`（`claude-code-review.yml`）である。`publish` は一部で、日次ダイジェストと TodoInsights は Actions で HTML を作り、ERP の HTML は手元で生成して commit している。Issue テンプレート・`validate`（手元の L0 で代える）・`sync`・知識の版のタグは使っていない。CODEOWNERS とルールセットは 0 件だった（2026-12-15 に確認。ルールセットは API で見た）

<!-- 節の目印 --><a id="ai-04" style="scroll-margin-top:56px"></a>

## AI-04 インプリメント設計 04 クラウド（AWS / Vercel）

文書: [インプリメント設計 04 クラウド（AWS / Vercel）](implementation/04-cloud.md)

1. §2 の選択基準は一般論。社内の制約・既存契約を確認していない
2. Glue Data Catalog の業務文脈・検索 API が東京リージョンで使えるかを確認していない
3. Actions から Aurora へ DDL を適用する経路と権限の渡し方（[Aurora と Glue への反映](architecture/16-aurora-glue.md) §2 の素案）は、動かしていない
4. Vercel を扱う標準は 1 件も無く、Vercel 側で同じことができるかは調べていない
5. §3 の ⑦ 運用する（AWS Ops Agent）は公式情報（2026-12-18）で機能を確かめただけで、触っていない。GrowthNow の構成（ECS・Aurora）での調査の質と費用は未確認
6. IaC（L-13）とリリース（L-14）の標準の手順は、本リポジトリに無い（2026-12-07 実測）（この頁から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="ai-05" style="scroll-margin-top:56px"></a>

## AI-05 インプリメント設計 05 プロダクトの標準

文書: [インプリメント設計 05 プロダクトの標準](implementation/05-product-standards.md)

1. 8 つの単位で足りるかは確かめていない。概要設計で割り直しが要る可能性がある
2. 「概要設計までに決める」は見込みで、各単位を決めるのに何日かかるかは見積もっていない
3. 共通マスタ DB の中身は[データモデル](architecture/04-data.md)で仕分けたが、スキーマの分け方（`hub` / `integration` / 各アプリ）は例であって決定ではない
4. §1 の 5 つの仕組みと §2 の 8 つの単位の標準は、まだ無い（2026-12-07 実測）
5. 8 つの単位を「1 月に進める作業の対象に入れている」と書いていたが、事前整理の計画にその作業の行は無い（2027-01-01 に本文から外した）

<!-- 節の目印 --><a id="ai-06" style="scroll-margin-top:56px"></a>

## AI-06 インプリメント設計 06 ドキュメント生成

文書: [インプリメント設計 06 ドキュメント生成](implementation/06-docs-generation.md)

§3 は「エージェントチームとハーネス」から移した。中身の確認事項は、下の「エージェントチームとハーネス」の節の 20・41〜43・48・49 にある。

1. Markdown → Word / PowerPoint の変換可否を検証していない
2. 社内フォーマット（表紙・改訂履歴・承認欄）があるかを確認していない
3. 本リポジトリの Excel の成果物は、2026-12-07 の実測で 1 本である。Word・PowerPoint の生成は無い（この頁の表から 2027-01-01 に外した値の控え）
4. §3.1 の決まり（案）は、`docs/erp` の MD の 69 枚（同じ図は 1 回と数えた）の SVG を、2026-12-19 に数えた値に基づく。幅の中央値 1,180（最小 668・最大 1,960）。長方形の数の中央値 19（9 割が 49 以下）。字の大きさは 10.5 がいちばん多く、次が 10・9.5（おおむね 9〜12）。1 行の字数の中央値 9。その後に描き直した図は入っておらず、横幅の案を今の図に合わせるかは決めていない

<!-- 節の目印 --><a id="ai-07" style="scroll-margin-top:56px"></a>

## AI-07 インプリメント設計 07 顧客からの改修受付

文書: [インプリメント設計 07 顧客からの改修受付](implementation/07-change-intake.md)

1. decision-cockpit の card-review はコードを読んだだけで、動作確認していない
2. マルチテナントで同時に複数の顧客が依頼したときの制御は設計していない

<!-- 節の目印 --><a id="ai-08" style="scroll-margin-top:56px"></a>

## AI-08 インプリメント設計 08 エージェントチームとハーネス（要件定義・設計・実装）

文書: [インプリメント設計 08 エージェントチームとハーネス](implementation/08-agent-teams.md)

1. PMBOK ガイド第 8 版の 7 つのパフォーマンス領域の名前と 40 のプロセスの名前・対応は、比較記事（BrainBOK）と Wikipedia で確かめただけで、PMI の原文では確かめていない（PMI の公式ページは自動取得を拒んだ）
2. 非機能要求グレードの大項目（可用性・性能拡張性・運用保守性・移行性・セキュリティ・システム環境とエコロジー）は記憶で書いた。IPA の最新の版と名前は確かめていない
3. 特許庁の設計書関連図は様式案 1 の 1 ページだけを読んだ。ガイドライン本体の設計書の一覧は読んでいない。クラス設計・モジュール構成の設計書の標準は、日本語の公的な資料では見つからなかった
4. Agent Teams・Subagent・hooks の仕様は 2026-12-18 の公式ドキュメントで確かめたが、実際にチームを作って動かしてはいない。とくに「Subagent の定義に書いた hooks がヘッドレスで動かない」ことと、`agent_type` で実装の Subagent を見分けて止める H3 は試していない
5. Agent Teams のトークンの使用量と費用は測っていない。段階ごとに 3〜5 人ずつ立てる分け方（公式の推奨に合わせた案）で、要件定義・設計が 1 セッションに収まるかも試していない
6. Skill 約 20（[インプリメント設計「ハーネスの部品」](implementation/15-harness-parts.md) §4 の表で 24。管理コマンド `new-project`・`sync-projects` と公式の Plugin の `frontend-design` を除く）・Subagent 約 30（マイグレのチームの分を含む）という数は、書いた一覧を数えたもので、1 機能を通して要るかどうかを試していない
7. チケット（Backlog・Jira）・チャット（Slack）の公式の MCP サーバーがあることは確かめた（インプリメント設計「要件定義の入力・問合せ・用語集」 §1）。読み取りの権限だけに絞ったトークンで、要る道具が動くかは試していない
8. 見積もりで過去案件の型（K9）を引くのは、使ってよい範囲（N31）が決まっていないため、いまはできない
9. 仕様のカタログに Glue Data Catalog の業務文脈を使う案は、Glue Data Catalog が仕様の項目の対応を載せるのに向くかを試していない。東京で業務文脈が使えるかも確かめていない（データの置き場所と管理の確認事項と同じ）
10. GitHub が用意するランナーでループを回すときの実行の時間の上限と費用は確かめていない
11. Actions の成果物（artifact）の保存の期間の既定は確かめていない
12. Subagent の定義のどの項目が効くか（[インプリメント設計「ハーネスの部品」](implementation/15-harness-parts.md) §5。Plugin の Subagent で無視される項目、チームメイトで効く項目）は公式ドキュメントの記述で、Plugin で配った Subagent・in-process のチームメイトで試していない。パスで書き込みを止める hooks H12 も作っていない
13. 特許庁の様式案の PDF は User-Agent を付けないと 403 を返す（2026-12-18）。C4 モデルはトップページの概要だけを読んだ
14. 案件ごとに 2 つのリポジトリ（アプリ・インフラ）にする形は、どの案件でも作っていない。GitHub OIDC の信頼の条件でロールをリポジトリごとに絞れることと、アプリとスキーマの反映だけを許すロールの権限の範囲（移行用のタスクの `ecs:RunTask` と、移行用のタスクロールへの `iam:PassRole` に絞れるか）は、AWS と GitHub の公式ドキュメントで確かめていない
15. Projects の自動で載せる workflow の数（Free 1・Pro と Team 5・Enterprise Cloud 20）は 2026-12-19 の GitHub の公式ドキュメントで確かめた。本組織の GitHub のプランは確かめていない
16. マイグレーション（[インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md)）は IPA のセミナー資料（ガイドの解説、39 ページ）を読んで組んだ。ガイドの本体（再構築手法の選択・計画策定・事例）は読んでいない。資料に「現新比較」の語は無く、[インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md) §4 の観点と差の分類は筆者の整理
17. characterization test の出典は Wikipedia と J. B. Rainsberger の記事で、Michael Feathers の原著は読んでいない
18. マイグレのチーム（担当 2 つ・Skill・`tests/golden/` の守り）は、本書の側では作った・回したことを確かめていない。現行のシステムが顧客の環境にしか無い場合に、現行の出力をどう受け取るかも試していない
19. マイグレのチーム（`/mig-team`）の定義を汎用版のリポジトリに置き、案件の種別に応じて `/new-project`・`/sync-projects` で配れるかは確かめていない
20. YAML から HTML と M365（Word・Excel・PowerPoint）を生成する変換は無い（インプリメント設計「ドキュメント生成」はいま Markdown を原本にしている）
21. Atlas の Migration Linting のページ（2026-12-19 取得）は、版の検査（lint）に有償版が要ると書く。機能表の検査の規則の表は、破壊的な変更・後方互換の崩れ・データ次第の変更を無償（Open）としており、無償版で何が動くかは試していない。PostgreSQL のロックの検査は機能表で有償版
22. 生成器（エンティティ定義の YAML → DDL）と `db-migrate` の workflow は作っていない。共通の知識の台帳（K3）の版を固定して差分と合わせる方法、`renamed_from` を道具の注釈に変える方法、RLS のポリシーのひな形、版と `db/data/` の作り直し（main を取り込んだとき）は試していない。Atlas が名前の変更をどう扱うかは確かめていない（sqldef は README に `-- @renamed from=` の注釈がある）
23. 差分を取るのに要る空の PostgreSQL を Actions の中でどう立てるか（Atlas は dev-url と呼ぶ）は試していない。sqldef のオフラインモード（2 つの SQL ファイルを DB なしで比べる）を使えば要らない可能性があるが、試していない。有償版の費用は見積もっていない
24. 単体テスト仕様（[インプリメント設計「設計チーム」](implementation/13-design-team.md) §7）の YAML の形と、詳細の YAML から要るパターンを数える検査は作っていない。設計チームが書く件数と手間は見積もっていない
25. テストの名前に `UT-NNN` を入れて 1 パターン 1 テストを検査する方法は、言語とテストの道具（Q-38）が決まるまで試せない
26. claude.ai の Microsoft 365 のコネクタが Teams の会議の文字起こし・チャットと SharePoint・OneDrive のファイルを読めることは公式ドキュメントで確かめたが、つないで試していない。自社の Claude の契約（Team・Enterprise か）と Microsoft 365 のテナントで、Entra の承認と Teams の文字起こしの設定ができるかは確かめていない。顧客のテナントにある議事録・ファイルを、こちらのアカウントで読めるか（ゲストの権限）も確かめていない
27. Backlog・Atlassian・Slack の MCP は公式のページを読んだだけで、つないでいない。読み取りだけのトークンで動くか、settings.json の deny で書き込みの道具を全部止められるか（道具の名前の一覧）は確かめていない
28. hooks H13 の伏せ字（`updatedToolOutput` で MCP の出力を置き換える）は作っていない。名前を正しく見つけられる割合も測っていない。`updatedToolOutput` で置き換わるのは Claude が見る出力だけで、OpenTelemetry のスパンなどの計測は元の出力を記録する（公式ドキュメント）。置き換えた値を MCP の道具の出力の形に合わせられるか、計測と実行の記録（H11）に元の顧客情報が残らない設定にできるか、同じ人を同じ記号にする対応表をどこに置くかは試していない
29. `GITHUB_TOKEN` で PR のブランチに push したコミットで、ルールセットの必須の検査がどう扱われるか（公式ドキュメントは、別の workflow は起動せず、PR の更新は承認待ちで起動すると書く）は試していない。必須の検査を通す方法（同じ workflow の中で検査を終える・GitHub App のトークンで push する）は決めていない
30. プレビューの環境をインフラのリポジトリで前もって作り、アプリのリポジトリからはサービスの更新だけを行う形（[インプリメント設計「案件のリポジトリと AWS」](implementation/16-project-repo.md) §4 の `e2e`）は、PR を並べて流せるかを含め試していない
31. Anthropic の公式の Plugin の一覧（marketplace.json）に Microsoft 365 の Plugin が無いことは 2026-12-19 に確かめた。今後足される可能性は追っていない。Microsoft の Work IQ MCP の費用と、claude.ai のコネクタとの違いは比べていない
32. hooks H13（`PostToolUse`）が claude.ai のコネクタの道具の出力にも効き、伏せ字にできるかは試していない。コネクタは API キーや長期のトークンでのログインでは読み込まれないため、Actions の中では使えない（公式ドキュメント）。コネクタが Agent Teams のチームメイトのセッションでも使えるかも確かめていない。手元のファイルの経路（Read・`document-skills`・MarkItDown）は H13 を通らないが、RFP は伏せないと決めた（D-19）ため問題にならない。RFP を出す時点の AI 利用の合意の取り方（文面・誰が取るか）は決めていない
33. RFP の読み取りの精度（PDF の表・Excel の結合したセル・画像の中の文字・スキャンした PDF）と、1 項目ずつ `RFP-NNN` に分ける作業を AI がどこまで落とさずにできるかは試していない。`document-skills` と MarkItDown も試していない
34. 問合せの候補を出すプログラム（設計に要る項目の欠け・曖昧な言葉の辞書）と、`spec-check` の要件の検査（RFP の全項目の行き先・未回答の問合せ）は作っていない。要件の種類ごとの設計に要る項目は案で、設計チームと合わせていない
35. タグのルールセットで、要件のタグを `req-release` の workflow だけが打てるようにできるか（タグの作成を限る規則と、例外に GitHub App を指定すること）は、ルールセットがタグに効き例外に GitHub App を指定できることまで公式ドキュメントで確かめ、作成を限る規則の名前と動きは確かめていない。`req-release` は作っていない
36. 用語集（[インプリメント設計「要件定義の入力・問合せ・用語集」](implementation/12-requirements-input.md) §3）のユビキタス言語の説明は Martin Fowler の bliki（curl で取得、1,705 字）だけで確かめた。Evans の原著とドメイン駆動設計のリファレンスは読んでいない
37. `spec-check` の用語の検査（使わない言い方・エンティティ名のずれ・候補のままの用語）は作っておらず、日本語の言い換えをどこまで機械で拾えるかは試していない
38. 業務要件とシステム要件の分け方（[インプリメント設計「要件定義チーム」](implementation/11-requirements-team.md) §5）は、デジタル庁の実践ガイドブック（DS-120。2024-05-31 版で読み、2026-06-12 版で同じ文を確かめた）の該当の Step と、要件定義書標準テンプレートの見出しと、IPA の解説資料（2020）で確かめた。「ユーザのための要件定義ガイド 第 2 版」の本体（498 ページ）と、要件定義書標準テンプレートの本文は読んでいない
39. 業務要件の項目のうち「業務ルール」は筆者の案で、どちらの手引きでも業務要件の項目として確かめていない
40. 業務要件とシステム要件のつながりの検査（[インプリメント設計「要件定義チーム」](implementation/11-requirements-team.md) §5）は作っていない
41. 補足に使う公的な様式（旧「仮の様式」。D-29。[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) §3）はファイル名と、要件定義書標準テンプレートの見出しまでを見た。WBS例・課題管理の書式例・プロジェクト計画書などの中身と、IPA の活用シート（xls）の中身は開いていない
42. デジタル庁の様式に公共データ利用規約（PDL1.0）が当てはまるかは、サイトの利用規約のページで確かめた。ファイルごとに別の利用ルールが書かれていないかは確かめていない
43. 本 PJ の図の実測（[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) §3）は、`docs/erp` の MD の中の SVG を数えたもの（同じ図は図の ID で 1 回にした。最初は二重に数えて 138 枚と書き、独立レビューで 69 枚に直した）。長方形の数には背景・帯の長方形も入り、「箱の数」とは一致しない
44. 汎用版のリポジトリの `/new-project`（GitHub にリポジトリを作る・push・トピック・ラベル）と `/sync-projects`（clone・同期の PR）は、手元の偽のリポジトリでしか回していない（[インプリメント設計「ハーネスの部品」](implementation/15-harness-parts.md) §1・[インプリメント設計「汎用版と試しの結果」](implementation/17-harness-trial.md) §1。D-20）。試しのリポジトリへの同期（2026-12-20〜21）も `/sync-projects` を通していない（試しの PR #2 のブランチへの直接のコミットで、試しのリポジトリに `.harness/lock.yaml` が無い）
45. 汎用版の Actions のうち、`build-loop`・`poc-deploy`・`infra-plan`・`infra-apply` は一度も動かしていない（[インプリメント設計「案件のリポジトリと AWS」](implementation/16-project-repo.md) §4 の `build-loop`・`poc-deploy`・インフラの workflow）
46. インフラのリポジトリの Terraform は手元に無く、`fmt`・`validate` を回していない。プロバイダの版と、Neon の公式のプロバイダがあるかも確かめていない（[インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md) §6・[インプリメント設計「汎用版と試しの結果」](implementation/17-harness-trial.md) §1。N41）
47. Agent Teams でチームメイトとして動かしたとき、hooks の入力に `agent_type` が入るかは確かめていない（試しはヘッドレスの Subagent で回した。[インプリメント設計「ハーネスの部品」](implementation/15-harness-parts.md) §6）
48. 生成した Word の文書を実際の Word で開いて見ていない（python-docx で読み戻すところまで。[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) §3）
49. 文書の様式（汎用版の `docs/documents.yaml`）と、IPA・デジタル庁の原典の章立ての照合をしていない（[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) §3・[インプリメント設計「汎用版と試しの結果」](implementation/17-harness-trial.md) §1）
50. [インプリメント設計「汎用版と試しの結果」](implementation/17-harness-trial.md) §1 の「試しで分かったこと」の直し（汎用版 0.2.0。PR #1 で入れた）について、直した後に要件定義チームを回し直して効いたかは確かめていない
51. [インプリメント設計「汎用版と試しの結果」](implementation/17-harness-trial.md) §1 の費用 41.97 USD を 1 回目と再開の累計と読んだのは、試しのセッションの記録の `cost-state` の 2 行（開始の時刻が同じで、経過が足し上がっている）からの読みで、`--resume` で費用を足し上げる仕様は公式のドキュメントで確かめていない。レビューの採点と費用はリポジトリに無く、手元のセッションの記録にしか残っていない（2027-01-01: 費用の値は本文から外した。1 回目の終わりでは 26.64 USD だった）
52. D-21 で、オーナーの言葉（AWS も含めて「自立でデプロイまで」）に対し、汎用版 0.2.0 が AWS を plan で止めたことを、オーナーに確かめていない（N54）。PoC も、承認の環境は置かないが PR のマージ（人）と `poc-deploy` の起動（人）を通るため、言葉どおりの「自立」ではない。これもオーナーに確かめていない
53. 2026-12-22 の決定（別のチーム・種別の確定・データ移行の印・担当 2 つ）の汎用版への実装と、実際の RFP での種別の判定は確かめていない。汎用版の定義は要点と図だけを [インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md)に写し、突き合わせは [インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md)の範囲に限る
54. 要件定義の移行計画の担当（`migration-planner`）と PJ 管理チームは、[インプリメント設計「要件定義チーム」](implementation/11-requirements-team.md) §2 の担当の一覧・[インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)の「全体の見取り図」（図 A-26）・ハーネスの部品（図 A-32）に足していない
55. [インプリメント設計「マイグレーションのチーム」](implementation/14-migration-team.md) §4 の観点の受け持ち（データの照合・現新比較・移行リハーサル）は決定の範囲の分け方から割り当てた。「時間」の受け持ちは決定に無く、案
56. マイグレの担当のモデル（実作業は既定）、hooks H3 で止める担当、現新比較方針書と非互換の一覧の置き場所と守り方は、本書の案で確かめていない。「許容」「意図」の列だけを書き換えられなくする仕組みを hooks で作れるかも試していない
57. 20・22・24・28・34・37・40 の「作っていない」は、書いた時点の様子である。その後に汎用版へ入った物があり、1 件ずつの突き合わせはしていない（2027-01-01）。いまの中身は、汎用版のリポジトリの文書が受け持つ
58. 実装と運用の担当のうち、本リポジトリの定義を直して使えると見ていた物: `test-writer` は `test-engineer`、`implementer` は `backend-developer`・`frontend-developer`、レビューは `lead-developer` の一部、`release-engineer` は `ci-cd-engineer`・`cloud-engineer`、`ops-analyst` は `sre-engineer`。`build-loop`・`env-engineer`・`evidence-reporter` に当たる物は無い（この頁の表から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="ai-09" style="scroll-margin-top:56px"></a>

## AI-09 インプリメント設計 09 BDD のループ（AI 用の設計書から E2E とエビデンスまで）

文書: [インプリメント設計 09 BDD のループ](implementation/09-bdd-loop.md)

1. playwright-bdd と Cucumber.js は npm の登録情報（版・ライセンス・説明）を見ただけで、動かしていない。日本語の Gherkin（`# language: ja`）が playwright-bdd で動くかは試していない
2. Zenn の記事は連載の第 1 回だけを読んだ（第 2 回の道具の解説は読んでいない）
3. やり直しの上限 5 周に根拠は無い。周回の数・時間・費用は測っていない
4. AI のエージェントがテストを書き換える近道を取る事例は、ベンダーの記事（aq.dev）の記述で、元の調査（ImpossibleBench など）は読んでいない
5. Claude Code の公式ドキュメントが「テストを書くセッションと実装のセッションを分ける」と勧めているという二次情報は、公式のベストプラクティスの原文では見つからなかった。本書はこの主張に頼っていない
6. §3.3 の与信の例は架空で、GrowthNow の要件ではない。与信の残りの計算式（消費税を含めるか）も決めていない
7. E2E のテストデータの作り方（本物の顧客のデータを使わない方法）は設計していない
8. 単体テスト・API のテストの道具は、製品の言語が決まっていないため決めていない
9. ヘッドレスの JSON の出力に費用が入ることは公式ドキュメントで確かめたが、Actions（claude-code-action）から周回ごとに取り出す方法は試していない
10. ループ（§4.1 の 8 段）は作っていない・回していない。hooks H3・H6、`spec-check`、エビデンスのまとめ方もすべて案で、動かしていない（2027-01-01: 汎用版に入った部品があるが、本書の案のとおりに回るかは確かめていない）
11. §4.6 のマイグレーションの段の違いは案で、現新比較をループの中で回したことは無い。golden master を取る入力の選び方（業務の期間と境界）で足りるかも確かめていない
12. [インプリメント設計「BDD のループ」](implementation/09-bdd-loop.md) §8 の G2・G3 は、実装のループを Actions で回す段と並行して回す段である。[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §6 の G2・G3 は、`model-gen` などの生成を作る段である。同じ名前で中身が違い、合わせるか名前を分けるかは決めていない（2027-01-01）（2027-01-01: 名前を分けた。G1〜G3 は生成の段階だけを指し、実装のループは「Actions で回す段」「並行して回す段」と呼ぶ。通しの試しを G1 と分けた D-23 と同じ分け方である。残るのは、Actions で回す段を生成の段階のどこに置くかで、決めていない。[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) は、実装のタスク〈§4〉と Issue のラベルで回る段〈§6〉を G3 に置くが、同じ §4 の `model-gen` は、Issue のラベルで始まるものの G2 である。一方、BDD のループ §6.4 はこの段を「直近」と呼び、[2 つのブループリントの読み方](architecture/09-blueprint-reading.md) の「直近」は G1〜G2 を指すので、合っていない。並行して回す段を G3 とする対応は筆者の当てはめである）

<!-- 節の目印 --><a id="ai-10" style="scroll-margin-top:56px"></a>

## AI-10 インプリメント設計 10 ハーネスの知見集（汎用版と試しの案件で分かったこと）

文書: [インプリメント設計 10 ハーネスの知見集](implementation/10-harness-lessons.md)

1. GrowthNow の案件のリポジトリを非公開で作り、GitHub Pages の閲覧を社内に限れるかは確かめていない（§3.1）
2. 取り込んだ原文を Git に残す決め（汎用版 0.4.0）は、汎用版の取り込みの Skill の注記と担当の判断の記録で読んだ。オーナーの確認の原文は読んでいない（§3.2）
3. 設計チーム・実装チームは試しの案件でまだ回していない。基本設計・詳細設計の知見は、オーナーの指摘と生成物から書いた（§2・§3.7）（2027-01-01: 設計チームは 2026-12-21 に試しの案件で回した。出た指摘は、汎用版の[後でやること](https://sas-sasao.github.io/growthnow-harness/backlog.html)の 2 章にある）
4. 試しの案件の値はすべて架空である。件数・時間・レビューの点（§3.6）は架空の案件での実測で、GrowthNow の規模で同じになるかは分からない
5. §4 の 4-2（報告を信じない）と統合の担当の運営の記録は、件数や個々の件を記録していない
6. 汎用版 0.4.1 の作業中の知見（データ設計の標準・テストの抜けの点検・方式の既定・検査の記号のぶつかり）は main に入っていない。統合で中身が変わることがある（2027-01-01: どれも 0.4.1 に入った）
7. 本物の PowerPoint で、汎用版 0.4.0 の改行（文節で固定）が行の途中でもう一度折れていないかは確かめていない
8. §5 の案（CLAUDE.md・`.claude/rules/`・台帳 D-17・インプリメント設計「ドキュメント生成」 §3・インプリメント設計「ドキュメント生成」 §2）は、どれも入れていない。入れたときにほかの文書と食い違わないかは見ていない

<!-- 節の目印 --><a id="ai-11" style="scroll-margin-top:56px"></a>

## AI-11 インプリメント設計 11 要件定義チーム

文書: [インプリメント設計 11 要件定義チーム](implementation/11-requirements-team.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 1・2・5・8・38〜40・54 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない
2. 担当のうち、本リポジトリの物を直して使えると見ていた物: リードは `/company` の秘書、`scope-analyst` は `project-manager` の一部、`system-architect` は同じ名前の定義、`pm-planner` は `project-manager`、`req-reviewer` は `/company-erp` の L2。`req-elicitor`・`stakeholder-analyst`・`biz-analyst`・`fr-analyst`・`nfr-analyst`・`risk-manager`・`estimator` に当たる物は無い（この頁の表から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="ai-12" style="scroll-margin-top:56px"></a>

## AI-12 インプリメント設計 12 要件定義の入力・問合せ・用語集

文書: [インプリメント設計 12 要件定義の入力・問合せ・用語集](implementation/12-requirements-input.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 7・26〜28・31〜37 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない

<!-- 節の目印 --><a id="ai-13" style="scroll-margin-top:56px"></a>

## AI-13 インプリメント設計 13 設計チーム

文書: [インプリメント設計 13 設計チーム](implementation/13-design-team.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 3・5・13・20〜25・29 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない
2. 担当のうち、本リポジトリの物を直して使えると見ていた物: `ux-designer` は `frontend-developer` の一部、`data-architect`・`system-architect` は同じ名前の定義、`test-designer` は `qa-lead`、`design-reviewer` は `/company-erp` の L2。リード・`function-designer`・`interface-designer`・`module-designer`・`spec-writer`・`spec-challenger` に当たる物は無い（この頁の表から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="ai-14" style="scroll-margin-top:56px"></a>

## AI-14 インプリメント設計 14 マイグレーションのチーム

文書: [インプリメント設計 14 マイグレーションのチーム](implementation/14-migration-team.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 16〜19・53・55・56 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない

<!-- 節の目印 --><a id="ai-15" style="scroll-margin-top:56px"></a>

## AI-15 インプリメント設計 15 ハーネスの部品

文書: [インプリメント設計 15 ハーネスの部品](implementation/15-harness-parts.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 4・6・12・31・32・44・47・54 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない

<!-- 節の目印 --><a id="ai-16" style="scroll-margin-top:56px"></a>

## AI-16 インプリメント設計 16 案件のリポジトリと AWS

文書: [インプリメント設計 16 案件のリポジトリと AWS](implementation/16-project-repo.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 9〜11・14・15・30・45 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない
2. GitHub OIDC は、本リポジトリでは使っていない（この頁の表から 2027-01-01 に外した値の控え）
3. 環境の分け方を、preview・staging・prod にするか、汎用版のひな形の `envs/poc/`・`envs/aws/` に揃えるかは決めていない（§5。台帳には未記載）

<!-- 節の目印 --><a id="ai-17" style="scroll-margin-top:56px"></a>

## AI-17 インプリメント設計 17 汎用版と試しの結果

文書: [インプリメント設計 17 汎用版と試しの結果](implementation/17-harness-trial.md)

この頁は「エージェントチームとハーネス」から分けた。中身の確認事項は、上の「エージェントチームとハーネス」の節の 44〜46・49〜52 にある。

1. 節の単位で分けて書き直した頁を、人の読み手では確かめていない
2. 試しで出した物の件数（2026-12-21 に、試しのリポジトリのコミット `e273099` の YAML を数えた）: RFP 項目 80、要望 40、業務要件 24、業務フロー 9、機能要件 44、非機能要件 44、構成 25、問合せ 101（回答が無く要件か設計を止める物は 78。1 回目の終わりのコミット `ca93e37` では 92）、未決 18、用語の候補 41、WBS 69 行、見積もり 59 行。再開の起動では、実際は 92 件の問合せを 52 件と表示した。最後の採点は 2026-12-19 18:27。2026-12-21 に、同じコミットの中身で `tools/spec_check.py --release req` を回し直し、同じ数（R6 78・T2 27）を得た（この頁の表から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="lb-00" style="scroll-margin-top:56px"></a>

## LB-00 ERP 入門 — 学習ロードマップ

文書: [ERP 入門 — 学習ロードマップ](basics/00-curriculum.md)

1. 第 2 部以降の本数・順序は見積もりで、確定していない
2. 各トピックの想定読了時間を測っていない
3. 読み手（業務側 / エンジニア側）の既存知識レベルを確認していない。「初学者向け」の水準が実際の読み手に合っているかは未検証
4. 既存の社内 ERP 教育資料があるかを確認していない（あれば重複する）
5. 既存の販売管理・生産管理アプリの中身を見ていない（Q-29）。第 2・3 部は一般論になる可能性が高く、既存アプリに即した内容にはできていない
6. 購買・在庫を対象に含めるかが未確認（Q-31）。含むなら第 2 部が増える
7. 第 1 部で 12/19 の未決（Q-02〜Q-05）を判断できる水準に達しているかは未検証
8. 第 3 部の「生産管理の業務」「生産管理システムに必要な機能」は概論、「生産管理の業務フロー」はモデルケースの流れ、「生産管理の用語集」は用語集で、部品表・所要量計算・原価計算を 1 本ずつ深掘りしたものではない。想定本数（5〜6）に対して何本を足すかは決めていない
9. 番号を部ごとに 10 番台で区切る付け方で、第 2 部（20 番台）はまだ 1 本も無い。第 4・5 部の頁もまだ無い
10. 第 1・3・6 部の頁は、どれも作成中だった（頁の一覧から 2027-01-01 に外した値の控え）

<!-- 節の目印 --><a id="lb-01" style="scroll-margin-top:56px"></a>

## LB-01 01 — ERP とは何か

文書: [01 — ERP とは何か](basics/01-erp-toha.md)

1. 各モジュールの成熟度（HCM ほぼ完成 / 販売管理ベータ / 生産管理 PoC / 連携は全て未実装）は分かったが、次は未確認（Q-29 / Q-30 / Q-31 / Q-35）: ①既存コードの中身（スキーマ・規模・データ構造）、②統合するのか連携するのか（Q-37）、③店舗管理に既存アプリがあるか。購買・在庫も対象かどうか分かっていない
2. ERP 一般論の記述を一次情報と突き合わせていない。モジュール分類や略称（FI/SD/MM）は製品（SAP 等）によって異なり、代表的な呼び方を挙げたにすぎない
3. §3.2「AI で速く作るが効きにくい」は実測ではなく判断。本案件での計測はしていない
4. §4.3 の、新規開発と既存アプリのブラッシュアップで要件定義の量が倍近く変わるという見立ては、試算していない
5. GrowthNow が D365 以外のどの製品と比較されるかを確認していない

<!-- 節の目印 --><a id="lb-02" style="scroll-margin-top:56px"></a>

## LB-02 02 — 会計の基本

文書: [02 — 会計の基本](basics/02-kaikei.md)

1. 会計の一般論を一次情報と突き合わせていない。企業会計原則や会社法・法人税法の条文に当たっておらず、実務上の細部（端数処理の法定ルール等）は確認していない
2. 日本基準（JGAAP）と IFRS のどちらを前提にするかが未確定。日本の実務を念頭に書いているが、GrowthNow の対象顧客がどちらを使うかは確認していない
3. §3.4 の端数処理について、法定の方法があるかを確認していない
4. 原価計算・固定資産・税効果会計には触れていない。会計モジュールとしては不足している
5. GrowthNow の会計モジュールが現状どこまで実装されているかを確認していない。「これから作る」前提で書いている

<!-- 節の目印 --><a id="lb-03" style="scroll-margin-top:56px"></a>

## LB-03 03 — マスタと履歴

文書: [03 — マスタと履歴](basics/03-master-rireki.md)

1. バイテンポラルの記述を一次情報と突き合わせていない。SQL:2011 の時制テーブル仕様や文献には当たっておらず、用語の使い方が標準と一致しているかは未確認
2. GrowthNow で実際にどの粒度の履歴が要るかは未確認。§4.1 は「有効期間つきでは足りない場面がある」と述べたにすぎず、遡及訂正が実務でどの程度起きるかを測っていない
3. バイテンポラルの実装コスト・性能影響を見積もっていない
4. 既存の現行システム（AX マイグレーション対象）が履歴をどう持っているかを確認していない。移行時の変換可否に直結する
5. §3.2 の SQL は半開区間を前提にした例示で、実際の方式は決まっていない

<!-- 節の目印 --><a id="lb-04" style="scroll-margin-top:56px"></a>

## LB-04 04 — インボイス制度と電子帳簿保存法

文書: [04 — インボイス制度と電子帳簿保存法](basics/04-invoice-denchoho.md)

1. 保存要件の具体（検索要件・訂正削除履歴・タイムスタンプ等）を確認していない。取得したのは概要ページで、詳細は法令・取扱通達・一問一答（Q&A）に当たる必要がある
2. 「優良な電子帳簿」の具体要件を確認していない（§4.1 の水準表は枠組みのみ）
3. 保存期間（何年保存する必要があるか）を確認していない
4. §3.2 の「交付した写しは再生成では不可の可能性」は推測。原本保存が必要か、同一内容を再生成できれば足りるかは確認していない
5. 税率の現行値（10% / 8%）以外の区分があるかを確認していない
6. Peppol / JP PINT（電子インボイスの標準フォーマット）には触れていない。外部 IF の B2 に挙げたが、本資料では扱っていない
7. 税務の専門家のレビューを受けていない。要件定義に使う前に確認が要る

<!-- 節の目印 --><a id="lb-05" style="scroll-margin-top:56px"></a>

## LB-05 05 — 全データ保有とマルチテナント

文書: [05 — 全データ保有とマルチテナント](basics/05-data-tenant.md)

1. 「全データを保有」が §4.2 の (a) 顧客ごとの全業務データか (b) 全顧客を横断したデータかを確認していない。契約・設計の両方に関わる分岐だが、ブループリントの文言からは判別できなかった
2. 3 方式の定義は AWS の SaaS Lens で確かめた（2027-01-02）。§3.1 の分離・コスト・一斉更新の評価は、この頁の整理で、測っていない
3. @8,000 円で運用コストが賄えるかを試算していない。§2.3 は「成立しない可能性がある」と述べたにすぎない
4. GrowthNow の現行実装がどの方式かを確認していない。既にコードがある場合、選択の自由度はすでに狭まっている可能性がある
5. §3.2 の RLS は、手元の PostgreSQL では試した（上の「テナント分離の実装」の節の 1・2）。RDS と Aurora では試していない
6. 顧客データの横断利用について、契約・個人情報保護の観点を検討していない

<!-- 節の目印 --><a id="lb-06" style="scroll-margin-top:56px"></a>

## LB-06 06 — 世の中の ERP と GrowthNow の差別化

文書: [06 — 世の中の ERP と GrowthNow の差別化](basics/06-erp-landscape.md)

1. GEN と GrowthNow の関係（競合なのか、参考にしている製品なのか、連携先なのか）を確認していない。本資料は競合として扱っている
2. ブループリントの D365 @20,000 円と公式価格（¥11,994 / ¥16,491）の差を確認していない。税込み・パートナー経由・旧価格のいずれかと思われるが、根拠がない
3. GEN の月額 23,500 円が、ユーザー単価か総額の下限かを確認していない。そのため図にプロットしていない。@8,000 円との比較は人数を置かないと成立しない
4. SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone の価格を確認していない。そのため §4.2 の図にはプロットしていない（推測で点を置かない方針）
5. GEN の機能は公式サイトの記述を読んだだけで、実物を触っていない。§4.1 の「実装済み」判定は公式の謳い文句を根拠にしている
6. GEN が AI による改修生成を持っているかを確認できていない（公式サイトに記載が見当たらない）
7. GEN 以外の製品の機能比較をしていない。§2 の特徴はモデルの知識に基づく一般論
8. §4.6 の「既存 830 社を軸にすべき」は本資料の判断であって、決定ではない。事業戦略はオーナー・企画側が決める（2027-01-01: 企画書で前に出す強みは、830 社・価格・勤怠と給与の 3 つに決まった〈D-25〉。§4.6 で本資料の判断なのは、競合との比較と、差の大きさの読みである）
9. 既存顧客 830 社・18 万 Lic が何のサービスの顧客かを確認していない（Q-15）。GrowthNow へ移行できる顧客なのかは不明
10. 既存の販売管理・生産管理アプリが、GEN と機能で対抗できるかを確認していない（Q-29）。§4.6-1 が資産になるかはここで決まる
11. 機能カバー範囲の比較（図 Y-04）の「?」は確認していないという意味で、無いという意味ではない。GEN は公式サイト 2 ページ、GrowthNow はブループリントと想定しか根拠がない
12. D365 BC に勤怠・給与が無いという判断は、「公式の業務領域一覧に無い」ことを根拠にしている。サードパーティのアドオンや日本向けローカライズで提供されている可能性は確認していない
13. 競合が GrowthNow をどう評価するかは分からない。本資料は自社側から見た整理

<!-- 節の目印 --><a id="lb-30" style="scroll-margin-top:56px"></a>

## LB-30 30 — 生産管理の業務

文書: [30 — 生産管理の業務](basics/30-seisan-gyomu.md)

1. JIS Z 8141 は 2001 年版を転載サイト経由で読んだ。現行の 2022 年版との差、原本（日本規格協会）との照合は未確認
2. 顧客の工場を見ていない。§2.7 の困りごとは一般論で、GrowthNow の顧客が実際に何に困っているかは未確認
3. 既存の生産管理アプリ（PoC）の中身を見ていない（Q-29）。どの生産形態を想定して作られているかも不明
4. 既存 830 社の業種・生産形態の内訳（製造業が何社か）は未確認（§4.2）
5. §2.3 の表の「管理の中心」「困りごと」、§2.4 の方式比較の長所・短所は一次情報で裏を取っていない
6. 取適法は条文だけを読んだ。公正取引委員会規則（明示事項の細目・記録の保存期間）と運用基準は未読。公正取引委員会の解説ページは取得できなかった（403）
7. 取適法が GrowthNow の顧客にどの程度かかるか（発注側か受注側か、規模の基準に当たるか）は未確認
8. §4.2 の問い 2 件は起票していない。決める人と期限は案で、関係者と合意していない
9. プロセス型（化学・食品など）は概要だけ。ロットごとの品質・有効期限・配合の管理は扱っていない

<!-- 節の目印 --><a id="lb-31" style="scroll-margin-top:56px"></a>

## LB-31 31 — 生産管理システムに必要な機能

文書: [31 — 生産管理システムに必要な機能](basics/31-seisan-kinou.md)

1. 既存の生産管理アプリ（PoC）がどの機能を持っているかを見ていない（Q-29）。§2.2 の 14 機能のうち何があるか不明
2. JIS Z 8141 は 2001 年版を転載サイト経由で読んだ。現行の 2022 年版との差、原本との照合は未確認
3. 製品の例が Microsoft の 2 製品に偏っている。SAP・国産の統合型（mcframe 等）の機能構成は取得していない。§3.4 の状態は 1 製品の例
4. §2.3 の「生産形態で要る機能」はこちらの整理で、ベンダー資料で確かめたのは 2 点だけ。実際の顧客に当てて検証していない
5. §2.4 の「作る順」は一般的な考え方で、GrowthNow の開発順として合意したものではない
6. §4.2（労務費を給与の実績から出す）は仮説。勤怠が指図単位の時間を持てるか、権限の設計ができるか、他社が同じことをしていないかは未確認
7. §4.5 の計算負荷は試算していない（品目数・階層の深さ・顧客数が不明）
8. 取適法は条文だけを読んだ。明示事項の細目と保存期間を定める公正取引委員会規則は未読。§3.6 の項目は条文から引いた範囲に限られる
9. ISA-95 は規格本文（有償）を読んでいない。紹介ページの記述による
10. 原価計算の制度上の基準（原価計算基準）と突き合わせていない。§3.8 は製品ドキュメントと一般的な知識による。費目の呼び名（労務費・加工費・間接費）も照合していない
11. GEN の機能は公式ページの記載で、動かして確かめていない。§4.1 の表は記載の抜き書きで、全機能ではない
12. かんばん方式（後工程引取り）・需要予測の手法・スケジューラの計算方式は扱っていない
13. §4.8 の問い 3 件は起票していない。決める人と期限は案で、関係者と合意していない
14. 製造指図の状態を、前へ戻せるか・飛ばせるかは調べていない（§3.4）

<!-- 節の目印 --><a id="lb-32" style="scroll-margin-top:56px"></a>

## LB-32 32 — 生産管理の業務フロー（だれが・いつ・何を）

文書: [32 — 生産管理の業務フロー（だれが・いつ・何を）](basics/32-seisan-flow.md)

1. 業務の流れそのものに一次情報の裏付けがない。26 工程の区切り方・担当・周期は一般的な知識から組み立てたモデルケースで、特定の会社や文献で確かめていない
2. 顧客の実際の業務を見ていない。部門の分かれ方、兼務の実態、周期（所要量計算を週次で回しているか等）は未確認
3. 既存の生産管理アプリ（PoC）の画面の流れを見ていない（Q-29）。26 工程のうちどれが既に画面になっているか不明
4. 立場が 9 つで足りるかは不明。設計・生産技術・物流・外注管理を別の立場にする会社もある。図には設計が入っていない（§2.6 に 1 行あるだけ）
5. 工程 22（売上の計上と請求）を経理の仕事にしたのは仮の置き方で、営業の事務が担う会社も多い。販売管理の入門（第 2 部）を書くときに見直す
6. §3.2 の「兼ねてはいけない組み合わせ」は例を 1 つ挙げただけで、内部統制の基準と突き合わせていない
7. §4.2 の「3 か所が人の手で繋がれている」は想定で、確認していない（ビジネスアーキテクチャの確認事項と同じ）
8. 成果物 B-3 に生産のシナリオを足すかは決めていない。提案として書いただけで、成果物一覧は変更していない
9. 見込生産・個別受注設計・プロセス型の流れは図にしていない（§4.5 の表だけ）
10. §4.2 のモジュールへの割り振りと、§2.4 の「機能」列の対応付けは本書の整理で、GrowthNow の既存モジュールの範囲と照らし合わせていない
11. 検査と入庫の順序（17 検査 → 18 入庫）は本書の想定。Dynamics 365 では完了報告で在庫が増え、品質検査はそのあとに行う流れも取れる。どちらにするかは製品の設計で決まる

<!-- 節の目印 --><a id="lb-33" style="scroll-margin-top:56px"></a>

## LB-33 33 — 生産管理の用語集

文書: [33 — 生産管理の用語集](basics/33-seisan-yogo.md)

1. 159 語のうち 60 語は外部の一次情報で確かめていない（印「—」）。原価の言葉（§2.8）と品質の言葉（§2.7）はほぼすべてがこれに当たる（2027-01-01: 「ペギング」を JIS の転載で確かめ、59 語になった）
2. 印「J」の語も、説明は JIS の定義文そのものではなく初学者向けの言い換え。言い換えで意味がずれていないかを第三者が確かめていない。J・D・I の印の語に添えた、使い方の注意とデータとしての説明も、一次情報で確かめていない
3. JIS は 2001 年版（旧版）を転載サイトで読んだ。現行の 2022 年版での語の追加・削除・定義の変更は未確認。転載は表の列が崩れており、見出し語と定義文の対応を読み違えている可能性が残る
4. 印「D」は Dynamics 365 という 1 つの製品の用語で、ほかの製品でも同じ意味とは限らない
5. 原価計算基準、JIS Q 9000（品質の用語）は読んでいない。「加工費」「仕損」「不適合」「手直し」の説明はこれらの原文と照らし合わせていない
6. 既存の生産管理アプリ（PoC）の画面が使っている言葉を見ていない（Q-29）。§4.1 の呼び名のうちどれが GrowthNow の言葉かは不明
7. §4.3 の「意味が割れうる点」は想定で、既存モジュールの項目定義を確認していない
8. 机の例は説明のために作ったもので、実在の製品や工程ではない。数字（5 分、90% など）に根拠は無い
9. 載せる語の選び方はこちらの判断。保全（設備の手入れ）、安全、物流、設計変更の言葉は載せていない

<!-- 節の目印 --><a id="lb-60" style="scroll-margin-top:56px"></a>

## LB-60 60 — メタデータハブ入門（AWS Glue Data Catalog・re:Invent 2026 ANT313 を読む）

文書: [60 — メタデータハブ入門（AWS Glue Data Catalog・re:Invent 2026 ANT313 を読む）](basics/60-metadata-hub.md)

1. AWS の公式ドキュメントを読んでいない。本資料は記事の記述の整理で、API 名（`UpdateAsset`・`AssociateGlossaryTerms`・`PutFormType`・`PutAttachment`・`PutAsset`・`SearchAssets`・`GetAsset`・`GetLineageNode`）はスライドに出た名前として扱っている。公式の API リファレンスで確かめていない
2. セッションの動画を見ていない。記事（動画の要約）をさらに要約している
3. 記事の Power Agents の節に「そこで登場するのがです」と語が抜けている箇所がある。前後の文脈から「参照リンク」と読んだ
4. 「多くのリソースは数分以内に反映」は登壇者の説明で、サービスごとの間隔は確かめていない。Aurora での反映の速さも不明
5. 業務文脈と検索の提供地域に東京が含まれることは、[公式文書](https://docs.aws.amazon.com/glue/latest/dg/catalog-supported-regions.html)で 2027-01-01 に確認した。Aurora のテーブル情報の取り込みがプレビューであることは、[データの置き場所と管理](architecture/05-data-future.md)で公式ドキュメントにより確認済み
6. Glue Data Catalog の機能（§1〜§3.7）の料金を確かめていない
7. デモの数字（地域別の純売上高）はデモ用の架空の値
8. §4 と、エージェントのためのデータ基盤 §4 の GrowthNow への当てはめは筆者の考えで、試していない
9. メタデータハブの全体像（図 B-13）の「AWS のサービス」の箱は AWS のロゴで代表させており、個々のサービス（S3・MSK など）の公式アイコンではない（2027-01-01: 箱には AWS・S3・Redshift・DynamoDB のアイコンがあり、MSK と SageMaker AI は名前だけである）
10. AWS Context（[ERP 入門「エージェントのためのデータ基盤」](basics/61-agent-data-platform.md) §3.2）と Glue Data Catalog（[メタデータハブ入門](basics/60-metadata-hub.md) §1〜§3.7）の関係の全体像は確かめていない。記事は両者の関係を書いておらず、[データの意味の管理](architecture/13-data-meaning.md) §4.1 で公式文書から分かっているのは「Glue のテーブルが情報源の 1 つ」という点だけ
11. エージェントのためのデータ基盤 §3.1・§3.2 の機能の状態（一般提供・プレビュー・予定）と数値（最大 2 倍・最大 50%・40%・54%→89%→97%・900 万ノード）はすべて記事の記述で、公式ドキュメントで確かめていない。BBVA の数値は顧客の発言の引用
12. エージェントのためのデータ基盤 §3.1 のプレビュー・予定の機能（Aurora の新機能・DuckDB の Athena など）が東京リージョンで使えるか、その料金は確かめていない。AWS Context 本体の提供リージョン（東京なし）と料金は、[データの意味の管理](architecture/13-data-meaning.md) §5.1・§5.3 が公式で確認した結果を引いている（本資料では公式を読み直していない）
13. エージェントのためのデータ基盤は日本語訳の記事で、英語の原文と照らしていない
14. エージェントのためのデータ基盤 §4 の表の AWS Context・データグループ・ブランチング・S3 Tables 統合・DuckDB の Athena の 5 行の当てはめは筆者の考え。とくにデータグループを「テナントの単位」にできるか（行レベルセキュリティとの関係・上限）は試していない
15. AWS Context が、行レベルセキュリティで分けたテナントの境界を守るかは確かめていない（[データの意味の管理](architecture/13-data-meaning.md) §5.2 と、データの置き場所と管理の確認事項と同じ）。[ERP 入門「エージェントのためのデータ基盤」](basics/61-agent-data-platform.md) §3.2 の「利用者が見られないデータは見えない」は IAM の権限の話
16. メタデータハブ入門の図（B-13・B-14）と、エージェントのためのデータ基盤の図（B-15）に足した製品のアイコン（AWS・Claude Code）の利用条件を各社の規定で確かめていない（2027-01-01: 図のアイコンは AWS・Claude・DuckDB・PostgreSQL・MySQL になった）

<!-- 節の目印 --><a id="lb-61" style="scroll-margin-top:56px"></a>

## LB-61 61 — エージェントのためのデータ基盤（AWS Context・Aurora・DuckDB の発表を読む）

文書: [61 — エージェントのためのデータ基盤（AWS Context・Aurora・DuckDB の発表を読む）](basics/61-agent-data-platform.md)

この頁はメタデータハブ入門から分けた。中身の確認事項は、上の「メタデータハブ入門」の節の 8・10〜16 にある。

1. 冒頭の 1 画面だけで、この頁の目的が伝わるかを、人の読み手では確かめていない
2. 機能の状態（一般提供・プレビュー・予定）は記事の 2026-12-15 時点のままで、分けたときに見直していない

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-17 |
| 更新日 | 2027-01-02 |
| ドキュメント種別 | 確認事項一覧（随時更新） |
| 文書 ID | **PM-07** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | ERP ドキュメント全件で、確認していないこと・前提にしている未確認の事実 |
| 関連 | [未決事項台帳](open-questions.md) / [改版履歴](revision-history.md) / [成果物一覧](requirements-deliverables.md) |
