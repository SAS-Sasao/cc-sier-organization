# 成果物一覧 — 要件定義までと要件定義から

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
| 更新日 | 2026-12-16 |
| 前提 | **案件は未確定。** 特定顧客向けではなく自社製品の要件定義 |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |

---

### 文書の立ち位置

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
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・進め方・管理の各章</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">アーキテクチャシリーズ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体像ほか 7 本。製品の構造</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 1 本 + 10 本。開発の仕組み</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
  <rect x="850" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="880" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-05 図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 88 件 / 実装済み 69</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-04 未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 38・確認中 1 / 決定 21</text>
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

本書は右の「何を出すか」にあたる。図で出すものは[図の棚卸し](diagram-inventory.md)が受け持つ。

---

本書は **§1 要件定義までに作るもの（事前整理）**と **§2 要件定義から作るもの**の 2 つの表である（1/31 が何の期限かは決定 D-10）。各成果物に、受け持つ文書（凡例）と状態を付けている。

## 凡例（ID・タグ・記号）

<details class="legend" open>
<summary>凡例 — 文書 ID・成果物 ID・タグ・記号</summary>

ERP の文書と成果物には、次の ID とタグを付けている。**同じ凡例を [ERP トップ](index.html) にも載せている。**

**文書 ID**（ファイル名は変えず、各文書の冒頭の表とカードに出す）

| 接頭辞 | 意味 | 範囲 | 置き場所 |
|---|---|---|---|
| **PM** | PJ 運営（Project Management）。計画・台帳・一覧 | `PM-01` PJ 運営ガイド / `PM-02` 事前整理の計画 / `PM-03` 成果物一覧 / `PM-04` 未決事項台帳 / `PM-05` 図の棚卸し / `PM-06` 改版履歴 / `PM-07` 確認事項一覧 | `docs/erp/` 直下 |
| **AR** | アーキテクチャ（ARchitecture）。ERP 製品をどう作るか | `AR-00`〜`AR-06` | `architecture/` |
| **AI** | AI 駆動開発。開発の仕組み（インプリメント設計） | `AI-00` 親 / `AI-01`〜`AI-10` サブ | `system-implementation-design.md` と `implementation/` |
| **LB** | 学習（ERP 入門。Learning Basics）。番号はファイル名の番号と同じ | `LB-00`〜`LB-60` | `basics/` |

AI 駆動開発の将来像（`AR-06`）は、置き場所はアーキテクチャだが、領域のタグは「AI 駆動開発」である。

**タグ**

| タグ | 値 | 意味 |
|---|---|---|
| 領域 | ERP 製品 / AI 駆動開発 / PJ 運営 / 学習 | 何についての文書か |
| 段階 | 事前整理 / 要件定義 / 概要設計 / 常設 | いつ作る・使うか。常設は段階を問わず使い続けるもの（台帳・運営・学習） |
| 成果物 | A-1〜G-5 | 本書の成果物のうち、その文書が受け持つ（材料になる）もの。**本書 §1・§2 の「材料・受け持つ文書」列が正本**で、各文書のタグはそこから逆に書き出す（L0 の検査 I で突き合わせる）。**学習（LB）の文書に付くタグは材料の意味で、その文書が成果物そのものではない** |

**成果物 ID**: A 企画・投資判断 / B 業務要件 / C 機能要件 / D 非機能要件 / E 方式・前提 / F 管理 / G 概要設計（案）

**ほかの ID**（紛れやすいもの）

| ID | 意味 | 例 |
|---|---|---|
| Q-NN | 未決事項（[未決事項台帳](open-questions.md)） | Q-40 |
| D-NN | 決定事項（未決事項台帳 §2） | D-10 |
| N + 番号 | 文書の中で挙げた、未決事項台帳に未起票の論点（ハイフンなし） | N21 |
| 図 ID | 図の棚卸しの ID。**2 桁で書く**（A-01、O-01） | A-16 |

> **図の A-01 と成果物の A-1 は別物である。** 図はアーキテクチャ図（A-01〜）、成果物は企画（A-1〜）。図 ID は 2 桁、成果物 ID は 1 桁で区別する。

**状態**: ✅ 済 / 🟡 叩き台・材料となる文書あり / ⚪ 未着手
**読み手**: 合 = 社内合意 / 投 = 投資判断 / 開 = 開発指示
**旧必須度**: 1/31 の意味の決定（D-10）より前の、1 月の必須度。◎ 1 月必須 / ○ 1 月に素案 / △ 2 月以降

</details>

---

## 0. なぜ先に一覧を作るか

要件定義書は 1 冊ではない。**読み手が 3 種類いて、必要な粒度が違う**ためである。

| 読み手 | 知りたいこと | 粒度 |
|---|---|---|
| **社内合意** | 何を作るのか、何を作らないのか | 範囲と境界 |
| **投資判断** | いくらかけて、いつ、いくら返るのか | 数字と根拠 |
| **開発指示**（概要設計へ） | どう作るのか | 機能・データ・IF |

1 冊に混ぜると、投資判断者には細かすぎ、開発者には粗すぎる文書になる。**先に成果物を割り、それぞれの読み手を決める**のが本一覧の目的である。

---

## 1. 要件定義までに作る成果物（事前整理 〜1/29）

2 月に要件定義を始めるために、**1/29 までに素案（または線引きだけ）を揃えるもの**。ここで作るのは素案で、**確定させるのは要件定義・概要設計**である。週ごとの段取りは [事前整理の計画](pre-project-plan.md) にある。

<!-- deliverables:pre -->
| ID | 成果物 | 目的 | 読み手 | 事前整理での到達 | 材料・受け持つ文書 | 状態 | 旧必須度 |
|---|---|---|---|---|---|---|---|
| A-1 | 事業背景・目的 | なぜ作るのか。ブループリントの文章化 | 合 投 | 素案 | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)（ID なし・組織の決定記録） | 🟡 | ◎ |
| A-2 | ターゲット市場・顧客像 | 233 万社のどこを狙うのか（D-16 で決定: 既存顧客はアップセル、新規は AX 系から。社数は未調査） | 合 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| A-3 | 競合比較表 | D365(BC) / 現状クラウド / kintone / 国産会計クラウド | 合 投 | 素案 | [ERP 入門「世の中の ERP と GrowthNow の差別化」](basics/06-erp-landscape.md)（`LB-06`） | 🟡 | ◎ |
| A-4 | **価格・収益モデルと根拠** | @8,000 円を正当化する価値の定義（Q-14: その価値は何か・Q-41: 課金単位は何か） | 投 | 素案（価格の試算） | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| A-5 | 目標と達成シナリオ | 120 億/5 年を分解（新規 / 単価向上 / 移行） | 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ◎ |
| A-6 | 開発費・要員・期間の概算 | 投資判断の分母。開発費と運用費の両方 | 投 | 試算 | — | ⚪ | ○ |
| A-7 | プロダクトロードマップ | どの順で出すか。MVP の定義 | 合 投 開 | 素案（MVP の範囲） | — | ⚪ | ◎ |
| A-8 | ブランディング素案 | 約束する価値・名前・トーン | 合 投 | 素案 | — | ⚪ | ○ |
| A-9 | マーケティング素案 | 誰にどう届けるか | 合 投 | 素案 | [ビジネスアーキテクチャ](architecture/01-business.md)（`AR-01`） | 🟡 | ○ |
| B-1 | **スコープ定義（対象 / 対象外）** | 境界の明示。これが無いと際限なく広がる | 合 開 | 対象・対象外の線だけ | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)の対象 4 領域（ID なし・組織の決定記録）・[アーキテクチャ全体像](architecture/00-overview.md)（`AR-00`） | 🟡 | ◎ |
| C-4 | **概念データモデル** | 「全データを保有」の実体 | 開 | 叩き台 | [データモデル](architecture/04-data.md)（`AR-04`）・[データの置き場所と管理](architecture/05-data-future.md)（`AR-05`） | 🟡 | ◎ |
| C-5 | **外部 IF 一覧** | 内部 8 / 外部 11 / 商流 3 | 合 開 | 済 | [プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)§2（ID なし・組織の決定記録） | ✅ | ◎ |
| D-2 | **マルチテナント要件** | 分離水準。後から変えられない | 開 | 方式の候補だけ | [ERP 入門「全データ保有とマルチテナント」](basics/05-data-tenant.md)（`LB-05`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`）・データモデル（`AR-04`）・[インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md)（`AI-05`） | 🟡 | ◎ |
| E-1 | アーキテクチャ方針 | 概要設計への橋渡し | 開 | ブループリント | アーキテクチャ全体像（`AR-00`）・[システム構成](architecture/02-system.md)（`AR-02`）・データモデル（`AR-04`）・データの置き場所と管理（`AR-05`） | 🟡 | ◎ |
| E-2 | 技術スタック前提 | 本番 AWS・PoC は Vercel（D-12 で決定）/ 画面は TypeScript（枠組みは未決）/ Claude Code × GitHub | 開 | 前提の素案 | システム構成（`AR-02`）・インフラ構成（`AR-03`） | 🟡 | ◎ |
| E-3 | **AI 駆動開発の方式**（インプリメント設計） | 開発の仕組みの全体。どこで何を AI に任せるか | 開 | 素案 | [システムインプリメント設計](system-implementation-design.md)（`AI-00`）・[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md)（`AI-02`）・インプリメント設計「プロダクトの標準」（`AI-05`）・[インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`）・[インプリメント設計「BDD のループ」](implementation/09-bdd-loop.md)（`AI-09`）・[インプリメント設計「ハーネスの知見集」](implementation/10-harness-lessons.md)（`AI-10`）・[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)（`AR-06`） | 🟡 | ◎ |
| E-4 | ドキュメント運用ルール | HTML と MS365 の使い分け | 合 開 | 素案 | [PJ 運営ガイド](pj-operation-guide.md)（`PM-01`）§6・本書（`PM-03`）§5・[インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md)（`AI-06`） | 🟡 | ◎ |
| E-5 | **AI 駆動開発標準** | 使うツールと機能の標準化。Skill / Subagent / Memory / Plugin の作り方と置き場所 | 開 | 素案（章 3・4・6・7） | システムインプリメント設計（`AI-00`）・[インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md)（`AI-01`）・インプリメント設計「エージェントチームとハーネス」（`AI-08`） | 🟡 | ◎ |
| E-8 | **アーキテクチャ全体図（ブループリント）** | 正本の所在・連携方式・ゾーン構成 | 合 開 | ブループリント | アーキテクチャ全体像（`AR-00`） | 🟡 | ◎ |
| F-1 | **未決事項台帳** | 何が決まっていないか | 合 開 投 | 期限の引き直し（N24: 期限切れ・期限間近の 29 件の期限を引き直すか） | [未決事項台帳](open-questions.md)（`PM-04`） | 🟡 | ◎ |
| F-2 | 前提・制約一覧 | 要件が成立する条件 | 合 開 | 素案 | — | ⚪ | ○ |
<!-- /deliverables:pre -->

> **B-4 法令要件は §2 に置いた。** 電子帳簿保存法・インボイスは「後から足せない」ため旧必須度は ◎ だが、事前整理では**対応水準の論点（Q-04）を未決事項台帳に残すところまで**とし、中身は 2 月の業務要件で書く。

> **E-3 と E-5 の違い**: E-3 は開発の仕組み全体の**方式**（どこで何を AI に任せるか。システムインプリメント設計が親）、E-5 は使うツールの**標準**（Skill・Subagent などの作り方と置き場所。インプリメント設計「AI 駆動開発の環境」）。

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
| D-5 | 移行要件 | 現行レガシーからの AX マイグレーション | 開 投 | 要件定義 | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`）§7（マイグレのチームの受け持ちとデータ移行の印） | ⚪ | ○ |
| D-6 | 運用・保守要件 | 法改正対応のランニング含む | 投 開 | 要件定義 | — | ⚪ | △ |
| E-6 | **GitHub 運用標準** | リポジトリ構成・ブランチ・権限・PR・Actions・Pages | 開 | 要件定義 | [インプリメント設計「GitHub」](implementation/03-github.md)（`AI-03`） | 🟡 | ○ |
| E-7 | **クラウド標準（AWS / Vercel）** | 環境構成・IaC・命名・ネットワーク・監視・コスト管理 | 開 | 要件定義 | [インプリメント設計「クラウド」](implementation/04-cloud.md)（`AI-04`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`） | 🟡 | ○ |
| F-3 | WBS・体制図 | 誰がいつ何をやるか（2 月の PJ 計画） | 合 投 | 要件定義 | [事前整理の計画](pre-project-plan.md)（`PM-02`。事前整理の分）・[PJ 運営ガイド](pj-operation-guide.md)（`PM-01`）§2 | 🟡 | ○ |
| F-4 | 変更管理ルール | 要件が動いたときの手続き | 合 | 要件定義 | — | ⚪ | △ |
<!-- /deliverables:rd -->

> **E-6・E-7 は 2 月以降に書く**が、材料（インプリメント設計「GitHub」「クラウド」）は事前整理の間にある。E-6 は章 1・2（ブランチ運用 / コミット・PR 規約）から、E-7 は Q-20（インフラ）が D-12（本番 AWS・PoC は Vercel）で決まったため、章 1〜3 を書ける。E-5 は §1（事前整理で素案）。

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

章 1・2 が実質 ◎、章 5〜7 は 2 月以降でも可。本リポジトリの `.claude/rules/git-workflow.md` から流用できる。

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
**章 1 は Q-20 そのもの**（D-12 で決定: 本番 AWS・PoC は Vercel）で、[システム構成](architecture/02-system.md) §3 に「データ層は AWS 一本を推奨」という材料がある。

</details>

### 2.2 概要設計で作る（案）

要件定義を受けて方式を決める文書。G-1〜G-3 はフェーズ × 成果物（図 R-03）の概要設計の列（論理データモデル・外部 IF 設計・アーキテクチャ方針）、G-4・G-5 はドキュメント立ち位置（図 O-01）の概要設計書の箱（テナント・移行）に対応する。名前と範囲は案で、2 月の PJ 計画で見直す。

<!-- deliverables:bd -->
| ID | 成果物 | 目的 | 読み手 | 段階 | 材料・受け持つ文書 | 状態 | 旧必須度 |
|---|---|---|---|---|---|---|---|
| G-1 | 論理データモデル（案） | C-4 を受けた共通マスタ・テナント方式 | 開 | 概要設計 | [データモデル](architecture/04-data.md)（`AR-04`） | 🟡 | — |
| G-2 | 外部 IF 設計（案） | C-5 を受けた項目・電文・エラー処理 | 開 | 概要設計 | — | ⚪ | — |
| G-3 | アーキテクチャ方針・確定版（案） | E-1・E-8 の確定。サービス HUB の方式（未決 N21）を含む | 開 | 概要設計 | [アーキテクチャ全体像](architecture/00-overview.md)（`AR-00`）・[システム構成](architecture/02-system.md)（`AR-02`）・[インフラ構成](architecture/03-infrastructure.md)（`AR-03`）・[データの置き場所と管理](architecture/05-data-future.md)（`AR-05`） | 🟡 | — |
| G-4 | テナント分離方式（案） | D-2 を受けた分離の実装方式 | 開 | 概要設計 | [ERP 入門「全データ保有とマルチテナント」](basics/05-data-tenant.md)（`LB-05`）・データモデル（`AR-04`）・[インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md)（`AI-05`） | 🟡 | — |
| G-5 | 移行方式（案） | D-5 を受けた移行の手順と順番 | 開 | 概要設計 | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md)（`AI-08`）§7（移行の方式・対応表・現新比較） | ⚪ | — |
<!-- /deliverables:bd -->

---

## 3. 集計

表から数えた値（生成時に数えている）。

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

45 件を 45 ファイルにすると読めないので束ねる。ただし **1 件 = 1 冊ではない。**

### 4.1 要件定義書も概要設計書も「文書群」である

**どちらも 1 冊の本ではなく、章ごとに版を切る文書の集まりである。** そして両者には順序がある。**要件定義書の章が固まってから、その章を受けて概要設計書の章を書く**（§4.2 の図）。

これを 1 冊扱いにすると次の 2 つが起きる。

| 1 冊扱いにすると | 実際に困ること |
|---|---|
| 全章が揃うまで設計に進めない | **期間（2 月以降。F-3 で決める）を全部直列に使ってしまう** |
| 版が 1 つしか切れない | どの章が確定済みかを区別できない |

**固まった章から順に設計へ送る**のが前提である。全章を同時に確定させるのは現実的ではない。

### 4.2 フェーズ × 成果物

**どのフェーズで作るか**と**何に依存するか**を 1 枚で示す。

<!-- diagram:r-03 -->

<svg viewBox="0 0 1182 776" role="img" aria-label="フェーズと成果物の対応図。横軸が企画・業務要件・システム要件・概要設計・詳細設計の 5 フェーズ、縦軸が企画・業務・システム・データ・外部 IF・方式標準・管理の 7 系統。矢印は依存の向きを示し、標準ドキュメントと管理ドキュメントは全フェーズにまたがる帯で表している。" style="width:100%;height:auto;min-width:min(100%,969px);max-width:1182px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="arER3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker></defs>
  <defs>
  <marker id="arR3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAR3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWR3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNR3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shR3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlR3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAR3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="26" font-size="14" font-weight="700" fill="var(--text)">フェーズ × 成果物</text>
  <text x="20" y="44" font-size="10" fill="var(--muted)">矢印は「これが決まらないと次が書けない」向き。成果物名は正式決定前の呼び名</text>
  <rect x="176" y="56" width="190" height="30" rx="8" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="271.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">企画</text>
  <rect x="374" y="56" width="190" height="30" rx="8" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="469.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">業務要件</text>
  <line x1="370" y1="90" x2="370" y2="672" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <rect x="572" y="56" width="190" height="30" rx="8" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="667.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">システム要件</text>
  <line x1="568" y1="90" x2="568" y2="672" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <rect x="770" y="56" width="190" height="30" rx="8" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="865.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">概要設計（基本設計）</text>
  <line x1="766" y1="90" x2="766" y2="672" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <rect x="968" y="56" width="190" height="30" rx="8" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="1063.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">詳細設計へ</text>
  <line x1="964" y1="90" x2="964" y2="672" stroke="var(--border2)" stroke-dasharray="2 6" opacity=".7"/>
  <text x="96.0" y="76" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="1">成果物の系統 ↓</text>
  <rect x="20" y="100" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--accent2)" stroke-width="1.6"/>
  <rect x="20" y="100" width="5" height="64" rx="2.5" fill="var(--accent2)"/>
  <text x="38" y="138.0" font-size="12" font-weight="700" fill="var(--text)">企画・投資判断</text>
  <rect x="20" y="184" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="20" y="184" width="5" height="64" rx="2.5" fill="var(--accent)"/>
  <text x="38" y="222.0" font-size="12" font-weight="700" fill="var(--text)">業務</text>
  <rect x="20" y="268" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="20" y="268" width="5" height="64" rx="2.5" fill="var(--accent)"/>
  <text x="38" y="306.0" font-size="12" font-weight="700" fill="var(--text)">システム</text>
  <rect x="20" y="352" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="20" y="352" width="5" height="64" rx="2.5" fill="var(--accent)"/>
  <text x="38" y="390.0" font-size="12" font-weight="700" fill="var(--text)">データ</text>
  <rect x="20" y="436" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="20" y="436" width="5" height="64" rx="2.5" fill="var(--accent)"/>
  <text x="38" y="474.0" font-size="12" font-weight="700" fill="var(--text)">外部 IF</text>
  <rect x="20" y="520" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--ok)" stroke-width="1.6"/>
  <rect x="20" y="520" width="5" height="64" rx="2.5" fill="var(--ok)"/>
  <text x="38" y="558.0" font-size="12" font-weight="700" fill="var(--text)">方式・標準</text>
  <rect x="20" y="604" width="142" height="64" rx="9" fill="var(--bg4)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="20" y="604" width="5" height="64" rx="2.5" fill="var(--warn)"/>
  <text x="38" y="642.0" font-size="12" font-weight="700" fill="var(--text)">管理</text>
  <rect x="182" y="526" width="966" height="50" rx="10" fill="color-mix(in srgb,var(--ok) 8%,var(--bg3))" stroke="var(--ok)" stroke-dasharray="6 5"/>
  <text x="196" y="548" font-size="11.5" font-weight="700" fill="var(--text)">標準ドキュメント</text>
  <text x="196" y="564" font-size="10" fill="var(--muted)">AI 駆動開発標準 ／ GitHub 運用標準 ／ クラウド標準</text>
  <text x="752" y="556" text-anchor="end" font-size="9.5" fill="var(--ok)">全フェーズで使う</text>
  <rect x="182" y="610" width="966" height="50" rx="10" fill="color-mix(in srgb,var(--warn) 8%,var(--bg3))" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="196" y="632" font-size="11.5" font-weight="700" fill="var(--text)">管理ドキュメント</text>
  <text x="196" y="648" font-size="10" fill="var(--muted)">未決事項台帳 ／ PJ 運営ガイド ／ WBS・体制図</text>
  <text x="752" y="640" text-anchor="end" font-size="9.5" fill="var(--warn)">全フェーズで使う</text>
  <path d="M342,134.0 C369.0,134.0 369.0,218.0 396,218.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M540,218.0 C567.0,218.0 567.0,302.0 594,302.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M540,218.0 C567.0,218.0 567.0,386.0 594,386.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <text x="567.0" y="297.0" text-anchor="middle" font-size="8.5" fill="var(--muted)">法令要件</text>
  <path d="M738,302.0 C666.0,302.0 666.0,386.0 594,386.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M738,302.0 C666.0,302.0 666.0,470.0 594,470.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M738,386.0 C765.0,386.0 765.0,386.0 792,386.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M738,470.0 C765.0,470.0 765.0,470.0 792,470.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M936,386.0 C864.0,386.0 864.0,554.0 792,554.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M936,470.0 C864.0,470.0 864.0,554.0 792,554.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <path d="M936,554.0 C963.0,554.0 963.0,554.0 990,554.0" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arER3)"/>
  <rect x="198" y="106" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="271.0" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">企画書</text>
  <text x="271.0" y="145" text-anchor="middle" font-size="9" fill="var(--muted)">背景・市場・競合・価格・ロードマップ</text>
  <rect x="396" y="190" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="469.0" y="213" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">業務要件定義書</text>
  <text x="469.0" y="229" text-anchor="middle" font-size="9" fill="var(--muted)">業務一覧・業務フロー・法令要件</text>
  <rect x="594" y="274" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="667.0" y="297" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">システム要件定義書</text>
  <text x="667.0" y="313" text-anchor="middle" font-size="9" fill="var(--muted)">機能一覧・権限・非機能</text>
  <rect x="594" y="358" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="667.0" y="381" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">概念データモデル</text>
  <text x="667.0" y="397" text-anchor="middle" font-size="9" fill="var(--muted)">主要エンティティと関連</text>
  <rect x="792" y="358" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="865.0" y="381" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">論理データモデル</text>
  <text x="865.0" y="397" text-anchor="middle" font-size="9" fill="var(--muted)">共通マスタ・テナント方式</text>
  <rect x="594" y="442" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="667.0" y="465" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">外部 IF 一覧</text>
  <text x="667.0" y="481" text-anchor="middle" font-size="9" fill="var(--muted)">内部 8 / 外部 11 / 商流 3</text>
  <rect x="792" y="442" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="865.0" y="465" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">外部 IF 設計</text>
  <text x="865.0" y="481" text-anchor="middle" font-size="9" fill="var(--muted)">項目・電文・エラー処理</text>
  <rect x="792" y="526" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shR3)"/>
  <text x="865.0" y="549" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">アーキテクチャ方針</text>
  <text x="865.0" y="565" text-anchor="middle" font-size="9" fill="var(--muted)">全体図 A-01 の確定版</text>
  <rect x="990" y="526" width="146" height="50" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2.4" filter="url(#shR3)"/>
  <text x="1063.0" y="549" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">詳細設計・実装</text>
  <text x="1063.0" y="565" text-anchor="middle" font-size="9" fill="var(--muted)">ここから先</text>
  <rect x="20" y="694" width="1142" height="58" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="36" y="716" font-size="11" font-weight="700" fill="var(--text)">読み取り: 業務要件が決まらないと、システム要件もデータモデルも書けない。概念データモデルは 2 つのフェーズにまたがる</text>
  <text x="36" y="736" font-size="10" fill="var(--muted)">標準ドキュメントと管理ドキュメントは特定フェーズの成果物ではなく、全フェーズで参照・更新し続ける。だから帯で描いている</text>
</svg>

<!-- /diagram:r-03 -->

| # | 読み取り |
|---|---|
| 1 | **業務要件が決まらないと、システム要件もデータモデルも書けない。** ここが最上流 |
| 2 | **概念データモデルは 2 フェーズにまたがる。** システム要件で輪郭を決め、概要設計で論理モデルにする |
| 3 | **標準ドキュメントと管理ドキュメントは特定フェーズの成果物ではない。** 全フェーズで参照・更新し続ける |

<details>
<summary>詳細: 文書群への束ね方と読み手・形式</summary>

| 文書群 | 含む成果物 | 読み手 | 形式 |
|---|---|---|---|
| ① 企画・投資判断 | A-1〜A-9 | 合意・投資判断 | MS365（PowerPoint） |
| ② 要件定義書（複数） | B-1〜B-6 / C-1〜C-7 / D-1〜D-6 / F-2 | 合意・開発 | MD 原本 → Word |
| ③ 概要設計書（複数） | G-1〜G-5（案）。②を受けて作成 | 開発 | MD 原本 → Word |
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

**片方だけ先に決めると、もう片方で破綻する。** 未決事項台帳の **Q-01（改修の線引き）と Q-02（データの持ち方）は対で決める**。

</details>

### 4.3 章ごとの版の切り方

| 版 | 意味 | 設計へ送ってよいか |
|---|---|---|
| v0.x | 書きかけ（事前整理の素案はここ） | 送らない |
| **v0.5** | **内容は固まったが未決が残る** | **送ってよい。未決を明記すること** |
| v1.0 | 未決も解消 | 送ってよい |

> **v0.5 を設けるのが肝である。** v1.0 を待つと設計へ入れない。未決を抱えたまま送り、何が未決かを [未決事項台帳](open-questions.md) で追えるようにする。

## 5. HTML と MS365 の使い分け

| 観点 | HTML（GitHub Pages） | MS365 |
|---|---|---|
| 向く文書 | 技術文書、標準、台帳、更新が頻繁なもの | 承認が要る文書、社外提示、押印・版管理が商習慣のもの |
| 差分管理 | Git で行単位 | 変更履歴機能（粒度は粗い） |
| 同時編集 | 不可（PR 経由） | 可 |
| AI との相性 | **高い**（MD が原本） | 低い（バイナリ） |
| 検索・リンク | 高い | 低い |

**方針案**: 原本は Markdown で Git に置き、HTML を自動生成する。MS365 が要る文書は、**その Markdown から書き出す**（手で二重管理しない）。

> **Markdown → Word/PowerPoint の自動変換は未検証**（Q-12: 社内フォーマットを変換で再現できるか）。社内フォーマット（表紙・改訂履歴・承認欄）が決まっていれば、変換は現実的でない可能性がある。

---

## 関連

- [未決事項台帳](open-questions.md)
- [システムインプリメント設計](system-implementation-design.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
