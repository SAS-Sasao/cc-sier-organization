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

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は段階（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <path d="M372.0,80 H656.0 A8,8 0 0 1 664.0,88 V136 C580.0,145 448.0,127 364.0,136 V88 A8,8 0 0 1 372.0,80 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M365.0,106 H663.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">GrowthNow ブループリント</text>
  <text x="514.0" y="120" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">画像 PDF・テキスト層なし / 目視で書き起こし</text>
  <line x1="514.0" y1="146" x2="514.0" y2="172" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M372.0,176 H656.0 A8,8 0 0 1 664.0,184 V232 C580.0,241 448.0,223 364.0,232 V184 A8,8 0 0 1 372.0,176 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M365.0,202 H663.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">プログラム計画</text>
  <text x="514.0" y="216" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">読解・外部 IF・論点・スケジュール</text>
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
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">製品の構造 — 正本・連携・配置</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">インプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 + サブ 7 本・仕組み 33 項目</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">文書 34 件 / 1 月必須 20</text>
  <rect x="850" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="880" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 31 件 / 1 月必須 22</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 40 / 決定 9</text>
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

> **【2026-12-16 変更】1/31 の意味が変わりました（D-10）。** 1/31 は「要件定義・概要設計を出し終える締切」ではなく、**「2 月の PJ 開始時に要件定義を始められる状態にする期限」**です。
> 必須度（◎○△）は変えていません。**どれを事前整理で素案にし、どれを 2 月以降に書くか**は [事前整理の計画](pre-project-plan.md) §4 で振り分けました。A-8・A-9 を新しく足しています。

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
| **A-8** | **ブランディング素案**（2026-12-16 追加） | 誰に何を約束する製品か。名前の意味づけ・言葉づかい・タグライン | 合 投 | ○ |
| **A-9** | **マーケティング素案**（2026-12-16 追加） | 顧客への入口・伝える価値・価格の見せ方・最初の顧客の取り方 | 合 投 | ○ |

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
| **E-5** | **AI 駆動開発標準** | 使うツールと機能の標準化。Skill / Subagent / Memory / Plugin の作り方と置き場所 | 開 | ◎ |
| **E-6** | **GitHub 運用標準** | リポジトリ構成・ブランチ・権限・PR・Actions・Pages | 開 | ○ |
| **E-7** | **クラウド標準（AWS / Vercel）** | 環境構成・IaC・命名・ネットワーク・監視・コスト管理 | 開 | ○ |
| **E-8** | **アーキテクチャ全体図（ブループリント）** | 正本の所在・連携方式・ゾーン構成。[アーキテクチャ 全体像](architecture/00-overview.md) に初版あり | 合 開 | ◎ |


> **E-5〜E-7 は「作りながら決める」種類の文書です。** 案件が始まってから書くのでは遅く、
> 1 月の時点で**叩き台があること**が目的です。完成度より、**判断が必要な箇所が明示されていること**を優先します。

> **E-6 / E-7 は ○ です。** E-6 は章 1・2（ブランチ運用 / コミット・PR 規約）が実質 ◎ ですが、
> 章 5〜7（Actions / 権限 / Pages）は 2 月以降でも間に合います。
> E-7 はインフラが未決（Q-20）で、決まらないと中身の大半が書けません。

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
| 9 | Plugin 配布標準 | ○ |
| 10 | AI 実行コスト管理 | ○ |
| 11 | 確認していないこと | — |

**章 3・4・6・7 が核です。** 残りは 1 月時点で ○ まで落としてよい、という判断です。
既存の [インプリメント設計 01 AI 駆動開発の環境](implementation/01-claude-code.md) と重複させず、そこを参照します。

</details>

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
| 8 | 確認していないこと |

章 1・2 が実質 ◎、章 5〜7 は 2 月以降でも可。
本リポジトリの `.claude/rules/git-workflow.md` から流用できます。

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
| 7 | 確認していないこと |

章 0〜3 が実質 ◎、章 4〜6 は △。
**章 1 は Q-20 そのもの**で、[アーキテクチャ システム構成 §3](architecture/02-system.md) に
「データ層は AWS 一本を推奨」という材料があります。

</details>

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
| ◎ 1 月必須 | **22** |
| ○ 1 月に素案 | 15 |
| △ 2 月以降 | 3 |
| 合計 | **40** |

群ごとの内訳:

| 群 | 全件 | うち ◎ |
|---|---|---|
| A 企画・投資判断 | 9 | 6 |
| B 業務要件 | 6 | 3 |
| C 機能要件 | 7 | 5 |
| D 非機能要件 | 6 | 1 |
| E 方式・前提 | 8 | 6 |
| F 管理 | 4 | 1 |

> **【訂正 2026-12-08】** 以前ここに「33 件 / ◎ 18 / △ 4」と書いていましたが**誤り**でした。
> 表の行を数え直した結果が上記です。手で集計していたため、行を足したときに更新し損ねていました。
>
> **【追加 2026-12-09】** E 群に **E-5〜E-8 の 4 件**（AI 駆動開発標準 / GitHub 運用標準 /
> クラウド標準 / アーキテクチャ全体図）を追加しました。34 → 38 件。
>
> **【追加 2026-12-16】** A 群に **A-8 ブランディング素案・A-9 マーケティング素案**（どちらも ○）を追加しました。38 → 40 件。

**（2026-12-16 以前の見立て）実働約 7 週で ◎ 22 件です。** 単純割りで週 3.1 件。A 系（企画・投資判断）は笹尾さん単独では決められないものが多いため、**12 月中に判断を仰ぐ段取りを先に組む**必要があります。

---

## 3. 文書への束ね方（案）

38 件を 38 ファイルにすると読めないので束ねます。ただし **1 件 = 1 冊ではありません。**

### 3.1 要件定義書も概要設計書も「文書群」である

**どちらも 1 冊の本ではなく、章ごとに版を切る文書の集まりです。** そして両者には順序があります。



これを 1 冊扱いにすると次の 2 つが起きます。

| 1 冊扱いにすると | 実際に困ること |
|---|---|
| 全章が揃うまで設計に進めない | **7 週しかないのに直列になる** |
| 版が 1 つしか切れない | どの章が確定済みかを区別できない |

**固まった章から順に設計へ送る**のが前提です。7 週で全章を同時に確定させるのは現実的ではありません。

### 3.2 フェーズ × 成果物

**どのフェーズで作るか**と**何に依存するか**を 1 枚にしました。
以前は束ね方（§3.2）と紐づき（§3.4）で 2 枚に分けていましたが、
**別々に見ても判断できない**ので統合しています。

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
  <text x="865.0" y="565" text-anchor="middle" font-size="9" fill="var(--muted)">A-01 の確定版</text>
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
| ① 企画・投資判断 | A-1〜A-7 | 合意・投資判断 | MS365（PowerPoint） |
| ② 要件定義書（複数） | B-1〜B-6 / C-1〜C-7 / D-1〜D-6 / F-2 | 合意・開発 | MD 原本 → Word |
| ③ 概要設計書（複数） | ②を受けて作成 | 開発 | MD 原本 → Word |
| ④ 方式・標準 | E 群 | 開発 | HTML（Git 管理） |
| ⑤ 未決事項台帳 | F-1 | 全員 | HTML（随時更新） |
| ⑥ PJ 運営ガイド | F-3 / F-4 | 合意 | HTML（Git 管理） |

**どちらも 1 冊の本ではありません。** 章ごとに版を切る文書の集まりです（§3.1）。

</details>

<details>
<summary>詳細: 衝突する成果物の組み合わせ</summary>

矢印で表せない関係が 1 つあります。**双方向に衝突するもの**です。

| 組み合わせ | 何が衝突するか |
|---|---|
| **概念データモデル ⟷ アプリ改修機構** | 顧客が自由に項目を足せるほど、統一されたデータモデルは成立しない |

**片方だけ先に決めると、もう片方で破綻します。** 未決事項台帳の
**Q-01（改修の線引き）と Q-02（データの持ち方）は対で決める**必要があります。

</details>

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
4. 必須度 ◎ 22 件の工数を**見積もっていない**。「7 週で足りるか」は答えられていない
5. 既存の社内資料（他のブループリント・議事録・企画書）の有無を**確認していない**

---

## 関連

- [未決事項台帳](open-questions.md)
- [システムインプリメント設計](system-implementation-design.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
