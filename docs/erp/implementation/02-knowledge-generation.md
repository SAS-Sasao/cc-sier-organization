# インプリメント設計 02 知識からデータモデル・アプリ構成を作る — 知識の台帳・Skill・機械検査の作り方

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
  <rect x="226" y="336" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="355" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">知識からデータモデル・アプリ構成を作る</text>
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

**受ける物**: [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md)・[システムインプリメント設計](../system-implementation-design.md)。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

---

**目的**: 開発の仕組みを作る担当が、Claude Code に知識を渡して案件のデータモデル案とアプリ構成案を出させる部品と、そのつながりをつかむ頁である（素案）。

**背景**: 何を作りたいかは [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md)にあり、本書はそれを動かす部品の設計である。

**伝えること**:

1. 知識を項目に分けた台帳（YAML）にし、Skill が案を PR で出し、機械が形式や区分の根拠などを検査する案である
2. 承認するのは人で、4 者で受け持つ。台帳の差分を承認するデータスチュワードを誰にするかは未決である（N14）
3. GrowthNow 専用の Skill・検査・リポジトリの構成は、まだ作っていない。土台にする汎用版の仕組みは、お試し案件で動いている

## 全体の見取り図

| 見る所 | すること |
|---|---|
| §2・§3 知識のリポジトリと、エンティティ台帳 | 知識を、機械が読める項目の形で置く |
| §4 Skill（`model-gen`・`arch-gen`）と Subagent | 知識を読み、データモデル案とアプリ構成案を PR で出す |
| §5 機械検査 V1〜V8 | 形式・分類・区分の根拠・テナント・履歴・用語などを PR ごとに確かめる |
| §6・§7 GitHub の設定と、4 者の承認 | 検査の結果を見て、人が承認する |
| §8 再現テスト | GrowthNow 自身のデータモデルを作り直させ、知識の書き漏れを見つける |

ほかの頁の番号は、そのまま使う。

| 番号 | 中身がある所 |
|---|---|
| K1〜K9（Claude Code に渡す知識） | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §3.1 |
| 手順 1〜9（生成の流れの順番）、G1〜G3（生成の段階） | 同書 §4、§6 |
| L-（工程の仕組み）、X-（工程をまたぐ仕組み） | [システムインプリメント設計](../system-implementation-design.md) §3 |
| Q-（未決）、N（未決の候補）、D-（決定） | [未決事項台帳](../open-questions.md) |

---

## 1. 扱う仕組み

**本書が受け持つのは、次の 4 つの仕組みである。** それぞれを受け持つ物は、[システムインプリメント設計](../system-implementation-design.md) §4.2 の同じ番号の行にある。

| 仕組み（番号） | 本書の中の場所 |
|---|---|
| 基本設計（L-05） | §4 |
| 設計レビュー（L-07） | §5 |
| 知識の正本と版管理（X-13） | §2・§3（構成案） |
| 過去の受託・SES の知識の取り込み（X-14） | §2 の `knowledge/past/`。使ってよい範囲（N31）を先に決める必要があるため、**中身はまだ書かない**。取り込むもの・取り込まないものの案は、システムインプリメント設計 §2.3 にある |

次の 3 つは、本書では受け持たないが、本書と関わる。

- 図の生成（L-17。ER 図。サブ設計は無い。システムインプリメント設計 §5.2）とルール体系（X-03。[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)）は、本書の仕組みを**使う側**だ
- 共通データ構造（X-11）の中身（共通マスタの形）は [インプリメント設計「プロダクトの標準」](05-product-standards.md) で決め、本書は検査で守らせる側だ

---

## 2. リポジトリの構成（案）

**知識・生成物・検査を 1 つのリポジトリに置き、エンティティは 1 件 1 ファイルにする案である。** 製品リポジトリの中に置くか、知識専用にするかは未決である（N11）。

```
knowledge-repo/            ← 製品リポジトリの中か、知識専用か（N11）
├── knowledge/
│   ├── business/          … 業務プロセス・業務用語（K1）
│   ├── model/
│   │   ├── metamodel.yaml … 層・主題・区分の定義（K2）
│   │   └── entities/      … 1 エンティティ 1 ファイル（K3）
│   ├── rules/             … 判定ルール・命名・テナント（K4）
│   ├── arch/              … アプリ・スキーマ・イベントの標準（K5）
│   ├── decisions/         … D-NN・Q-NN・ADR（K6）
│   └── past/              … 過去の受託・SES の業務知識（K9。案。N31 が決まるまで作らない）
├── schemas/               … 上の YAML の JSON Schema（V1）
├── proposals/{案件}/       … 生成物。PR で入る
├── tools/validate/        … 検査 V1〜V8
├── .claude/
│   ├── skills/            … model-gen・arch-gen・knowledge-import
│   ├── agents/            … data-architect・system-architect
│   └── rules/
├── .github/
│   ├── CODEOWNERS
│   ├── ISSUE_TEMPLATE/    … case-intake
│   └── workflows/         … validate・review・publish・sync
└── CLAUDE.md
```

**エンティティを 1 件 1 ファイルにする理由**: 63 行の表 1 つだと、2 つの案件が同時に別の行を直しても同じファイルの衝突になる。1 件 1 ファイルなら、PR の差分がそのままレビューの単位になる。

---

## 3. エンティティ台帳の項目（案）

**[エンティティの一覧](../architecture/14-entity-list.md) §2 の列を、そのまま項目にする。** 本文で判断していたことは、新しい項目（`in_process`・`same_value`・`identity_needed`）に書く。

| 項目 | 例（I3 品目） | データモデルでの列 |
|---|---|---|
| `id` / `name` | `I3` / 品目 | # / エンティティ |
| `layer` / `theme` / `kind` | リソース / 品目 / ゴールデン | 層 / （見出し） / 区分 |
| `owner_business` | マスタ管理が採番 | 決める（業務） |
| `source_of_truth` | ハブ | 正本 |
| `uses[]` | `{app: 販売, use: 読む, in_process: true, same_value: true}` を 2 件以上 | 使うアプリ |
| `history` / `scope` | 有効期間 / テナント | 履歴 / 範囲 |
| `terms[]` | 品目、商品 | （新規。業務用語への参照） |
| `depends_on[]` | MDM にどこまで上げるか（Q-40） | （本文の Q-NN） |
| `identity_needed` | true（同じ品目だと識別する必要がある） | （新規。データモデル §3.2 の問い） |
| `exception_reason` | 空（区分の検査 V3 の (a)・(b) に当たる行だけ必須） | （新規。下の箇条） |

- `exception_reason` に書くのは、V3 の (a) を満たさない理由か、複数のアプリが処理中に使うのに個別にした理由である（データモデル §3.2 の 7 件の「値が別」「照会だけ」など）
- データモデルで個別にした理由「値が別」（I7・I10・I12・P6 など）は `same_value: false` で表す
- **`same_value: false` の行も、V3 の (b) に当たれば理由の記入が要る**。見落としを拾うため、あえて人に一言書かせる
- **`in_process`・`same_value`・`identity_needed` の 3 項目でデータモデル §3.2 の判定をすべて表せるかは確かめていない**（[確認事項一覧](../verification-items.md) の AI-02-6）

---

## 4. Skill と Subagent（案）

**Skill が読む範囲を決めて Subagent に渡し、検査を通してから PR を出す。** アプリ構成は、データモデルが承認された後に作る。

| 部品 | 役割 | 現状 |
|---|---|---|
| Skill `knowledge-import` | データモデルの Markdown の表を YAML 台帳に変換する（G1 で 1 度） | 無し |
| Skill `model-gen` | 手順 1〜5 を通す。読む範囲を決め、data-architect に渡し、検査して PR を出す | 本リポジトリの `/company-erp` が近い形（3 層レビュー L0〜L2・PR） |
| Skill `arch-gen` | データモデルの承認後に、アプリ構成と ADR を作る | 無し |
| Subagent `data-architect` | 台帳の差分・ER・DDL 案。[インプリメント設計「設計チーム」](13-design-team.md) §6 の案を採る場合、DDL 案は台帳の YAML から生成器が作る | 本リポジトリにある（`.claude/agents/`） |
| Subagent `system-architect` | アプリ構成・イベント・API | 本リポジトリにある |
| Hooks（手元の検査） | PR を出す前に、手元で V1〜V8 を走らせる（Actions の `validate` と同じスクリプト） | 本リポジトリの L0（`review-erp-docs.sh` を手で実行）が近い形。Hooks にはしていない |
| L2 レビュー | 独立した文脈で採点する | `/company-erp` の L2 と同じ形 |

---

## 5. 機械検査 V1〜V8（案）

**生成の段階 G1 で作れるのは、YAML と台帳だけで判定できる V1〜V3 である。** V4〜V6 は DDL が要る。

| 検査 | 何を見るか | 元になる決まり | 作れる時期 |
|---|---|---|---|
| V1 形式 | YAML が JSON Schema に合うか | §3 | **G1** |
| V2 分類 | 全エンティティに層・主題・区分があるか | [データモデル](../architecture/04-data.md) §1 | **G1** |
| V3 **区分と根拠の両向き** | (a) 区分がゴールデンなら、`in_process` かつ `same_value` のアプリが 2 つ以上あるか。(b) 区分が個別なのに `in_process` のアプリが 2 つ以上あるか。(a) を満たさない行と (b) に当たる行は `exception_reason` が必須 | データモデル §3.2 | **G1** |
| V4 参照の向き | 個別アプリのテーブルが、他のアプリのテーブルを直接参照していないか（ハブの ID 台帳を指す） | [データの置き場所と管理](../architecture/05-data-future.md) §2.1 | G2 |
| V5 テナント | テナント範囲の表にテナントの列と行レベルセキュリティがあるか | データモデル §1.3、Q-03（分離水準） | G2 |
| V6 履歴 | 台帳の履歴の型と DDL の列（有効期間など）が合っているか | データの置き場所と管理 §2.3、Q-05（人事マスタの履歴） | G2 |
| V7 用語 | 表・列の名前が業務用語集にあるか（無ければ同じ PR に用語の追加があるか） | 業務の知識（K1） | 用語集の YAML ができてから |
| V8 未決と決定 | 未決（Q-NN）に依存する箇所に印があるか。決定済み（D-NN）と矛盾しないか | 決定と未決の知識（K6） | 決定の YAML ができてから |

DDL を台帳の YAML から生成する案（[インプリメント設計「設計チーム」](13-design-team.md) §6）を採れば、V4〜V6 は生成した DDL を読む。

---

## 6. GitHub の設定

Issue テンプレート・CODEOWNERS・ルールセット・Actions（validate / review / publish / sync）と、本リポジトリでの実績は、[インプリメント設計「GitHub」](03-github.md) §3 にある。

---

## 7. 人の役割

**承認するのは 4 者で、それぞれ見る場所が違う。** データスチュワードを誰にするかは未決である（[未決事項台帳](../open-questions.md) §4 の N14）。

| 人 | 承認するもの | 見るところ |
|---|---|---|
| PM | 案件の範囲（Issue）、未決の決定 | Issue・`knowledge/decisions/` |
| データスチュワード | 台帳の差分（区分・正本・履歴） | `knowledge/model/`・`proposals/*/entities-diff.yaml` |
| アーキ担当 | アプリ構成・ADR・判定ルールの変更 | `knowledge/arch/`・`knowledge/rules/` |
| 業務の担当 | 業務用語・業務プロセス | `knowledge/business/` |

---

## 8. 再現テスト（GrowthNow 自身で確かめる）

**手で書いた仕分けを渡さずに同じ判定をさせ、食い違いから、知識に書けていないことを見つける。** データモデルを書いたときに本文で判断した「処理中か」などが、ここで表に出ると想定している。

| | 中身 |
|---|---|
| 入力 | データの型（K2。[データモデル](../architecture/04-data.md) §1・§2.2）、判定ルール（K4。データモデル §3.2 の判定基準）、アーキ標準（K5。[システム構成](../architecture/02-system.md) のアプリ一覧）、業務の知識（K1）の用語。**[エンティティの一覧](../architecture/14-entity-list.md) §2 の仕分け結果は渡さない** |
| させること | 63 エンティティの区分・正本・履歴を判定させる |
| 比べるもの | 手で書いた[エンティティの一覧](../architecture/14-entity-list.md) §2。**ただしこの節自体が To-Be の想定**（購買・在庫が対象か（Q-31）、会計が中にあるか（Q-39）が未決）で、正解ではなく比較の基準 |
| 見るところ | 区分の一致の割合。食い違った行ごとに、知識が足りないのか、データモデルが間違っているのか |
| 合格の基準 | **決めていない**（N13: 再現テストの合格の基準） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・素案） |
| 文書 ID | **AI-02** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | Claude Code に業務・データ・アーキの知識を渡し、案件ごとのデータモデル案とアプリ構成案を PR で出させる仕組み |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md)（何を作りたいか。知識のメタモデルの図 A-11・生成の流れの図 A-12） / [2 つのブループリントの読み方](../architecture/09-blueprint-reading.md)（図 A-10） / [データモデル](../architecture/04-data.md)（判定基準） / [エンティティの一覧](../architecture/14-entity-list.md)（台帳の中身。63 エンティティ） / [インプリメント設計「GitHub」](03-github.md)（承認と検査の設定） |
