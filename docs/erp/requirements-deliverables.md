# 要件定義で必要な成果物一覧

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 成果物一覧（要件定義フェーズ） |
| 対象 | GrowthNow（データドリブン ERP） |
| 締切 | 2027-01-31（要件定義・概要設計まで） |
| 前提 | **案件は未確定。** 特定顧客向けではなく自社製品の要件定義 |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は段階（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="46" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="2">段階</text>
  <text x="46" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">入力</text>
  <text x="46" y="210" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">計画</text>
  <text x="46" y="306" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">基準</text>
  <text x="46" y="460" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">状態</text>
  <text x="46" y="574" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">成果</text>
  <path d="M372.0,80 H656.0 A8,8 0 0 1 664.0,88 V131 C580.0,149 448.0,117 364.0,131 V88 A8,8 0 0 1 372.0,80 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M365.0,106 H663.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">GrowthNow ブループリント</text>
  <text x="514.0" y="122" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">画像 PDF・テキスト層なし / 目視で書き起こし</text>
  <line x1="514.0" y1="146" x2="514.0" y2="172" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M372.0,176 H656.0 A8,8 0 0 1 664.0,184 V227 C580.0,245 448.0,213 364.0,227 V184 A8,8 0 0 1 372.0,176 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M365.0,202 H663.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">プログラム計画</text>
  <text x="514.0" y="218" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">読解・外部 IF・論点・スケジュール</text>
  <line x1="514.0" y1="242" x2="514.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="792.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="236.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="514.0" y1="256" x2="514.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="792.0" y1="256" x2="792.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M126,278 H346 A8,8 0 0 1 354,286 V379 C287.9,397 184.1,365 118,379 V286 A8,8 0 0 1 126,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M119,304 H353" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="236.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PJ 運営ガイド</text>
  <text x="236.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう進めるか</text>
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・ゲート・完了判定</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V379 C565.9,397 462.1,365 396,379 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">インプリメント設計</text>
  <text x="514.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう作るか</text>
  <text x="514.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">仕組み 28 項目・標準化</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V319 C843.9,337 740.1,305 674,319 V286 A8,8 0 0 1 682,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">成果物一覧</text>
  <text x="792.0" y="320" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">文書 33 件 / 1 月必須 18</text>
  <rect x="850" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="880" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V379 C843.9,397 740.1,365 674,379 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">図の棚卸し</text>
  <text x="792.0" y="380" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 27 件 / 1 月必須 18</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 28 / 決定 6</text>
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
  <text x="263.0" y="630.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">合意・投資判断・開発指示</text>
  <line x1="416" y1="608" x2="476" y2="608" stroke="var(--accent2)" stroke-width="2.4" marker-end="url(#ah)"/>
  <text x="446" y="598" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">の内容を受けて</text>
  <path d="M502,558 H776 A8,8 0 0 1 784,566 V629 C702.8,647 575.2,615 494,629 V566 A8,8 0 0 1 502,558 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M497,563 H771 A8,8 0 0 1 779,571 V634 C697.8,652 570.2,620 489,634 V571 A8,8 0 0 1 497,563 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" opacity=".55"/>
  <path d="M492,568 H766 A8,8 0 0 1 774,576 V639 C692.8,657 565.2,625 484,639 V576 A8,8 0 0 1 492,568 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M485,594 H773" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="629.0" y="586" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">概要設計書（文書群）</text>
  <text x="629.0" y="614" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">アーキ方針 / データモデル / テナント / 移行</text>
  <text x="629.0" y="630.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">方式を決める</text>
  <rect x="800" y="568" width="126" height="60" rx="10" fill="none" stroke="#ef4444" stroke-dasharray="4 3" stroke-width="1.6"/>
  <text x="863" y="594" text-anchor="middle" font-size="12.5" font-weight="700" fill="#ef4444">2027-01-31</text>
  <text x="863" y="613" text-anchor="middle" font-size="10.5" fill="var(--muted)">両方の締切</text>
  <text x="446" y="672" text-anchor="middle" font-size="10.5" fill="var(--muted)">どちらも 1 冊ではない。章ごとに版を切り、要件が固まった章から設計へ送る</text>
</svg>

<!-- /diagram:o-01 -->

本書は右の「何を出すか」にあたります。図で出すものは[図の棚卸し](diagram-inventory.md)が受け持ちます。

---

## 0. なぜ先に一覧を作るか

要件定義書は 1 冊ではありません。**読み手が 3 種類いて、必要な粒度が違う**ためです。

| 読み手 | 知りたいこと | 粒度 |
|---|---|---|
| **社内合意** | 何を作るのか、何を作らないのか | 範囲と境界 |
| **投資判断** | いくらかけて、いつ、いくら返るのか | 数字と根拠 |
| **開発指示**（概要設計へ） | どう作るのか | 機能・データ・IF |

1 冊に混ぜると、投資判断者には細かすぎ、開発者には粗すぎる文書になります。**先に成果物を割り、それぞれの読み手を決める**のが本一覧の目的です。

---

## 1. 成果物一覧

凡例 — **必須度**: ◎ 1 月必須 / ○ 1 月に素案 / △ 2 月以降
**読み手**: 合=社内合意 / 投=投資判断 / 開=開発指示

### A. 企画・投資判断

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| A-1 | 事業背景・目的 | なぜ作るのか。ブループリントの文章化 | 合 投 | ◎ |
| A-2 | ターゲット市場・顧客像 | 233 万社のどこを狙うのか | 合 投 | ◎ |
| A-3 | 競合比較表 | D365(BC) / 現状クラウド / kintone / 国産会計クラウド | 合 投 | ◎ |
| A-4 | **価格・収益モデルと根拠** | @8,000 円を正当化する価値の定義 | 投 | ◎ |
| A-5 | 目標と達成シナリオ | 120 億/5 年を分解（新規 / 単価向上 / 移行） | 投 | ◎ |
| A-6 | 開発費・要員・期間の概算 | 投資判断の分母 | 投 | ○ |
| A-7 | プロダクトロードマップ | どの順で出すか。MVP の定義 | 合 投 開 | ◎ |

> **A-4 と A-5 は要件ではありませんが、要件の優先順位を決める根拠になります。** 「単価 20 倍」が既存顧客の引き上げなら移行機能が最優先、新規開拓なら導入の軽さが最優先で、作る順番が変わります。

### B. 業務要件

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| B-1 | **スコープ定義（対象 / 対象外）** | 境界の明示。これが無いと際限なく広がる | 合 開 | ◎ |
| B-2 | 業務一覧（会計 / HCM・GW / 勤怠 / 経費 / 明細） | ERP 全体像の把握 | 合 開 | ◎ |
| B-3 | To-Be 業務フロー（主要シナリオ） | O2C / P2P / 月次決算 / 給与サイクル | 開 | ○ |
| B-4 | **法令要件一覧** | 電帳法・インボイス・労基・社保。**後から足せない** | 合 開 | ◎ |
| B-5 | 帳票・画面一覧 | 作る量の見積もり根拠 | 開 投 | △ |
| B-6 | 用語集（ユビキタス言語） | 業務用語と技術用語の対応表 | 合 開 | ○ |

### C. 機能要件

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| C-1 | 機能一覧（FBS） | 機能の網羅と階層 | 合 開 投 | ◎ |
| C-2 | ユースケース / ユーザーストーリー | 誰が何をするか | 開 | ○ |
| C-3 | **権限・ロール定義** | 職務分離。会計では統制要件そのもの | 開 | ○ |
| C-4 | **概念データモデル** | 「全データを保有」の実体 | 開 | ◎ |
| C-5 | **外部 IF 一覧**（済） | 内部 8 / 外部 11 / 商流 3。[プログラム計画 §2](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) | 開 | ◎ |
| C-6 | **アプリ改修機構の要件**（キントーン化） | 顧客がどこまで変えられるかの線引き | 合 開 | ◎ |
| C-7 | 組み込み分析の要件 | 「BI 不要」の水準。指標定義の置き場所 | 合 開 | ◎ |

### D. 非機能要件

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| D-1 | 非機能要求一覧 | IPA 非機能要求グレードを下敷きにする | 開 投 | ○ |
| D-2 | **マルチテナント要件** | 分離水準。後から変えられない | 開 | ◎ |
| D-3 | セキュリティ・監査要件 | 監査証跡、アクセス制御 | 開 合 | ○ |
| D-4 | 性能・規模要件 | 830 社 / 18 万 Lic を前提にした規模感 | 開 | ○ |
| D-5 | 移行要件 | 現行レガシーからの AX マイグレーション | 開 投 | ○ |
| D-6 | 運用・保守要件 | 法改正対応のランニング含む | 投 開 | △ |

### E. 方式・前提

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| E-1 | アーキテクチャ方針 | 概要設計への橋渡し | 開 | ◎ |
| E-2 | 技術スタック前提 | AWS or Vercel / Next.js / Claude Code × GitHub | 開 | ◎ |
| E-3 | **AI 駆動開発の標準** | [別紙](system-implementation-design.md)。Skill/Subagent/Plugin/Memory | 開 | ◎ |
| E-4 | ドキュメント運用ルール | HTML と MS365 の使い分け | 合 開 | ◎ |

### F. 管理

| ID | 成果物 | 目的 | 読み手 | 必須度 |
|---|---|---|---|---|
| F-1 | **未決事項台帳** | [別紙](open-questions.md)。D6 の指示による | 合 開 投 | ◎ |
| F-2 | 前提・制約一覧 | 要件が成立する条件 | 合 開 | ○ |
| F-3 | WBS・体制図 | 誰がいつ何をやるか | 合 投 | ○ |
| F-4 | 変更管理ルール | 要件が動いたときの手続き | 合 | △ |

---

## 2. 集計

| 必須度 | 件数 |
|---|---|
| ◎ 1 月必須 | **18** |
| ○ 1 月に素案 | 11 |
| △ 2 月以降 | 4 |
| 合計 | **33** |

**実働約 7 週で ◎ 18 件です。** 単純割りで週 2.6 件。A 系（企画・投資判断）は笹尾さん単独では決められないものが多いため、**12 月中に判断を仰ぐ段取りを先に組む**必要があります。

---

## 3. 文書への束ね方（案）

33 件を 33 ファイルにすると読めないので束ねます。ただし **1 件 = 1 冊ではありません。**

### 3.1 要件定義書も概要設計書も「文書群」である

**どちらも 1 冊の本ではなく、章ごとに版を切る文書の集まりです。** そして両者には順序があります。

```
要件定義書（文書群）              概要設計書（文書群）
  業務要件                          アーキテクチャ方針
  機能要件        ── 内容を受けて →  データモデル
  非機能要件                        マルチテナント方式
  外部 IF 要件                      外部 IF 設計
                                    移行方式
```

これを 1 冊扱いにすると次の 2 つが起きます。

| 1 冊扱いにすると | 実際に困ること |
|---|---|
| 全章が揃うまで設計に進めない | **7 週しかないのに直列になる** |
| 版が 1 つしか切れない | どの章が確定済みかを区別できない |

**固まった章から順に設計へ送る**のが前提です。7 週で全章を同時に確定させるのは現実的ではありません。

### 3.2 束ね方

| 文書群 | 含む成果物 | 読み手 | 形式 |
|---|---|---|---|
| **① 企画・投資判断** | A-1〜A-7 | 合意・投資判断 | **MS365（PowerPoint）** |
| **② 要件定義書（複数）** | B-1〜B-6 / C-1〜C-7 / D-1〜D-6 / F-2 | 合意・開発 | **MD 原本 → Word** |
| **③ 概要設計書（複数）** | ②を受けて作成 | 開発 | **MD 原本 → Word** |
| **④ 方式・標準** | E-1〜E-4 | 開発 | **HTML**（Git 管理） |
| **⑤ 未決事項台帳** | F-1 | 全員 | **HTML**（随時更新） |

### 3.3 章ごとの版の切り方

| 版 | 意味 | 設計へ送ってよいか |
|---|---|---|
| v0.x | 書きかけ | 送らない |
| **v0.5** | **内容は固まったが未決が残る** | **送ってよい。未決を明記すること** |
| v1.0 | 未決も解消 | 送ってよい |

> **v0.5 を設けるのが肝です。** v1.0 を待つと 1 月に設計へ入れません。未決を抱えたまま送り、
> 何が未決かを [未決事項台帳](open-questions.md) で追える状態にします。

## 4. HTML と MS365 の使い分け

| 観点 | HTML（GitHub Pages） | MS365 |
|---|---|---|
| 向く文書 | 技術文書、標準、台帳、更新が頻繁なもの | 承認が要る文書、社外提示、押印・版管理が商習慣のもの |
| 差分管理 | Git で行単位 | 変更履歴機能（粒度は粗い） |
| 同時編集 | 不可（PR 経由） | 可 |
| AI との相性 | **高い**（MD が原本） | 低い（バイナリ） |
| 検索・リンク | 高い | 低い |

**方針案**: 原本は Markdown で Git に置き、HTML を自動生成する。MS365 が要る文書は、**その Markdown から書き出す**（手で二重管理しない）。

> **ただし、Markdown → Word/PowerPoint の自動変換は未検証です。** 社内フォーマット（表紙・改訂履歴・承認欄）が決まっていれば、変換は現実的ではない可能性があります。**未決事項 Q-12 として台帳に載せました。**

---

## 5. この一覧で確認していないこと

1. **社内の要件定義書フォーマットを確認していない**。標準テンプレート・承認フローがあれば本一覧の束ね方（§3）は変わる
2. 投資判断の決裁プロセス（誰が、どの数字を見て決めるか）を**聞いていない**
3. IPA 非機能要求グレードを下敷きにする前提で書いたが、**社内でその慣行があるかは未確認**
4. 必須度 ◎ 18 件の工数を**見積もっていない**。「7 週で足りるか」は答えられていない
5. 既存の社内資料（他のブループリント・議事録・企画書）の有無を**確認していない**

---

## 関連

- [未決事項台帳](open-questions.md)
- [システムインプリメント設計](system-implementation-design.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
