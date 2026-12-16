# 図の棚卸し（5W2H）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 棚卸し（随時更新） |
| 文書 ID | **PM-05** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | —（図の一覧） |
| 対象 | GrowthNow 関連ドキュメント全体 |
| 表現手段 | インライン SVG（テーマ追従）。動きが要るものだけ JavaScript |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [システムインプリメント設計](system-implementation-design.md) |

---

## 0. なぜ図が要るか

現状のドキュメントは**文章と表だけ**です。次の 2 つが伝わりません。

1. **関係** — 外部 IF 22 件、未決 28 件、成果物 34 件。表では「何と何が繋がっているか」が読めない
2. **立ち位置** — どの文書が何を決めるのかが、読む前に分からない

とくに 2 は、文書が 5 本に増えた時点で問題になりました。**最初に実装したのが §3 の立ち位置図**です。

---

## 1. 立ち位置図（実装済み）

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
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AR アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AR-00〜08 製品の構造</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AI インプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AI-00 親 + AI-01〜07 開発の仕組み</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-05 図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 67 件 / 実装済み 47</text>
  <rect x="850" y="327" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="880" y="342" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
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


| | |
|---|---|
| ID | O-01 |
| 載せる文書 | 本書 / PJ 運営ガイド / システムインプリメント設計 / アーキテクチャ 全体像 / 成果物一覧 / 未決事項台帳 |
| 種類 | 階層・流れ |
| 手段 | インライン SVG |

**基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れています。** 重なっているように見えたら、どちらかに寄せてください。

---

## 2. 5W2H による棚卸し

凡例 — 優先度 **★★** 1 月必須 / **★** 1 月に素案 / ☆ 2 月以降
状態 ✅ 実装済み / ⬜ 未着手

### Why — なぜ作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **Y-01** | **目標 120 億への道筋** | 既存 18 万 Lic の何割が移れば届くか。移行率 30 / 50 / 69 / 100% と目標線 | アーキテクチャ ビジネス | SVG（棒） | ★★ | **✅** |
| **Y-02** | **価格と業務範囲のポジショニング** | D365 3 プラン（公式価格）と GrowthNow・現状クラウド。価格未確認の製品は置かない | ERP 入門 06 | SVG（散布） | ★★ | **✅** |
| Y-03 | 市場規模 | 233 万社 / 163 万社 / 7,000 万人の関係 | 企画書 | SVG（入れ子） | ★ | ⬜ |
| **Y-04** | **機能カバー範囲の比較** | D365 BC / GEN / GrowthNow を 22 領域で比較。未確認を未確認として示す | ERP 入門 06 | SVG（マトリクス） | ★★ | **✅** |
| **Y-05** | **業務の流れと人手が挟まっている箇所** | モノとカネ / ヒト / 経営の 3 本。工程の間の 10 箇所に、現状と GrowthNow での扱いを対比 | アーキテクチャ ビジネス | SVG | ★★ | **✅** |

> **Y-01 は未決 Q-13・Q-14 が決まらないと描けません。** 描こうとすると何が決まっていないかが露出するので、**議論の道具として先に枠だけ描く**のが有効です。

### What — 何を作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| T-01 | **製品全体像** | ブループリントの再描画 | 要件定義書 | SVG | ★★ | ⬜ |
| T-02 | スコープ境界 | 黄色 4 領域（対象）と対象外 | 要件定義書 | SVG | ★★ | ⬜ |
| T-03 | **外部 IF 関連図** | 内部 8 / 外部 11 / 商流 3 の接点 | 要件定義書 | SVG（必要なら JS で絞り込み） | ★★ | ⬜ |
| T-04 | ERP モジュール間のデータの流れ | 勤怠 → 給与 → 会計、経費 → AP | 要件定義書 | SVG | ★★ | ⬜ |
| T-05 | 概念データモデル | 主要エンティティと関連 | 概要設計書 | SVG（ER） | ★ | ⬜ |
| T-06 | **「全データ保有」と「アドオン拡張」の対立** | 両立方式の選択肢比較 | 概要設計書 | SVG | ★★ | ⬜ |

> **T-01 の優先度が高いのは、現状の唯一の全体像が「画像 PDF の目視書き起こし」だからです。** 読み違いがあっても誰も検証できません。描き直して突き合わせる必要があります。

### ERP 入門シリーズの図

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **B-01** | **ERP が解くこと** | 1 回入力 → 各部門が同じデータを見る | 入門 01 | SVG | ★★ | **✅** |
| **B-02** | **会計への仕訳の出どころ** | 販売・生産・経費・給与 → GL。既存／新規の別つき | 入門 01 | SVG | ★★ | **✅** |
| **B-03** | **消費税と仕入税額控除** | 受け取った税 − 払った税 = 納付額 | 入門 04 | SVG | ★★ | **✅** |
| **B-04** | **生産管理の業務の流れ** | 部門別に、需要 → 計画 → 手配 → 製造 → 検査 → 出荷 → 原価。ずれを計画へ戻す | 入門 30 | SVG | ★★ | **✅** |
| **B-05** | **生産形態と注文の位置** | 見込・受注・受注仕様組立・個別受注設計で、注文を受けてから作り始める位置が違う | 入門 30 | SVG | ★★ | **✅** |
| **B-06** | **生産管理システムの機能の全体図** | 4 段・14 機能と、中核の 5 機能。つながる相手 | 入門 31 | SVG | ★★ | **✅** |
| **B-07** | **所要量計算（さかのぼり）** | 出荷日からリードタイム分だけ前に着手日・発注日が決まる | 入門 31 | SVG | ★★ | **✅** |
| **B-08** | **製造指図の状態** | 計画の段階／現場で進行中／締め、の 3 区間 | 入門 31 | SVG | ★★ | **✅** |
| **B-09** | **原価の流れ** | 材料費・労務費・間接費 → 仕掛品 → 製品 → 売上原価 | 入門 31 | SVG | ★★ | **✅** |
| **B-10** | **業務フロー 前半（立場別）** | 9 つの立場 × 工程 1〜12。計画する・注文を受ける・手配する | 入門 32 | SVG | ★★ | **✅** |
| **B-11** | **業務フロー 後半（立場別）** | 9 つの立場 × 工程 13〜26。作る・出荷する・締める。遅れたら順番を見直す | 入門 32 | SVG | ★★ | **✅** |
| **B-12** | **周期で見る 26 工程** | 月次・週次・日次・随時の 4 段。自分たちで決める周期と、外から来る仕事 | 入門 32 | SVG | ★★ | **✅** |
| **B-13** | **メタデータハブの全体像** | 役割 3 つ × Connect・Enrich・Discover・Power Agents。カタログに入る 4 種類の情報。アイコン付き | 入門 60 | SVG（原本は draw.io） | ★★ | **✅** |
| **B-14** | **デモ: Claude Code が純売上高に答えるまで** | 質問 → スキル → 検索 → 認定テーブル → 参照リンクの見本の SQL → Athena → 根拠つきの回答。見送った候補 3 つ | 入門 60 | SVG（原本は draw.io） | ★★ | **✅** |

### Who — 誰が

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| H-01 | **人と AI の分担** | 決める / 確かめる / 作る / 回す | PJ 運営ガイド | SVG | ★★ | ⬜ |
| H-02 | 意思決定の体制 | 誰が何を決めるか。未決台帳の「決める人」と対応 | PJ 運営ガイド | SVG | ★★ | ⬜ |
| H-03 | 顧客像 | ターゲット企業の規模・業種 | 企画書 | SVG | ★ | ⬜ |

> **H-02 は Q-25（実際の体制）が埋まるまで描けません。** 現在、未決 28 件の「決める人」の多くが笹尾さんになっています。

### When — いつ

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **N-01** | **週次スケジュール（事前整理）** | 12/16〜1/29 を P1〜P6 の矢羽に分け、3 本の柱（企画・アーキ・インプリ）とオーナーの判断を週ごとに。柱の中の流れ・柱をまたぐ依存・判断の効き先を矢印で結ぶ。2 月の PJ 開始へ（D-10 で 7 週の要件定義計画から変更） | 事前整理の計画 | SVG（原本は draw.io） | ★★ | **✅** |
| N-02 | 未決の期限分布 | 12/12 に 5 件、12/19 に 12 件 | 未決事項台帳 | SVG（棒） | ★ | ⬜ |
| N-03 | プロダクトロードマップ | MVP から先の順序 | 企画書 | SVG | ★ | ⬜ |

### Where — どこに

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **E-01** | **システム全体構成（AWS サービスレベル）** | 使うサービス、入口 2 系統、データの流れ 13 本。前提 7 件を仮置き | アーキテクチャ インフラ構成 | SVG | ★★ | **✅** |
| E-02 | **ドキュメント配置** | MD 原本 → HTML / Word / PowerPoint | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-05** | **ドキュメントの変換** | Markdown 原本 → HTML / Word / PowerPoint。実装状況つき | インプリメント 06 | SVG | ★★ | **✅** |
| E-03 | マルチテナント分離方式の比較 | 完全分離 / 共有 / 中間 | 概要設計書 | SVG | ★★ | ⬜ |

### How — どうやって

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **O-01** | **ドキュメント立ち位置** | 本書 §1。2026-12-16 に文書 ID を入れ、事前整理の計画（PM-02）と 1/31 の意味（D-10）を反映 | 7 文書 | SVG | ★★ | **✅** |
| O-02 | 開発プロセスとゲート | 7 フェーズと抜ける条件 | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-04** | **前提とする構成** | 人 → Claude Code → GitHub → AWS/Vercel | インプリメント設計 | SVG | ★★ | **✅** |
| O-03 | 3 層レビュー | L0 / L1 / L2 と致命軸 | PJ 運営ガイド | SVG | ★ | ⬜ |
| **O-04** | **顧客改修受付の仕組み** | 画面 → 受理 → CI → AI → 記録。安全策 8 項目つき | インプリメント 07 | SVG | ★★ | **✅** |
| **O-05** | **標準化の単位** | `.claude/` 12 分類の標準あり／一部／無し | インプリメント 01 | SVG | ★★ | **✅** |
| **A-01** | **システムアーキテクチャ全体図** | 3 ゾーン（業務モジュール / データハブ / 分析基盤）。正本の所在と未決を示す | PJ 運営ガイド §1 / アーキテクチャ 全体像 | SVG | ★★ | **✅** |
| **A-02** | **モジュールの成熟度と欠けている連携** | 単体は進んでいるが連携は全て未実装 | アーキテクチャ 全体像 | SVG | ★★ | **✅** |
| **A-03** | **製品構成（ERP / HCM / MDM）** | 括り方と、MDM が共有するマスタ・トランザクション | アーキテクチャ 全体像 | SVG | ★★ | **✅** |
| **A-04** | **汎化したデータモデル（5 層 × 4 主題、ER 風）** | 63 エンティティを 35 箱に汎化し、参照の向きを矢印で示す（鳥の足 = 多）。ゴールデン / 共通コード / 共通トランザクション / 個別の仕分け | アーキテクチャ データ | SVG | ★★ | **✅** |
| **A-05** | **ゴールデンマスタの共通の型** | ID 台帳・版・関係・共通コード・アプリの属性の関係 | アーキテクチャ データ | SVG | ★★ | **✅** |
| **A-06** | **ゴールデンか個別かの判定** | 5 つの問いで 4 区分に振り分ける | アーキテクチャ データ | SVG | ★★ | **✅** |
| **A-07** | **データ管理の将来像** | 原本（GitHub）→ 反映（Actions）→ 意味の台帳（Glue Data Catalog）→ 使う側（人・Claude Code・AWS Context）と値の正本（Aurora） | アーキテクチャ 将来像 | SVG | ★★ | **✅** |
| **A-08** | **04 の 1 行がカタログでどう見えるか** | 04 の列 → フォーム・用語集・参照リンク・リネージ | アーキテクチャ 将来像 | SVG | ★★ | **✅** |
| **A-09** | **データ管理の段階** | GitHub / AWS / Claude × 段階 1〜3 | アーキテクチャ 将来像 | SVG | ★★ | **✅** |
| **A-10** | **AI 駆動開発のブループリント** | 縦に人・AI（Claude Code）・ソリューション（GitHub・AWS）、横に 6 段階（依頼〜反映・還流）。各マスに使う製品・機能。最下段に各段階で扱うもの（知識の YAML・DDL・プログラム・検査・記録）。人・Claude Code・GitHub・Actions・AWS とオブジェクトの種類のアイコン付き | アーキテクチャ AI 駆動 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-11** | **知識のメタモデル（ER 風）** | 案件・要求・業務・用語・分類・アプリ・利用・エンティティ・属性・ルール・関連・決定・ADR の 13 個のつながり | アーキテクチャ AI 駆動 | SVG | ★★ | **✅** |
| **A-12** | **生成の流れ（9 手順）** | 人・GitHub・Claude Code・Actions の 4 レーン。差し戻しと還流 | アーキテクチャ AI 駆動 | SVG | ★★ | **✅** |
| **A-13** | **Aurora・Glue への入口と経路（素案）** | 入口 5 つ（構造・リファレンス値・意味・業務の値・初期移行）。GitHub → Actions → OIDC → ECS の 1 回実行タスク → Aurora、Actions → Glue の API。原本は draw.io | アーキテクチャ インフラ構成 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-14** | **スキーマ変更を反映する順番（素案）** | 人・Actions・Aurora・Glue × PR・開発・検証・本番・点検。下段に拡張 → 移行 → 縮約 | アーキテクチャ インフラ構成 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-15** | **どこで何を管理するか** | 置き場所（製品共通・ハブ・各アプリ・ハブの外）× 区分。ハブの中にゴールデン・共通コード・共通トランザクション | アーキテクチャ データ | SVG（原本は draw.io） | ★★ | **✅** |
| **A-16** | **サービス HUB 案 A（今のハブを広げる）** | アプリ → 同期 API → ハブサービスのモジュール（在庫・マスタ・仕訳ゲートウェイ・採番・連結）→ Aurora 1 クラスタ。止まったときと強み | アーキテクチャ 07 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-17** | **サービス HUB 案 B（層を新設）** | アプリと外部 → API の入口 → 共通サービス 5〜6 → イベントの通り道 → サービスごとのスキーマ。A-16 と同じ骨格 | アーキテクチャ 07 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-18** | **取引の時間の線引き** | 取引 23 件のうち 22 件を許容する遅れ 4 段（即時・分・時間・日次以降）に並べ（TR-52 は他のアプリに出ないため注記）、方式（同期 API・イベント・定時）を対応づけ。線の位置は案 | アーキテクチャ 07 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-19** | **システム構成のレイヤー** | 7 層 + 入口バー + 横断 3 帯。同期は入口を通る・アプリは自分のスキーマだけ・仕訳はゲートウェイ 1 経路を線で示す。生産管理は Java と仮置き | アーキテクチャ 02 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-20** | **GrowthNow 全体イメージ詳細（素案）** | ブループリントの配置のまま、AX 化・本体（入口・業務アプリ・統合・データ・横断）・データモデル・AI 駆動開発・インフラ・請負と右列の数字を 1 枚に。製品・言語のアイコンとストレージ・データの図形つき | アーキテクチャ 08 | SVG（原本は draw.io） | ★★ | **✅** |
| **O-07** | **開発のループ** | 誰が・いつ・どこで・何を使って。外側＝案件の周回／内側＝やり直しの周回 | PJ 運営ガイド | SVG | ★★ | **✅** |
| **O-08** | **標準化の 2 軸** | 開発環境（直せる）とプロダクト（直せない）の対比 | インプリメント 05 | SVG | ★★ | **✅** |
| **O-09** | **インプリメント設計の親とサブ** | 親 1 本とサブ 7 本を 3 つのまとまりで。扱う仕組みの ID つき | インプリメント設計（親） | SVG（原本は draw.io） | ★★ | **✅** |
| O-06 | 仕組み 33 項目の充足状況 | ✅3 / 🔶13 / ❌12 の分布 | インプリメント設計 | SVG（ヒートマップ） | ★ | ⬜ |
| **R-03** | **フェーズ × 成果物** | 横軸=フェーズ / 縦軸=成果物の系統 / 矢印=依存。束ね方と紐づきを統合 | 成果物一覧 | SVG | ★★ | **✅** |

### How much — いくら

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| M-01 | 価格比較 | D365 @20,000 / 現状 @400 / GrowthNow @8,000 | 企画書 | SVG（棒） | ★★ | ⬜（Y-02 が同じ内容を扱うため、作るかは未定） |
| M-02 | 収益モデル | ライセンス / 初期移行 / 受託 / コンサルの構成 | 企画書 | SVG | ★ | ⬜ |
| M-03 | 開発費と回収 | 投資とリターンの時系列 | 企画書 | SVG | ★ | ⬜ |

---

## 3. 集計

| 観点 | 件数 | うち ★★ |
|---|---|---|
| Why | 5 | 4 |
| What | 6 | 5 |
| Who | 3 | 2 |
| When | 3 | 1 |
| Where | 4 | 4 |
| How | 31 | 29 |
| How much | 3 | 1 |
| ERP 入門シリーズ | 14 | 14 |
| **合計** | **69** | **60** |

**実装済みは 49 件**（A-01〜A-20 / O-01 / O-04 / O-05 / O-07 / O-08 / O-09 / E-01 / E-04 / E-05 / R-03 / N-01 / Y-01 / Y-02 / Y-04 / Y-05 / B-01〜B-14）、**残り 20 件**。★★ 60 件のうち 49 件が済みです。

> **2026-12-16（夕方）**: アーキ 02 にレイヤーの図 A-19、アーキ 08（新規）に全体イメージ詳細 A-20 を追加し、N-01 を週の矢羽と依存の矢印で描き直しました。

> **2026-12-16（午後）**: 事前整理の計画の週次スケジュール N-01（未着手だったもの）と、アーキ 07 の A-16〜A-18（サービス HUB の 2 案・時間の線引き）を追加しました。

> **2026-12-16**: 入門 60（メタデータハブ）の図 B-13・B-14 を追加しました。A-10 に人・Claude Code・GitHub・Actions・AWS のアイコンと、各段階で扱うもの（DDL・プログラム等）の段を付けました（`tools/visual/drawio2svg.py` が draw.io の label 形状の image を描けるようにした）。

> **2026-12-15（夕方）**: インフラ構成 03 に §8「Aurora・Glue への導入と反映（素案）」を足し、A-13（入口と経路）と A-14（反映の順番）を加えました。データアーキテクチャ 04 §3.3 に A-15（どこで何を管理するか）を加えました。3 枚とも draw.io が原本です。

> **2026-12-15（午後）**: インプリメント設計を親 + サブ 7 本に分け、O-04・O-05・O-08・E-05 をサブへ移しました。親に O-09 を足しました。A-10 は draw.io を原本にして描き直し（人・AI・ソリューションの観点を追加）、O-09 も draw.io で作りました。原本は `docs/erp/**/drawio/*.drawio`、SVG への変換は `tools/visual/drawio2svg.py` です。

> **2026-12-15**: アーキテクチャ 04（データアーキテクチャ）の図 A-04〜A-06 と、05（データ管理の将来像）の図 A-07〜A-09 を追加しました（How の行に計上）。同日、06（AI 駆動開発の将来像）の図 A-10〜A-12 を追加し、A-04 を ER 風に描き直しました。

> **2026-12-15**: 入門 30・31（生産管理）の図 B-04〜B-09 を追加しました。あわせて集計表に「ERP 入門シリーズ」の行を足し、合計を数え直しています。
> 従来の「合計 39 / ★★ 30」は入門シリーズの 3 件を足すと 40 / 31 になるはずで、**1 件ずつ少なく書かれていました**。
> 同日、入門 32（業務フロー）の図 B-10〜B-12 を追加しました。B-10・B-11 は一般的なモデルケースの図で、成果物 B-3（To-Be 業務フロー）の図ではありません。

> **2026-12-09**: R-01（束ね方）と R-02（紐づき）を **R-03 に統合**しました。2 枚に分けると
> 「どのフェーズで作るか」と「何に依存するか」が別々になって判断できないためです。
> 新規に **A-01 システムアーキテクチャ全体図**を追加しました。

---

## 4. 作る順

| 段階 | 図 | 理由 |
|---|---|---|
| 第 1 | O-01 ✅ / **T-01** / **H-01** | 読み手が迷わないための土台。T-01 は唯一の全体像が目視書き起こしのため |
| 第 2 | **T-03** / T-04 / **E-02** / O-02 | 要件定義の本体に要る |
| 第 3 | T-06 / E-01 / E-03 / O-04 / O-05 | 概要設計に要る |
| 第 4 | Y-01 / Y-02 / M-01 | 投資判断資料。未決 Q-13・Q-14 が決まってから |
| 第 5 | 残り | — |

---

## 5. 表現手段の使い分け

| 手段 | 使う場面 | 注意 |
|---|---|---|
| **インライン SVG** | 既定。構造・流れ・比較 | 配色は CSS 変数（`var(--text)` 等）でテーマに追従させる |
| JavaScript | 絞り込み・切り替えが要るもの（T-03 の外部 IF 等） | **外部 CDN を使わない**。素の DOM 操作で書く |
| Markdown の表 | 一覧・集計 | 関係を表すのには向かない |
| draw.io / AWS 構成図 | インフラ構成（E-01） | 既存 Skill（`/company-diagram-v2` 等）がある |

### 文字で図を描かない

**囲み罫線や矢印で作る「文字の図」は使いません。** 視認性が低く、折り返しで崩れ、
検索もできないためです（オーナー指示 2026-12-08）。

| 用途 | 使うもの |
|---|---|
| 関係・流れ・比較 | **SVG** |
| ディレクトリ構成 | コードブロック（これは図ではなく構造の列挙） |
| 式・コマンド | コードブロック |

2026-12-08 に既存の文字図 7 件を SVG へ置き換え、重複 3 件を削除しました
（残っているのはディレクトリ構成 1 件のみ）。

### リンクは必ずクリックできる形にする

| 書き方 | 結果 |
|---|---|
| `[表示文字](URL)` | ✅ クリックできる |
| URL をコードスパンに入れる | ❌ クリックできない |
| 裸の URL | ❌ クリックできない |
| 全角 `【表示文字】(URL)` | ❌ **リンクにならない** |

L0 の検査 H がこの 3 つを警告します。

### 種別は形で表す

**箱を全部同じにすると、何がアプリで何がデータか読めません。** 形で区別します。

| 種別 | 形 |
|---|---|
| アプリ | ウィンドウ（上にタイトルバー） |
| データベース | 円柱 |
| ストレージ | バケツ |
| IF・ゲートウェイ | 六角形 |
| イベント・キュー | 重ねた札 |
| 処理・ワーカー | 角丸 |
| 外部システム | 雲 |

### 図は拡大できる

**幅の広い図は画面幅に収まらない**ので、各図の右上に「⤢ 拡大」ボタンを置いています。
クリックで全画面表示になり、＋／−／等倍で倍率を変えられます（Esc または背景クリックで閉じる）。
図そのものをクリックしても開きます。

### 形と色の使い分け

**箱を並べるだけでは「どこで動くか」が伝わりません。** 形で区別します。

| 対象 | 形 |
|---|---|
| 手元（ローカル端末） | 角丸パネル（破線の囲み） |
| 繰り返す工程 | **円環**（直線だと「終わる」と言ってしまう） |
| クラウド | **雲の形** |
| 文書 | **書類の形**（下辺が波打つ） |
| 文書群 | 書類を**重ねる** |
| 担い手 | **円の台座にアイコン**（人 / AI / Git / サーバ / 鍵 / DB 等 9 種） |

アイコンはすべてパスで描きます（外部アセットを読まない方針のため）。

### 書き方の決まり

1. `<svg viewBox="...">` を**行頭から**書く（生成器が素通しする条件）
2. `role="img"` と `aria-label` を付ける
3. `style="width:100%;height:auto;max-width:NNNpx"` で横はみ出しを防ぐ
4. 色は `var(--text)` `var(--muted)` `var(--border)` `var(--bg2)` `var(--bg3)` `var(--accent)` を使う
5. 強調だけ固定色を使ってよい（締切の赤、未決の橙）

> **生成器は 2026-12-07 まで SVG をエスケープしていました**（`<svg` が `&lt;svg` になっていた）。素通し処理を追加して解消済みです。

---

## 6. この棚卸しで確認していないこと

1. **27 件で網羅できているかは分からない**。要件定義を進めると増える
2. 各図の**作成工数を見積もっていない**
3. ★★ 18 件が 1 月に間に合うかを**検証していない**
4. JavaScript を使う図は**まだ 1 つも作っておらず**、生成器での動作も未検証（SVG のみ確認済み）
5. 印刷・PDF 書き出し時の見え方を**確認していない**
6. Word / PowerPoint へ図をどう持ち込むかが**未定**（Q-10 / Q-11 / Q-12）

---

## 関連

- [PJ 運営ガイド](pj-operation-guide.md)
- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
