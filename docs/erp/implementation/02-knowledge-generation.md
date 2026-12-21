# インプリメント設計 02 知識からデータモデル・アプリ構成を作る

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・素案） |
| 文書 ID | **AI-02** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | Claude Code に業務・データ・アーキの知識を渡し、案件ごとのデータモデル案とアプリ構成案を PR で出させる仕組み |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) / [データモデル](../architecture/04-data.md) / [インプリメント設計「GitHub」](03-github.md) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: インプリメント設計 02 知識からデータモデル・アプリ構成を作る<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 1 本 + 10 本。開発の仕組み</text>
  <rect x="572" y="327" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="342" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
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
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 38・確認中 1 / 決定 19</text>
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

**何を作りたいか（将来像・ブループリント・知識の一覧・生成の流れ）は [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) にある。** 本書はそれを動かすための部品の設計である。知識 K1〜K9、手順 1〜9、生成の段階 G1〜G3 は同書の番号をそのまま使う。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測。X-13・X-14 は 2026-12-16） | 根拠（実測） |
|---|---|---|---|
| L-05 | 基本設計 | ❌ 本リポジトリに無し | decision-cockpit に `basic-design` あり |
| L-07 | 設計レビュー | ❌ 本リポジトリに無し | decision-cockpit に多観点レビュアー 3 種あり |
| X-13 | 知識の正本と版管理 | ❌ 無し | `knowledge/` は未作成。構成案は §2 |
| X-14 | 過去の受託・SES の知識の取り込み | ❌ 無し | 棚卸し未着手。使ってよい範囲（N31）が未決 |

[システムインプリメント設計](../system-implementation-design.md) §3 の L-05 基本設計・L-07 設計レビュー・X-13・X-14 を受け持つ。X-14 は**システムインプリメント設計 §2.3 の K9（過去の受託開発・SES の業務知識）を `knowledge/past/` に取り込む仕組み**である。取り込む前に N31（使ってよい範囲）を決める必要があるため、中身はまだ書かない。L-17 図の生成（ER 図。サブ設計は無い。システムインプリメント設計 §5.2）と X-03 ルール体系（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)）は**使う側**だ。X-11 の中身（共通マスタの形）は [インプリメント設計「プロダクトの標準」](05-product-standards.md) で決め、本書は検査で守らせる側だ。

---

## 2. リポジトリの構成（案）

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

[データモデル](../architecture/04-data.md) §3.3 の列を、そのまま項目にする。

| 項目 | 例（I3 品目） | データモデルでの列 |
|---|---|---|
| `id` / `name` | `I3` / 品目 | # / エンティティ |
| `layer` / `theme` / `kind` | リソース / 品目 / ゴールデン | 層 / （見出し） / 区分 |
| `owner_business` | マスタ管理が採番 | 決める（業務） |
| `source_of_truth` | ハブ | 正本 |
| `uses[]` | `{app: 販売, use: 読む, in_process: true, same_value: true}` を 2 件以上 | 使うアプリ |
| `history` / `scope` | 有効期間 / テナント | 履歴 / 範囲 |
| `terms[]` | 品目、商品 | （新規。業務用語への参照） |
| `depends_on[]` | Q-40（MDM にどこまで上げるか） | （本文の Q-NN） |
| `identity_needed` | true（同じ品目だと識別する必要がある） | （新規。データモデル §3.2 の問い） |
| `exception_reason` | 空（V3 の (a)・(b) に当たる行だけ必須） | （新規。(a) を満たさない理由、または複数のアプリが処理中に使うのに個別にした理由。データモデル §3.2 の 7 件の「値が別」「照会だけ」など） |

**`in_process`・`same_value`・`identity_needed` がデータモデルに無かった列だ。** データモデルでは本文で判断していた。データモデルで個別にした理由「値が別」（I7・I10・I12・P6 など）は `same_value: false` で表す。**`same_value: false` の行も、V3 の (b) に当たれば理由の記入が要る**（見落としを拾うため、あえて人に一言書かせる）。**この 3 項目でデータモデル §3.2 の判定をすべて表せるかは確かめていない**（[確認事項一覧](../verification-items.md) の AI-02-6）。

---

## 4. Skill と Subagent（案）

| 部品 | 役割 | 手元の資産 |
|---|---|---|
| Skill `knowledge-import` | データモデルの Markdown の表を YAML 台帳に変換する（G1 で 1 度） | 無し |
| Skill `model-gen` | 手順 1〜5 を通す。読む範囲を決め、data-architect に渡し、検査して PR を出す | 本リポジトリの `/company-erp` が近い形（L0〜L2・PR） |
| Skill `arch-gen` | データモデルの承認後に、アプリ構成と ADR を作る | 無し |
| Subagent `data-architect` | 台帳の差分・ER・DDL 案（[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §5.6 の案を採る場合、DDL は台帳の YAML から生成器が作る） | 本リポジトリにある（`.claude/agents/`） |
| Subagent `system-architect` | アプリ構成・イベント・API | 本リポジトリにある |
| Hooks（手元の検査） | PR を出す前に、手元で V1〜V8 を走らせる（Actions の `validate` と同じスクリプト） | 本リポジトリの L0（`review-erp-docs.sh` を手で実行）が近い形。Hooks にはしていない |
| L2 レビュー | 独立した文脈で採点する | `/company-erp` の L2 と同じ形 |

---

## 5. 機械検査 V1〜V8（案）

| # | 検査 | 何を見るか | 元になる決まり |
|---|---|---|---|
| V1 | 形式 | YAML が JSON Schema に合うか | §3 |
| V2 | 分類 | 全エンティティに層・主題・区分があるか | [データモデル](../architecture/04-data.md) §1 |
| V3 | **区分と根拠の両向き** | (a) 区分がゴールデンなら、`in_process` かつ `same_value` のアプリが 2 つ以上あるか。(b) 区分が個別なのに `in_process` のアプリが 2 つ以上あるか。(a) を満たさない行と (b) に当たる行は `exception_reason` が必須 | データモデル §3.2 |
| V4 | 参照の向き | 個別アプリのテーブルが、他のアプリのテーブルを直接参照していないか（ハブの ID 台帳を指す） | [データの置き場所と管理](../architecture/05-data-future.md) §2.1 |
| V5 | テナント | テナント範囲の表にテナントの列と行レベルセキュリティがあるか | データモデル §1.3、Q-03（分離水準） |
| V6 | 履歴 | 台帳の履歴の型と DDL の列（有効期間など）が合っているか | データの置き場所と管理 §2.3、Q-05（人事マスタの履歴） |
| V7 | 用語 | 表・列の名前が業務用語集にあるか（無ければ同じ PR に用語の追加があるか） | K1 |
| V8 | 未決と決定 | 未決（Q-NN）に依存する箇所に印があるか。決定済み（D-NN）と矛盾しないか | K6 |

**V1〜V3 は G1 で作れる**（YAML と台帳だけで判定できるため）。V4〜V6 は DDL が要るので G2、V7・V8 は用語集と決定の YAML ができてからだ。DDL を台帳の YAML から生成する案（[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §5.6）を採れば、V4〜V6 は生成した DDL を読む。

---

## 6. GitHub の設定

Issue テンプレート・CODEOWNERS・ルールセット・Actions（validate / review / publish / sync）は [インプリメント設計「GitHub」](03-github.md) §3 にまとめた。本リポジトリでの実績も同じ表にある。

---

## 7. 人の役割

| 人 | 承認するもの | 見るところ |
|---|---|---|
| PM | 案件の範囲（Issue）、未決の決定 | Issue・`knowledge/decisions/` |
| データスチュワード | 台帳の差分（区分・正本・履歴） | `knowledge/model/`・`proposals/*/entities-diff.yaml` |
| アーキ担当 | アプリ構成・ADR・判定ルールの変更 | `knowledge/arch/`・`knowledge/rules/` |
| 業務の担当 | 業務用語・業務プロセス | `knowledge/business/` |

**誰がスチュワードになるかは未決**（[未決事項台帳](../open-questions.md) §4 の N14）。

---

## 8. 再現テスト（GrowthNow 自身で確かめる）

| | 中身 |
|---|---|
| 入力 | K2（[データモデル](../architecture/04-data.md) §1・§2.2）、K4（データモデル §3.2 の判定基準）、K5（[システム構成](../architecture/02-system.md) のアプリ一覧）、K1 の用語。**データモデル §3.3 の仕分け結果は渡さない** |
| させること | 63 エンティティの区分・正本・履歴を判定させる |
| 比べるもの | 手で書いたデータモデル §3.3。**ただしこの節自体が To-Be の想定**（購買・在庫が対象か（Q-31）、会計が中にあるか（Q-39）が未決）で、正解ではなく比較の基準 |
| 見るところ | 区分の一致の割合。食い違った行ごとに、知識が足りないのか、データモデルが間違っているのか |
| 合格の基準 | **決めていない**（N13: 再現テストの合格の基準） |

食い違いの中身が、**知識に書けていないこと**の一覧になる。データモデルを書いたときに本文で判断した「処理中か」などが、ここで表に出ると想定している。

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — 何を作りたいか（AI 駆動開発のブループリント（図 A-10）・知識のメタモデル（図 A-11）・生成の流れ（図 A-12））
- [データモデル](../architecture/04-data.md) — 台帳の中身（63 エンティティ）と判定基準
- [インプリメント設計「GitHub」](03-github.md) — 承認と検査の設定
