# 00 — アーキテクチャ全体像（ブループリント）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-00** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | B-1・E-1・E-8・G-3 |
| 対象 | GrowthNow の製品構造。何をどこに置き、どこが何の正本になるか |
| 経緯 | 2026-12-09 まで [PJ 運営ガイド](../pj-operation-guide.md) §1.5 に置いていた内容を移設 |
| 関連 | [ビジネスアーキテクチャ](01-business.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

---

## 0. この文書の立ち位置

**「どう作るか」のうち、製品の構造を扱う文書群です。** 開発の仕組み（AI 駆動開発の標準化）は
[システムインプリメント設計](../system-implementation-design.md)、進め方は
[PJ 運営ガイド](../pj-operation-guide.md)が扱います。

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <rect x="96" y="30" width="836" height="38" rx="8" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="52" y="54" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="2">問い</text>
  <text x="236.0" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">どう進めるか</text>
  <text x="514.0" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">どう作るか</text>
  <line x1="375" y1="36" x2="375" y2="62" stroke="var(--border2)"/>
  <text x="792.0" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">何を出すか</text>
  <line x1="653" y1="36" x2="653" y2="62" stroke="var(--border2)"/>
  <line x1="375" y1="74" x2="375" y2="652" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <line x1="653" y1="74" x2="653" y2="652" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <rect x="12" y="76" width="68" height="576" rx="8" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="46" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="2">層</text>
  <text x="46" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">入力</text>
  <text x="46" y="210" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">計画</text>
  <text x="46" y="306" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">基準</text>
  <text x="46" y="460" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">状態</text>
  <text x="46" y="574" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">成果</text>
  <path d="M372.0,80 H656.0 A8,8 0 0 1 664.0,88 V136 C580.0,145 448.0,127 364.0,136 V88 A8,8 0 0 1 372.0,80 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M365.0,106 H663.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">GrowthNow ブループリント</text>
  <text x="514.0" y="120" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">画像 PDF・テキスト層なし / 目視で書き起こし</text>
  <line x1="374.0" y1="146" x2="374.0" y2="172" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M212.0,176 H486.0 A8,8 0 0 1 494.0,184 V232 C412.8,241 285.2,223 204.0,232 V184 A8,8 0 0 1 212.0,176 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M205.0,202 H493.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="349.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">プログラム計画</text>
  <text x="349.0" y="216" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">読解・外部 IF・論点（12/07）</text>
  <line x1="496.0" y1="208" x2="530.0" y2="208" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M542.0,176 H816.0 A8,8 0 0 1 824.0,184 V232 C742.8,241 615.2,223 534.0,232 V184 A8,8 0 0 1 542.0,176 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M535.0,202 H823.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="679.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-02 事前整理の計画</text>
  <text x="679.0" y="216" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">〜1/29・企画 / アーキ / インプリの 3 本</text>
  <line x1="679.0" y1="242" x2="679.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="792.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="236.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="514.0" y1="256" x2="514.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="792.0" y1="256" x2="792.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M126,278 H346 A8,8 0 0 1 354,286 V379 C287.9,397 184.1,365 118,379 V286 A8,8 0 0 1 126,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M119,304 H353" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="236.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-01 PJ 運営ガイド</text>
  <text x="236.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう進めるか</text>
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・ゲート・完了判定</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AR アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AR-00〜08 製品の構造</text>
  <rect x="572" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AI インプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AI-00 親 + AI-01〜07 開発の仕組み</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-05 図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 73 件 / 実装済み 53</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-04 未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 40・確認中 1 / 決定 10</text>
  <text x="514.0" y="524" text-anchor="middle" font-size="10.5" fill="var(--muted)">台帳に載っていない未決は「決まった」ものとして扱われる</text>
  <line x1="514.0" y1="532" x2="514.0" y2="546" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="263" y1="546" x2="629" y2="546" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="263" y1="546" x2="263" y2="564" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="629" y1="546" x2="629" y2="564" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M136,558 H410 A8,8 0 0 1 418,566 V629 C336.8,647 209.2,615 128,629 V566 A8,8 0 0 1 136,558 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M131,563 H405 A8,8 0 0 1 413,571 V634 C331.8,652 204.2,620 123,634 V571 A8,8 0 0 1 131,563 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M126,568 H400 A8,8 0 0 1 408,576 V639 C326.8,657 199.2,625 118,639 V576 A8,8 0 0 1 126,568 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M119,594 H407" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="263.0" y="586" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">要件定義書（文書群）</text>
  <text x="263.0" y="614" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">業務要件 / 機能要件 / 非機能要件 / 外部 IF</text>
  <text x="263.0" y="630.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">2 月〜・合意・投資判断・開発指示</text>
  <line x1="416" y1="608" x2="476" y2="608" stroke="var(--accent2)" stroke-width="2.4" marker-end="url(#ah)"/>
  <text x="446" y="598" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">の内容を受けて</text>
  <path d="M502,558 H776 A8,8 0 0 1 784,566 V629 C702.8,647 575.2,615 494,629 V566 A8,8 0 0 1 502,558 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M497,563 H771 A8,8 0 0 1 779,571 V634 C697.8,652 570.2,620 489,634 V571 A8,8 0 0 1 497,563 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M492,568 H766 A8,8 0 0 1 774,576 V639 C692.8,657 565.2,625 484,639 V576 A8,8 0 0 1 492,568 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M485,594 H773" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="629.0" y="586" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">概要設計書（文書群）</text>
  <text x="629.0" y="614" text-anchor="middle" font-size="9.5" font-weight="400" fill="var(--muted)">アーキ方針 / データモデル / 外部 IF / テナント / 移行</text>
  <text x="629.0" y="629.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">G 群（案）・方式を決める</text>
  <rect x="800" y="568" width="126" height="60" rx="10" fill="none" stroke="#ef4444" stroke-dasharray="4 3" stroke-width="1.6"/>
  <text x="863" y="594" text-anchor="middle" font-size="12.5" font-weight="700" fill="#ef4444">2027-01-31</text>
  <text x="863" y="610" text-anchor="middle" font-size="10.5" fill="var(--muted)">事前整理の期限</text>
  <text x="863" y="623" text-anchor="middle" font-size="9.5" fill="var(--muted)">（D-10）</text>
  <text x="446" y="672" text-anchor="middle" font-size="10.5" fill="var(--muted)">どちらも 1 冊ではなく、2 月の PJ 開始後に書く。章ごとに版を切り、要件が固まった章から設計へ送る</text>
</svg>

<!-- /diagram:o-01 -->

### このシリーズの構成

| # | 文書 | 答える問い | 状態 |
|---|---|---|---|
| 00 | **全体像**（本書） | 何をどこに置くか。いまどこまでできているか | 初版 |
| 01 | [ビジネスアーキテクチャ](01-business.md) | この仕組みで業務の何が減り、何が売上になるか | 初版（**削減額は未算出**） |
| 02 | [システム構成](02-system.md) | 正本・連携・データベース・レイヤーをどう切るか | 初版 |
| 03 | [インフラ構成](03-infrastructure.md) | どの技術とサービスを使い、データがどう流れるか | **仮案**（前提 7 件を仮置き。費用は未試算） |
| 04 | [データアーキテクチャ](04-data.md) | どのデータを MDM のゴールデンマスタにし、どれを各アプリに残すか | **叩き台**（Q-40 の判断材料。既存アプリの中身は未確認） |
| 05 | [データ管理の将来像](05-data-future.md) | 意味（メタデータ）をどう管理し、人と AI が同じ定義で使うか。AWS / GitHub / Claude の候補 | **将来像**（どの製品も動かしていない） |
| 06 | [AI 駆動開発の将来像](06-ai-driven-future.md) | 業務とデータの知識を Claude Code に渡し、案件に合ったデータモデルとアプリ構成を作らせるには何が要るか。GitHub での作業の流れを含む | **将来像の素案**（どれも作っていない）。実装はインプリメント設計のサブ 02〜04 へ移した |
| 07 | [共通トランザクションとサービス HUB](07-common-transactions.md) | 複数のアプリにまたがる取引のうち、何を共通にし、リアルタイムが要るものを API でどこが受けるか | **比較の素案**（2 案。方式は未決 N21） |

> **全体図（§1）だけは [PJ 運営ガイド](../pj-operation-guide.md) §1 にも載せています。**
> 運営の話は「これを作る」前提で書かれているためです。図は生成器が同じものを両方へ
> 差し込むので、片方だけ古くなることはありません。**詳細は本シリーズだけに書きます。**

---

## 1. アーキテクチャ全体図

**何をどこに置き、どこが何の正本になるか**を 1 枚にしたものです。
技術前提（Python / PostgreSQL）はオーナー確認済み、**DWH とインフラとテナント分離は未決**です。

> **【前提のズレ 2 件】** `system-architect` の指摘により判明しました。
>
> | # | 本図が確定として扱っているもの | 台帳の状態 |
> |---|---|---|
> | 1 | マスタはデータハブ方式 | **Q-02 は未決**（12/19） |
> | 2 | 販売管理は Python / PostgreSQL | **Q-29 は未決**（規模・スキーマ・CDC 可否は未確認） |
>
> オーナー発言を根拠に確定として描いていますが、**台帳側は未決のままです**。
> どちらかに揃える必要があります。

<!-- diagram:a-01 -->

<svg viewBox="0 0 1180 790" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。左に業務モジュール、中央に業務連携・データハブ、右に将来の分析基盤。形はアプリ・データベース・ストレージ・IF・イベント・処理の種別を表す。共通マスタの正本はハブ、業務トランザクションの正本は各モジュール。" style="width:100%;height:auto;min-width:min(100%,991px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="arEA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="arSA1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <defs>
  <marker id="arA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="15" font-weight="700" fill="var(--text)">GrowthNow システムアーキテクチャ全体図</text>
  <text x="20" y="42" font-size="10" fill="var(--warn)">橙の破線＝まだ決まっていない要素。形は種別を表す（下の凡例）</text>
  <rect x="20" y="56" width="240" height="560" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.6" opacity=".95"/>
  <rect x="20" y="56" width="240" height="34" rx="14" fill="var(--accent2)" opacity="1"/>
  <rect x="20" y="76" width="240" height="14" fill="var(--accent2)" opacity="1"/>
  <text x="34" y="79" font-size="13.5" font-weight="700" fill="#fff">業務モジュール</text>
  <text x="246" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">正本はここ</text>
  <rect x="276" y="56" width="594" height="620" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.6" opacity=".95"/>
  <rect x="276" y="56" width="594" height="34" rx="14" fill="var(--accent)" opacity="1"/>
  <rect x="276" y="76" width="594" height="14" fill="var(--accent)" opacity="1"/>
  <text x="290" y="79" font-size="13.5" font-weight="700" fill="#fff">業務連携・データハブ</text>
  <text x="856" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">共通マスタの正本</text>
  <rect x="886" y="56" width="274" height="620" rx="14" fill="color-mix(in srgb,var(--ok) 6%,var(--bg3))" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="8 6" opacity=".55"/>
  <rect x="886" y="56" width="274" height="34" rx="14" fill="var(--ok)" opacity=".7"/>
  <rect x="886" y="76" width="274" height="14" fill="var(--ok)" opacity=".7"/>
  <text x="900" y="79" font-size="13.5" font-weight="700" fill="#fff">分析基盤</text>
  <text x="1146" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">将来的には</text>
  <text x="34" y="96" font-size="10" font-weight="700" fill="var(--accent2)">ERP</text>
  <path d="M44,104 H236 A10,10 0 0 1 246,114 V144 A10,10 0 0 1 236,154 H44 A10,10 0 0 1 34,144 V114 A10,10 0 0 1 44,104 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,118 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="111.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="111.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="140.0" y="150" text-anchor="middle" font-size="9" fill="var(--muted)">Python / PostgreSQL</text>
  <rect x="196" y="107" width="44" height="14" rx="7" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="218.0" y="117.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M44,162 H236 A10,10 0 0 1 246,172 V202 A10,10 0 0 1 236,212 H44 A10,10 0 0 1 34,202 V172 A10,10 0 0 1 44,162 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,176 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="169.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="169.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="194" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="140.0" y="208" text-anchor="middle" font-size="9" fill="var(--muted)">製造指図・実績・原価</text>
  <rect x="208" y="165" width="32" height="14" rx="7" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="224.0" y="175.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M44,220 H236 A10,10 0 0 1 246,230 V260 A10,10 0 0 1 236,270 H44 A10,10 0 0 1 34,260 V230 A10,10 0 0 1 44,220 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,234 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="227.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="227.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="252" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="140.0" y="266" text-anchor="middle" font-size="9" fill="var(--muted)">店舗の売上・在庫</text>
  <text x="34" y="296" font-size="10" font-weight="700" fill="var(--ok)">HCM</text>
  <path d="M44,304 H236 A10,10 0 0 1 246,314 V356 A10,10 0 0 1 236,366 H44 A10,10 0 0 1 34,356 V314 A10,10 0 0 1 44,304 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M34,318 H246" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="311.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="54" cy="311.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="140.0" y="335" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="140.0" y="349" text-anchor="middle" font-size="9" fill="var(--muted)">人事・労務・評価・給与</text>
  <text x="140.0" y="363" text-anchor="middle" font-size="9" fill="var(--muted)">タレントマネジメント</text>
  <rect x="186" y="307" width="54" height="14" rx="7" fill="color-mix(in srgb,var(--ok) 20%,var(--bg2))" stroke="var(--ok)" stroke-width="1"/>
  <text x="213.0" y="317.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <text x="34" y="388" font-size="10" font-weight="700" fill="var(--warn)">位置づけ未確認（Q-39）</text>
  <path d="M44,396 H236 A10,10 0 0 1 246,406 V432 A10,10 0 0 1 236,442 H44 A10,10 0 0 1 34,432 V406 A10,10 0 0 1 44,396 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M34,410 H246" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="403.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="54" cy="403.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="140.0" y="426" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計 / 経費 / 明細発行</text>
  <text x="140.0" y="440" text-anchor="middle" font-size="9" fill="var(--muted)">どちらの群かが未確認</text>
  <path d="M44,460 H236 A10,10 0 0 1 246,470 V496 A10,10 0 0 1 236,506 H44 A10,10 0 0 1 34,496 V470 A10,10 0 0 1 44,460 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,474 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="467.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="467.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="490" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">業務ポータル</text>
  <text x="140.0" y="504" text-anchor="middle" font-size="9" fill="var(--muted)">利用者の入口</text>
  <rect x="34" y="518" width="212" height="52" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="140.0" y="541" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">顧客改修機構</text>
  <text x="140.0" y="555" text-anchor="middle" font-size="9" fill="var(--muted)">ノーコード / AI</text>
  <rect x="292" y="100" width="148" height="86" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="366.0" y="133" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">アダプタ群</text>
  <text x="366.0" y="147" text-anchor="middle" font-size="9" fill="var(--muted)">Python / Java</text>
  <text x="366.0" y="161" text-anchor="middle" font-size="9" fill="var(--muted)">API・イベント・ファイル変換</text>
  <path d="M473,96 H617 L630,119.0 L617,142 H473 L460,119.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="545.0" y="116" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ API</text>
  <text x="545.0" y="130" text-anchor="middle" font-size="9" fill="var(--muted)">採番・承認・照会</text>
  <rect x="468" y="154" width="140" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.1" opacity=".55"/><rect x="464" y="158" width="140" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.1" opacity=".55"/><rect x="460" y="162" width="140" height="46" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="534.0" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">イベント配信</text>
  <text x="534.0" y="196" text-anchor="middle" font-size="9" fill="var(--muted)">確定した業務イベント</text>
  <rect x="636" y="162" width="90" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="681.0" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="681.0" y="196" text-anchor="middle" font-size="9" fill="var(--muted)">伝票関連付け</text>
  <path d="M754,95 a56.0,11 0 0 1 112,0 v118 a56.0,11 0 0 1 -112,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="810.0" cy="95" rx="56.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="810.0" y="143" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">PostgreSQL（MDM）</text>
  <text x="810.0" y="157" text-anchor="middle" font-size="9" fill="var(--muted)">mdm 共通マスタ</text>
  <text x="810.0" y="171" text-anchor="middle" font-size="9" fill="var(--muted)">integration 連携履歴</text>
  <text x="810.0" y="185" text-anchor="middle" font-size="9" fill="var(--muted)">ods 横断照会</text>
  <path d="M305,240 H519 L532,263.0 L519,286 H305 L292,263.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="412.0" y="260" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">業務 API</text>
  <text x="412.0" y="274" text-anchor="middle" font-size="9" fill="var(--muted)">権限確認・署名付き URL</text>
  <path d="M556,239 a86.0,9 0 0 1 172,0 l-15.5,54 a70.5,7.6 0 0 1 -141.0,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="642.0" cy="239" rx="86.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="642.0" y="269" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">オブジェクトストレージ</text>
  <text x="642.0" y="283" text-anchor="middle" font-size="9" fill="var(--muted)">画像・動画の原本</text>
  <rect x="292" y="316" width="434" height="54" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="509.0" y="340" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション（ods スキーマ内）</text>
  <text x="509.0" y="354" text-anchor="middle" font-size="9" fill="var(--muted)">document_line / document_link で伝票明細どうしを結ぶ</text>
  <rect x="292" y="394" width="564" height="86" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="306" y="414" font-size="11" font-weight="700" fill="var(--text)">横断（全モジュール共通）</text>
  <rect x="306" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="369" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">認証・権限</text>
  <text x="369" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">SSO / ロール</text>
  <rect x="444" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="507" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">監査証跡</text>
  <text x="507" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">誰が何を</text>
  <rect x="582" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="645" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">テナント分離</text>
  <text x="645" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">方式は未決</text>
  <rect x="720" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="783" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ジョブ基盤</text>
  <text x="783" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">締め・夜間</text>
  <rect x="292" y="494" width="564" height="54" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="306" y="515" font-size="11" font-weight="700" fill="var(--text)">インフラ: AWS 一本化を推奨（Q-20 は未決）</text>
  <text x="306" y="533" font-size="9.5" fill="var(--muted)">Vercel 単独では DB・WORM・テナント別ジョブ分離が満たせず、併用の利点が消える</text>
  <rect x="292" y="562" width="564" height="100" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="306" y="582" font-size="11" font-weight="700" fill="var(--text)">この構成の要点</text>
  <text x="306" y="600" font-size="9.5" fill="var(--muted)">・各モジュールはハブのテーブルを直接更新しない。公開 API とイベント経由でのみ連携する</text>
  <text x="306" y="617" font-size="9.5" fill="var(--muted)">・共通マスタの正本はハブ。業務トランザクションの正本は各モジュール</text>
  <text x="306" y="634" font-size="9.5" fill="var(--muted)">・仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路のみ</text>
  <text x="306" y="651" font-size="9.5" fill="var(--muted)">・マスタ参照 API は基準日を必須引数にする（履歴が崩れるため）</text>
  <rect x="900" y="100" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="119" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">差分抽出</text>
  <text x="1023.0" y="133" text-anchor="middle" font-size="9" fill="var(--muted)">業務データを分析側へ</text>
  <path d="M900,165 a123.0,9 0 0 1 246,0 l-22.1,56 a100.9,7.6 0 0 1 -201.7,0 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1023.0" cy="165" rx="123.0" ry="9" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="196" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">分析用ストレージ</text>
  <text x="1023.0" y="210" text-anchor="middle" font-size="9" fill="var(--muted)">列指向 / パーティション</text>
  <path d="M900,255 a123.0,11 0 0 1 246,0 v50 a123.0,11 0 0 1 -246,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1023.0" cy="255" rx="123.0" ry="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">DWH・クエリ基盤</text>
  <text x="1023.0" y="297" text-anchor="middle" font-size="9" fill="var(--muted)">候補は未決（Q-32）</text>
  <rect x="900" y="330" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="349" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">メタデータカタログ</text>
  <text x="1023.0" y="363" text-anchor="middle" font-size="9" fill="var(--muted)">テーブル定義</text>
  <path d="M910,388 H1136 A10,10 0 0 1 1146,398 V434 A10,10 0 0 1 1136,444 H910 A10,10 0 0 1 900,434 V398 A10,10 0 0 1 910,388 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M900,402 H1146" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="911" cy="395.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="920" cy="395.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="1023.0" y="423" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="1023.0" y="437" text-anchor="middle" font-size="9" fill="var(--muted)">「BI ツール不要」の実体</text>
  <rect x="900" y="458" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="477" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="1023.0" y="491" text-anchor="middle" font-size="9" fill="var(--muted)">OCR・文字起こし</text>
  <rect x="900" y="514" width="246" height="150" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-dasharray="6 5"/>
  <text x="914" y="534" font-size="10.5" font-weight="700" fill="var(--text)">作るかどうかから決める</text>
  <text x="914" y="554" font-size="9" fill="var(--muted)">・そもそも 1 月の対象に入れるか</text>
  <text x="914" y="570" font-size="9" fill="var(--muted)">・DWH をどれにするか（Q-32）</text>
  <text x="914" y="586" font-size="9" fill="var(--muted)">・更新はバッチか CDC か</text>
  <text x="914" y="602" font-size="9" fill="var(--muted)">・テナント横断の集計を行うか</text>
  <text x="914" y="618" font-size="9" fill="var(--muted)">  （契約の論点）</text>
  <text x="914" y="634" font-size="9" fill="var(--muted)">・指標定義を誰が持つか（Q-06）</text>
  <text x="914" y="650" font-size="9" fill="var(--muted)">・画像・動画を分析に含めるか</text>
  <line x1="246" y1="150" x2="290" y2="150" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="246" y1="330" x2="290" y2="190" stroke="var(--ok)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="440" y1="128" x2="458" y2="120" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="440" y1="172" x2="458" y2="180" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="630" y1="118" x2="752" y2="126" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="608" y1="185" x2="634" y2="185" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="726" y1="185" x2="752" y2="180" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="246" y1="481" x2="290" y2="430" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="246" y1="419" x2="290" y2="300" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="532" y1="263" x2="554" y2="263" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M810,224 V306 H730" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="858" y1="130" x2="898" y2="122" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <path d="M728,266 H874 V480 H898" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <text x="20" y="728" font-size="10.5" font-weight="700" fill="var(--text)">形の意味</text>
  <path d="M96,714 H106 A10,10 0 0 1 116,724 V724 A10,10 0 0 1 106,734 H96 A10,10 0 0 1 86,724 V724 A10,10 0 0 1 96,714 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><path d="M86,728 H116" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="97" cy="721.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="106" cy="721.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="124" y="728" font-size="10" fill="var(--muted)">アプリ</text>
  <path d="M262,725 a15.0,11 0 0 1 30,0 v-2 a15.0,11 0 0 1 -30,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="277.0" cy="725" rx="15.0" ry="11" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="300" y="728" font-size="10" fill="var(--muted)">データベース</text>
  <path d="M438,723 a15.0,9 0 0 1 30,0 l-2.7,2 a12.3,7.6 0 0 1 -24.6,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="453.0" cy="723" rx="15.0" ry="9" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="476" y="728" font-size="10" fill="var(--muted)">ストレージ</text>
  <path d="M627,714 H631 L644,724.0 L631,734 H627 L614,724.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="652" y="728" font-size="10" fill="var(--muted)">IF・ゲートウェイ</text>
  <rect x="798" y="706" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="794" y="710" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="790" y="714" width="22" height="20" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="828" y="728" font-size="10" fill="var(--muted)">イベント・キュー</text>
  <rect x="966" y="714" width="30" height="20" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="1004" y="728" font-size="10" fill="var(--muted)">処理</text>
  <text x="20" y="756" font-size="10.5" font-weight="700" fill="var(--text)">色の意味</text>
  <rect x="86" y="746" width="13" height="13" rx="4" fill="var(--accent2)"/>
  <text x="105" y="756" font-size="10" fill="var(--muted)">業務モジュール（正本）</text>
  <rect x="316" y="746" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="335" y="756" font-size="10" fill="var(--muted)">連携・ハブ</text>
  <rect x="546" y="746" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="565" y="756" font-size="10" fill="var(--muted)">分析（将来）</text>
  <rect x="776" y="746" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="795" y="756" font-size="10" fill="var(--muted)">未決・PoC</text>
  <text x="20" y="776" font-size="9.5" fill="var(--muted)">矢印の色は発信元のゾーン色。バッジはモジュールの成熟度。<tspan fill="var(--warn)">連携機能はどのモジュールでも未実装</tspan></text>
</svg>

<!-- /diagram:a-01 -->

---

## 2. いま何がどこまでできているか

**【オーナー確認 2026-12-09】** 既存システムの状況が判明しました。

<!-- diagram:a-02 -->

<svg viewBox="0 0 960 558" role="img" aria-label="モジュールの成熟度と連携の状況。HCM はほぼ完成、販売管理はベータ、生産管理は PoC、残りは未確認または未着手。一方で他システムとの連携機能はどのモジュールでも未実装であり、残っている仕事の本体は連携層である。" style="width:100%;height:auto;min-width:min(100%,787px);max-width:960px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="28" font-size="14" font-weight="700" fill="var(--text)">モジュールの成熟度と、欠けている連携</text>
  <text x="24" y="48" font-size="10.5" fill="var(--muted)">オーナー確認（2026-12-09）。単体の作り込みは進んでいるが、<tspan font-weight="700" fill="var(--ng)">連携機能はどのモジュールでも未実装</tspan></text>
  <rect x="200" y="70" width="300" height="30" rx="8" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="350.0" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">単体機能</text>
  <rect x="528" y="70" width="300" height="30" rx="8" fill="color-mix(in srgb,var(--ng) 12%,transparent)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="678.0" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">他システムとの連携</text>
  <rect x="24" y="108" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="130" font-size="12" font-weight="700" fill="var(--text)">HCM・GW</text>
  <text x="32" y="146" font-size="8.5" fill="var(--muted)">人事・労務・評価・給与</text>
  <rect x="200" y="121" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="121" width="264" height="24" rx="12" fill="color-mix(in srgb,var(--ok) 26%,transparent)"/>
  <text x="350.0" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <rect x="528" y="121" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="180" font-size="12" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="32" y="196" font-size="8.5" fill="var(--muted)">Python / PostgreSQL</text>
  <rect x="200" y="171" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="171" width="180" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 26%,transparent)"/>
  <text x="350.0" y="187" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <rect x="528" y="171" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="187" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="208" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="230" font-size="12" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="32" y="246" font-size="8.5" fill="var(--muted)">PoC レベル</text>
  <rect x="200" y="221" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="221" width="90" height="24" rx="12" fill="color-mix(in srgb,var(--warn) 26%,transparent)"/>
  <text x="350.0" y="237" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">PoC</text>
  <rect x="528" y="221" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="237" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="280" font-size="12" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="32" y="296" font-size="8.5" fill="var(--muted)">既存の有無は未確認（Q-31）</text>
  <rect x="200" y="271" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="287" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="271" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="287" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="308" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="330" font-size="12" font-weight="700" fill="var(--text)">会計</text>
  <text x="32" y="346" font-size="8.5" fill="var(--muted)">仕訳の正本になる</text>
  <rect x="200" y="321" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="337" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="321" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="337" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="380" font-size="12" font-weight="700" fill="var(--text)">勤怠 / 経費 / 明細</text>
  <text x="32" y="396" font-size="8.5" fill="var(--muted)">未確認</text>
  <rect x="200" y="371" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="387" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="371" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="387" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="422" width="912" height="62" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8" stroke-dasharray="7 5"/>
  <text x="42" y="446" font-size="12.5" font-weight="700" fill="var(--text)">残っている仕事の本体は「連携層」</text>
  <text x="42" y="465" font-size="10.5" fill="var(--muted)">右の列が 1 つも埋まっていない。共通マスタ・イベント配信・仕訳の受け渡しが無いため、モジュールが個別に完成しても「全データを保有」は成立しない</text>
  <text x="42" y="479" font-size="10" fill="var(--warn)">HCM がほぼ完成していながら連携だけ残っているのが、この構図を端的に示している</text>
  <text x="24" y="511" font-size="10.5" font-weight="700" fill="var(--text)">凡例</text>
  <rect x="80" y="500" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="99" y="511" font-size="10" fill="var(--muted)">ほぼ完成</text>
  <rect x="240" y="500" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="259" y="511" font-size="10" fill="var(--muted)">ベータ</text>
  <rect x="400" y="500" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="419" y="511" font-size="10" fill="var(--muted)">PoC</text>
  <rect x="560" y="500" width="13" height="13" rx="4" fill="var(--muted)"/>
  <text x="579" y="511" font-size="10" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="720" y="500" width="13" height="13" rx="4" fill="var(--ng)"/>
  <text x="739" y="511" font-size="10" fill="var(--muted)">未実装</text>
</svg>

<!-- /diagram:a-02 -->

| 括り | モジュール | 単体機能 | 連携 |
|---|---|---|---|
| **HCM** | 人事・労務・評価・給与・タレマネ | **ほぼ完成** | **未実装** |
| **ERP** | 販売管理 | **ベータ版あり** | **未実装** |
| **ERP** | 生産管理 | **PoC レベル** | **未実装** |
| **ERP** | 店舗管理 | 未確認・未着手 | 未実装 |
| 未確認 | 会計 / 経費 / 明細発行 | 未確認（Q-39） | 未実装 |

**この表で見るべきは右の列です。** 1 つも埋まっていません。

> **HCM がほぼ完成していながら、連携だけが残っている。** これがこの案件の構図を
> 端的に示しています。モジュールを個別に完成させても、繋ぐ仕組みが無ければ
> **「全業務アプリ＋全データを保有」は成立しません。**

### 2.1 これが示すこと

| # | 読み取り |
|---|---|
| 1 | **残っている仕事の本体は連携層**（§1 全体図の中央ゾーン）。モジュールの作り込みではない |
| 2 | 1 月の要件定義・概要設計は、**連携層の設計に重心を置くべき** |
| 3 | HCM が先行しているので、**最初の連携は HCM ↔ 会計（人件費の仕訳）が現実的**。相手が無いと検証できない |
| 4 | 生産管理が PoC レベルなので、**ここだけ要件定義のやり方が違う**（As-Is が薄く、To-Be を書く比重が高い） |

> **「既存アプリのブラッシュアップ」という言葉の意味が、モジュールごとに違います。**
> HCM は仕上げ、販売管理は改良、生産管理は実質これから作る。
> 同じ扱いで工数を見積もると外します。

---

## 3. 製品構成 — ERP / HCM / MDM

**【オーナー確認 2026-12-09】** GrowthNow の製品の括り方が判明しました。

| 括り | 中身 |
|---|---|
| **ERP** | **販売管理 / 生産管理 / 店舗管理** |
| **HCM** | **人事 / 労務管理 / 評価制度 / 給与管理 / タレントマネジメント**（人の管理） |
| **MDM** | 上の両方が**共有する**共通データ基盤 |

<!-- diagram:a-03 -->

<svg viewBox="0 0 1080 614" role="img" aria-label="GrowthNow の製品構成。ERP は販売管理・生産管理・店舗管理、HCM は人事・労務・評価・給与・タレントマネジメント。両方が MDM を共有し、MDM には共通マスタだけでなく在庫情報などの共通トランザクションも含まれる。" style="width:100%;height:auto;min-width:min(100%,907px);max-width:1080px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="arEA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="arSA3" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <defs>
  <marker id="arA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="36" y="26" font-size="14" font-weight="700" fill="var(--text)">製品構成と、MDM が共有するもの</text>
  <text x="36" y="46" font-size="10.5" fill="var(--muted)">オーナー確認 2026-12-09。<tspan font-weight="700" fill="var(--warn)">MDM にはマスタだけでなくトランザクションも入る</tspan></text>
  <rect x="36" y="64" width="492" height="182" rx="14" fill="color-mix(in srgb,var(--accent2) 7%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="36" y="64" width="492" height="32" rx="14" fill="var(--accent2)"/>
  <rect x="36" y="82" width="492" height="14" fill="var(--accent2)"/>
  <text x="52" y="86" font-size="13.5" font-weight="700" fill="#fff">ERP</text>
  <text x="512" y="85" text-anchor="end" font-size="10" fill="#fff" opacity=".9">GrowthNow が ERP と呼ぶ範囲</text>
  <path d="M62,108 H188 A10,10 0 0 1 198,118 V164 A10,10 0 0 1 188,174 H62 A10,10 0 0 1 52,164 V118 A10,10 0 0 1 62,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M52,122 H198" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="63" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="72" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="125" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="125" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">受注・出荷・請求</text>
  <rect x="151" y="111" width="42" height="13" rx="6.5" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="172.0" y="121" text-anchor="middle" font-size="8" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M220,108 H346 A10,10 0 0 1 356,118 V164 A10,10 0 0 1 346,174 H220 A10,10 0 0 1 210,164 V118 A10,10 0 0 1 220,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M210,122 H356" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="221" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="230" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="283" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="283" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">製造指図・実績・原価</text>
  <rect x="321" y="111" width="30" height="13" rx="6.5" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="336.0" y="121" text-anchor="middle" font-size="8" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M378,108 H504 A10,10 0 0 1 514,118 V164 A10,10 0 0 1 504,174 H378 A10,10 0 0 1 368,164 V118 A10,10 0 0 1 378,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M368,122 H514" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="379" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="388" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="441" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="441" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">店舗の売上・在庫</text>
  <text x="52" y="200" font-size="9.5" fill="var(--muted)">笹尾さんがメインで担当する範囲</text>
  <rect x="52" y="210" width="460" height="24" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-dasharray="5 4"/>
  <text x="64" y="226" font-size="9.5" fill="var(--warn)">会計 / 経費 / 明細発行 がこの群に入るかは未確認（Q-39）</text>
  <rect x="560" y="64" width="484" height="182" rx="14" fill="color-mix(in srgb,var(--ok) 7%,var(--bg3))" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="560" y="64" width="484" height="32" rx="14" fill="var(--ok)"/>
  <rect x="560" y="82" width="484" height="14" fill="var(--ok)"/>
  <text x="576" y="86" font-size="13.5" font-weight="700" fill="#fff">HCM</text>
  <text x="1028" y="85" text-anchor="end" font-size="10" fill="#fff" opacity=".9">人の管理</text>
  <path d="M586,106 H708 A10,10 0 0 1 718,116 V150 A10,10 0 0 1 708,160 H586 A10,10 0 0 1 576,150 V116 A10,10 0 0 1 586,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M576,120 H718" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="587" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="596" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="647" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">人事</text>
  <text x="647" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">組織・社員</text>
  <path d="M740,106 H862 A10,10 0 0 1 872,116 V150 A10,10 0 0 1 862,160 H740 A10,10 0 0 1 730,150 V116 A10,10 0 0 1 740,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M730,120 H872" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="741" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="750" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="801" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">労務管理</text>
  <text x="801" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">勤怠・社会保険</text>
  <path d="M894,106 H1016 A10,10 0 0 1 1026,116 V150 A10,10 0 0 1 1016,160 H894 A10,10 0 0 1 884,150 V116 A10,10 0 0 1 894,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M884,120 H1026" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="895" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="904" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="955" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">評価制度</text>
  <text x="955" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">目標・考課</text>
  <path d="M586,168 H708 A10,10 0 0 1 718,178 V212 A10,10 0 0 1 708,222 H586 A10,10 0 0 1 576,212 V178 A10,10 0 0 1 586,168 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M576,182 H718" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="587" cy="175.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="596" cy="175.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="647" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">給与管理</text>
  <text x="647" y="214" text-anchor="middle" font-size="8.5" fill="var(--muted)">計算・明細</text>
  <path d="M740,168 H862 A10,10 0 0 1 872,178 V212 A10,10 0 0 1 862,222 H740 A10,10 0 0 1 730,212 V178 A10,10 0 0 1 740,168 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M730,182 H872" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="741" cy="175.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="750" cy="175.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="801" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">タレントマネジメント</text>
  <text x="801" y="214" text-anchor="middle" font-size="8.5" fill="var(--muted)">スキル・配置</text>
  <rect x="884" y="168" width="142" height="54" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-dasharray="5 4"/>
  <text x="955" y="190" text-anchor="middle" font-size="10" fill="var(--ok)">ほぼ完成</text>
  <text x="955" y="205" text-anchor="middle" font-size="8.5" fill="var(--muted)">連携機能はまだ</text>
  <line x1="284" y1="248" x2="284" y2="286" stroke="var(--muted)" stroke-width="2" marker-start="url(#arSA3)" marker-end="url(#arEA3)"/>
  <line x1="800" y1="248" x2="800" y2="286" stroke="var(--muted)" stroke-width="2" marker-start="url(#arSA3)" marker-end="url(#arEA3)"/>
  <text x="300" y="272" font-size="9.5" fill="var(--muted)">共有</text>
  <text x="816" y="272" font-size="9.5" fill="var(--muted)">共有</text>
  <rect x="36" y="290" width="1008" height="196" rx="14" fill="color-mix(in srgb,var(--accent) 7%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="36" y="290" width="1008" height="32" rx="14" fill="var(--accent)"/>
  <rect x="36" y="308" width="1008" height="14" fill="var(--accent)"/>
  <text x="52" y="312" font-size="13.5" font-weight="700" fill="#fff">MDM（共通データ基盤）</text>
  <text x="1028" y="311" text-anchor="end" font-size="10" fill="#fff" opacity=".9">ERP と HCM の両方が参照する</text>
  <rect x="56" y="332" width="486" height="136" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/>
  <circle cx="86" cy="358" r="14" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.56"><ellipse cx="86" cy="353.66" rx="5.7288" ry="2.2568"/><path d="M80.2712,353.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M80.2712,358 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="110" y="363" font-size="12.5" font-weight="700" fill="var(--text)">共通マスタ</text>
  <text x="110" y="379" font-size="9" fill="var(--muted)">正本はここ。各アプリは参照のみ</text>
  <rect x="72" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">会社</text>
  <rect x="188" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="241" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">所属部署</text>
  <rect x="304" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="357" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">社員番号</text>
  <rect x="420" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="473" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">取引先</text>
  <rect x="72" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">品目</text>
  <rect x="188" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="241" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">勘定科目</text>
  <rect x="304" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="357" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">税区分</text>
  <rect x="562" y="332" width="462" height="136" rx="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <circle cx="592" cy="358" r="14" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.6"/><g fill="none" stroke="var(--warn)" stroke-width="1.56" stroke-linejoin="round"><path d="M587.4864,351.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M589.5696,358.3472 h4.8608"/><path d="M589.5696,361.1248 h4.8608"/></g>
  <text x="616" y="363" font-size="12.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="616" y="379" font-size="9" fill="var(--warn)">マスタだけではない。ここが見落とされやすい</text>
  <rect x="578" y="394" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="408" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">在庫情報</text>
  <rect x="578" y="418" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="432" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">受注・出荷の対応</text>
  <rect x="578" y="442" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="456" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">仕訳との対応</text>
  <text x="744" y="408" font-size="9.5" fill="var(--muted)">例: 在庫は販売・生産・店舗の 3 つが</text>
  <text x="744" y="424" font-size="9.5" fill="var(--muted)">見るため、どれか 1 つの中に置けない</text>
  <text x="744" y="446" font-size="9.5" fill="var(--warn)">どこを MDM に上げるかが Q-40</text>
  <rect x="36" y="502" width="1008" height="88" rx="11" fill="var(--bg3)" stroke="var(--accent)" stroke-dasharray="6 5"/>
  <text x="54" y="526" font-size="11.5" font-weight="700" fill="var(--text)">MDM の線引きが、この製品の設計そのもの</text>
  <text x="54" y="546" font-size="10" fill="var(--muted)">・ERP 側と HCM 側で同じものを別々に持つと、「全データを保有」は名乗れない</text>
  <text x="54" y="563" font-size="10" fill="var(--muted)">・マスタは分かりやすいが、トランザクションのどこを共通化するかが難しい（在庫・受注と仕訳の対応など）</text>
  <text x="54" y="580" font-size="10" fill="var(--muted)">・上げすぎると各アプリが身動きできず、上げ足りないと統合が成立しない</text>
</svg>

<!-- /diagram:a-03 -->

> **MDM にはマスタだけでなくトランザクションも入ります。** ここが見落とされやすい箇所です。
> 所属部署・会社・社員番号のようなマスタは分かりやすいのですが、
> **在庫情報のように複数アプリが見るトランザクション**も共通化が要ります。
> 在庫は販売・生産・店舗の 3 つが見るため、**どれか 1 つの中には置けません**。

**MDM の線引きがこの製品の設計そのものです。** 上げすぎると各アプリが身動きできず、
上げ足りないと統合が成立しません（Q-40）。

---

## 4. 未決と、全体図（§1）のどこに効くか

| 未決 | 図のどこ | 決まらないと |
|---|---|---|
| Q-20 インフラ（AWS / Vercel） | 中央下の破線 | **他のほぼ全部が決まらない** |
| Q-03 テナント分離 | 横断の「テナント分離」 | DB 構成とバックアップ単位が決まらない |
| Q-02 全データ保有の持ち方 | ハブの PostgreSQL | スキーマ設計が始まらない |
| Q-32 DWH | 分析基盤の破線 | 分析側が組めない |
| Q-01 顧客改修の線引き | 左下の破線 | データモデルを固定できない |
| Q-29 / Q-30 既存アプリ | 左の成熟度バッジ（ベータ版 / PoC） | 統合か連携かでアダプタの重さが変わる |

---

## 5. このドキュメントで確認していないこと

1. **§1 の図は、台帳で未決の 2 点（Q-02 マスタの持ち方 / Q-29 既存販売管理の実態）を確定として描いている**。オーナー発言が根拠で、台帳側と揃えていない
2. §2 の成熟度（ほぼ完成 / ベータ版 / PoC）は**オーナーからの聞き取り**で、実物のコード・画面・データを見ていない
3. **店舗管理、会計 / 経費 / 明細発行の状況は未確認**（Q-31 / Q-39）
4. §3 の MDM に入れる範囲（どのトランザクションまで共通化するか）は**線引きしていない**（Q-40）
5. 本書は 2026-12-10 に PJ 運営ガイドから**移設しただけ**で、内容の再検証はしていない

---

## 関連

- [ビジネスアーキテクチャ](01-business.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [データアーキテクチャ](04-data.md)
- [データ管理の将来像](05-data-future.md)
- [AI 駆動開発の将来像](06-ai-driven-future.md)
- [PJ 運営ガイド](../pj-operation-guide.md)
- [未決事項台帳](../open-questions.md)
- [図の棚卸し（5W2H）](../diagram-inventory.md)
