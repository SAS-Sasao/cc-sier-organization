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
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [システムインプリメント設計](system-implementation-design.md) |

---

## 0. なぜ図が要るか

文章と表だけでは、次の 2 つが伝わらない。

1. **関係** — 外部 IF・未決・成果物のうち、何と何が繋がっているか
2. **立ち位置** — どの文書が何を決めるのか（§1 の立ち位置図）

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
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・進め方・管理の各章</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">アーキテクチャシリーズ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体像ほか 7 本。製品の構造</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 1 本 + 10 本。開発の仕組み</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-05 図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 88 件 / 実装済み 69</text>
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


| | |
|---|---|
| ID | O-01 |
| 載せる文書 | 本書 / PJ 運営ガイド / システムインプリメント設計 / アーキテクチャ全体像 / 成果物一覧 / 未決事項台帳 |
| 種類 | 階層・流れ |
| 手段 | インライン SVG |

**基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れている。** 重なっているように見えたら、どちらかに寄せること。

---

## 2. 5W2H による棚卸し

凡例 — 優先度 **★★** 1 月必須 / **★** 1 月に素案 / ☆ 2 月以降
状態 ✅ 実装済み / ⬜ 未着手

### Why — なぜ作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **Y-01** | **目標 120 億への道筋** | 既存 18 万 Lic の何割が移れば届くか。移行率 30 / 50 / 69 / 100% と目標線 | [ビジネスアーキテクチャ](architecture/01-business.md) | SVG（棒） | ★★ | **✅** |
| **Y-02** | **価格と業務範囲のポジショニング** | D365 3 プラン（公式価格）と GrowthNow・現状クラウド。価格未確認の製品は置かない | [ERP 入門「世の中の ERP と GrowthNow の差別化」](basics/06-erp-landscape.md) | SVG（散布） | ★★ | **✅** |
| Y-03 | 市場規模 | 233 万社 / 163 万社 / 7,000 万人の関係 | 企画書 | SVG（入れ子） | ★ | ⬜ |
| **Y-04** | **機能カバー範囲の比較** | D365 BC / GEN / GrowthNow を 22 領域で比較。未確認を未確認として示す | ERP 入門「世の中の ERP と GrowthNow の差別化」 | SVG（マトリクス） | ★★ | **✅** |
| **Y-05** | **業務の流れと人手が挟まっている箇所** | モノとカネ / ヒト / 経営の 3 本。工程の間の 10 箇所に、現状と GrowthNow での扱いを対比 | ビジネスアーキテクチャ | SVG | ★★ | **✅** |
| **Y-06** | **事業の全体と、GrowthNow への道筋** | 顧客 3 種（既存の勤怠・経費・明細の利用企業 / 案件の取引先 / 新規）→ 入口の事業 4 つ（一回・人月）→ GrowthNow（月額）。AX マイグレーション・AX コンサルティングからの道筋と、既存顧客のアップセル（オーナー方針 2026-12-17）と、案件の取引先の売り方の目安（置き換えは執筆者の読み、クロスセルはオーナーの見立て 2026-12-18） | ビジネスアーキテクチャ §1 | SVG | ★★ | **✅** |
| **Y-07** | **DX レベルの判定と入口への振り分け** | DX 推進指標の成熟度レベル 0〜5 と狙う範囲（0〜1 は DX が進んでいない、2〜3 は既存システムの移行の対象、4〜5 は未決）。戦略・体制の設問と IT システムの設問のレベルで、AX コンサルティング / AX マイグレーション / 既存システムの移行に振り分ける案 | ビジネスアーキテクチャ §2.5 | SVG（マトリクス） | ★★ | **✅** |
| **Y-08** | **最終的なターゲット** | 条件を入れ子の枠で絞る（国内の法人 233 万社 → 中小・年商 20 億円以上 → 製造・販売 → DX レベル 3 以下）。一番内側をレベル 0〜1 / 2〜3 に分けて入口と訴求を示し、右にどこから当たるか（既存の利用企業 / 案件の取引先 / 新規） | ビジネスアーキテクチャ §2 | SVG（入れ子） | ★★ | **✅** |

> **目標 120 億への道筋（図 Y-01）は、未決の Q-14（@8,000 円を正当化する価値）が決まらないと描けない（旧 Q-13 の移行対象かは D-16 で決定）。** 描こうとすると何が決まっていないかが露出するので、**議論の道具として先に枠だけ描く**のが有効だ。

### What — 何を作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| T-01 | **製品全体像** | ブループリントの再描画 | 要件定義書 | SVG | ★★ | ⬜ |
| T-02 | スコープ境界 | 黄色 4 領域（対象）と対象外 | 要件定義書 | SVG | ★★ | ⬜ |
| T-03 | **外部 IF 関連図** | 内部 8 / 外部 11 / 商流 3 の接点 | 要件定義書 | SVG（必要なら JS で絞り込み） | ★★ | ⬜ |
| T-04 | ERP モジュール間のデータの流れ | 勤怠 → 給与 → 会計、経費 → AP | 要件定義書 | SVG | ★★ | ⬜ |
| T-05 | 概念データモデル | 主要エンティティと関連 | 概要設計書 | SVG（ER） | ★ | ⬜ |
| T-06 | **「全データ保有」と「アドオン拡張」の対立** | 両立方式の選択肢比較 | 概要設計書 | SVG | ★★ | ⬜ |

> **製品全体像（図 T-01）の優先度が高いのは、元の全体像が「画像 PDF の目視書き起こし」しかないためだ。** 描き直して突き合わせる。

### ERP 入門シリーズの図

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **B-01** | **ERP が解くこと** | 1 回入力 → 各部門が同じデータを見る | [ERP 入門「ERP とは何か」](basics/01-erp-toha.md) | SVG | ★★ | **✅** |
| **B-02** | **会計への仕訳の出どころ** | 販売・生産・経費・給与 → GL。既存／新規の別つき | ERP 入門「ERP とは何か」 | SVG | ★★ | **✅** |
| **B-03** | **消費税と仕入税額控除** | 受け取った税 − 払った税 = 納付額 | [ERP 入門「インボイス制度と電子帳簿保存法」](basics/04-invoice-denchoho.md) | SVG | ★★ | **✅** |
| **B-04** | **生産管理の業務の流れ** | 部門別に、需要 → 計画 → 手配 → 製造 → 検査 → 出荷 → 原価。ずれを計画へ戻す | [ERP 入門「生産管理の業務」](basics/30-seisan-gyomu.md) | SVG | ★★ | **✅** |
| **B-05** | **生産形態と注文の位置** | 見込・受注・受注仕様組立・個別受注設計で、注文を受けてから作り始める位置が違う | ERP 入門「生産管理の業務」 | SVG | ★★ | **✅** |
| **B-06** | **生産管理システムの機能の全体図** | 4 段・14 機能と、中核の 5 機能。つながる相手 | [ERP 入門「生産管理システムに必要な機能」](basics/31-seisan-kinou.md) | SVG | ★★ | **✅** |
| **B-07** | **所要量計算（さかのぼり）** | 出荷日からリードタイム分だけ前に着手日・発注日が決まる | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-08** | **製造指図の状態** | 計画の段階／現場で進行中／締め、の 3 区間 | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-09** | **原価の流れ** | 材料費・労務費・間接費 → 仕掛品 → 製品 → 売上原価 | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-10** | **業務フロー 前半（立場別）** | 9 つの立場 × 工程 1〜12。計画する・注文を受ける・手配する | [ERP 入門「生産管理の業務フロー」](basics/32-seisan-flow.md) | SVG | ★★ | **✅** |
| **B-11** | **業務フロー 後半（立場別）** | 9 つの立場 × 工程 13〜26。作る・出荷する・締める。遅れたら順番を見直す | ERP 入門「生産管理の業務フロー」 | SVG | ★★ | **✅** |
| **B-12** | **周期で見る 26 工程** | 月次・週次・日次・随時の 4 段。自分たちで決める周期と、外から来る仕事 | ERP 入門「生産管理の業務フロー」 | SVG | ★★ | **✅** |
| **B-13** | **メタデータハブの全体像** | 役割 3 つ × Connect・Enrich・Discover・Power Agents。カタログに入る 4 種類の情報。アイコン付き | [ERP 入門「メタデータハブ入門」](basics/60-metadata-hub.md) | SVG（原本は draw.io） | ★★ | **✅** |
| **B-14** | **デモ: Claude Code が純売上高に答えるまで** | 質問 → スキル → 検索 → 認定テーブル → 参照リンクの見本の SQL → Athena → 根拠つきの回答。見送った候補 3 つ | ERP 入門「メタデータハブ入門」 | SVG（原本は draw.io） | ★★ | **✅** |
| **B-15** | **エージェントのためのデータ基盤（AWS ブログ）** | データベース・分析・ビジネスの文脈の 3 分野の新機能を、一般提供・プレビュー・予定で色分け。下段に GrowthNow で当たる場所（筆者の考え） | ERP 入門「メタデータハブ入門」 | SVG（原本は draw.io） | ★★ | **✅** |

### Who — 誰が

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| H-01 | **人と AI の分担** | 決める / 確かめる / 作る / 回す | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **H-02** | **体制図（仮置き）** | 誰が何を決めるか。未決台帳の「決める人」との対応は Q-25 で決める。2026-12-17 は役割の箱だけを置き、担当はすべて未定（Q-25）。AI と仕組みの帯つき | PJ 運営ガイド §2.1 | SVG | ★★ | **✅** |
| H-03 | 顧客像 | ターゲット企業の規模・業種 | 企画書 | SVG | ★ | ⬜ |

> **体制図（図 H-02）は Q-25（実際の体制）が埋まるまで箱だけの仮置きにする。** 現在、未決の「決める人」の多くが笹尾になっている。

### When — いつ

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **N-01** | **週次スケジュール（事前整理）** | 12/16〜1/29 を P1〜P6 の矢羽に分け、3 本の柱（企画・アーキ・インプリ）とオーナーの判断を週ごとに。柱の中の流れ・柱をまたぐ依存・判断の効き先を矢印で結ぶ。2 月の PJ 開始へ（D-10） | 事前整理の計画 | SVG（原本は draw.io） | ★★ | **✅** |
| N-02 | 未決の期限分布 | 12/12 に 7 件、12/19 に 19 件、12/26 に 6 件 | 未決事項台帳 | SVG（棒） | ★ | ⬜ |
| N-03 | プロダクトロードマップ | MVP から先の順序 | 企画書 | SVG | ★ | ⬜ |

### Where — どこに

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **E-01** | **システム全体構成（AWS サービスレベル）** | 使うサービス、入口 2 系統、データの流れ 13 本。前提 8 件を仮置き。サービス HUB・データ HUB（hub スキーマ）・Claude（D-11）・本番 AWS（D-12）・Docker / Ubuntu を含む | [インフラ構成](architecture/03-infrastructure.md) | SVG | ★★ | **✅** |
| E-02 | **ドキュメント配置** | MD 原本 → HTML / Word / PowerPoint | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-05** | **ドキュメントの変換** | Markdown 原本 → HTML / Word / PowerPoint。実装状況つき | [インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) | SVG | ★★ | **✅** |
| E-03 | マルチテナント分離方式の比較 | 完全分離 / 共有 / 中間 | 概要設計書 | SVG | ★★ | ⬜ |

### How — どうやって

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **O-01** | **ドキュメント立ち位置** | 本書 §1。文書 ID、事前整理の計画、1/31 の意味（D-10: 2 月に要件定義を始められる状態にする期限）を含む。サブ文書（アーキテクチャ 01〜06・インプリメント設計 01〜10）では左上に「この文書」を示し、シリーズの箱を現在地にする | 23 文書 | SVG | ★★ | **✅** |
| O-02 | 開発プロセスとゲート | 7 フェーズと抜ける条件 | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-04** | **前提とする構成** | 人 → Claude Code → GitHub → 本番 AWS・PoC Vercel（D-12）。手元の開発環境は Docker | [システムインプリメント設計](system-implementation-design.md) | SVG | ★★ | **✅** |
| O-03 | 3 層レビュー | L0 / L1 / L2 と致命軸 | PJ 運営ガイド | SVG | ★ | ⬜ |
| **O-04** | **顧客改修受付の仕組み** | 画面 → 受理 → CI → AI → 記録。安全策 8 項目つき | [インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md) | SVG | ★★ | **✅** |
| **O-05** | **標準化の単位** | `.claude/` 12 分類の標準あり／一部／無し | [インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md) | SVG | ★★ | **✅** |
| **A-01** | **システムアーキテクチャ全体図** | 全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段から絞った、アプリケーションの範囲の図。入口・業務アプリ・2 つの HUB（サービス HUB / データ HUB）・分析と横断 3 帯、本図の外。正本の所在と未決を示す | PJ 運営ガイド §1.2 / [アーキテクチャ全体像](architecture/00-overview.md) §1.2 | SVG | ★★ | **✅** |
| **A-02** | **モジュールの成熟度と欠けている連携** | 単体は進んでいるが連携は全て未実装 | アーキテクチャ全体像 | SVG | ★★ | **✅** |
| **A-03** | **製品構成（業務アプリと 2 つの HUB）** | 括り方と、2 つの HUB（サービス HUB・データ HUB）が持つもの | アーキテクチャ全体像 | draw.io → SVG | ★★ | **✅** |
| **A-04** | **汎化したデータモデル（5 層 × 4 主題、ER 風）** | 63 エンティティを 35 箱に汎化し、参照の向きを矢印で示す（鳥の足 = 多）。ゴールデン / 共通コード / 共通トランザクション / 個別の仕分け | [データモデル](architecture/04-data.md) | SVG | ★★ | **✅** |
| **A-05** | **ゴールデンマスタの共通の型** | ID 台帳・版・関係・共通コード・アプリの属性の関係 | データモデル | SVG | ★★ | **✅** |
| **A-06** | **ゴールデンか個別かの判定** | 5 つの問いで 4 区分に振り分ける | データモデル | SVG | ★★ | **✅** |
| **A-07** | **データ管理の将来像** | 原本（GitHub）→ 反映（Actions）→ 意味の台帳（Glue Data Catalog）→ 使う側（人・Claude Code・AWS Context）と値の正本（Aurora） | [データの置き場所と管理](architecture/05-data-future.md) | SVG | ★★ | **✅** |
| **A-08** | **データモデルの 1 行がカタログでどう見えるか** | データモデルの列 → フォーム・用語集・参照リンク・リネージ | データの置き場所と管理 | SVG | ★★ | **✅** |
| **A-09** | **データ管理の段階** | GitHub / AWS / Claude × データ管理の段階 1〜3 | データの置き場所と管理 | SVG | ★★ | **✅** |
| **A-10** | **AI 駆動開発のブループリント（直近）** | 縦に人・AI（Claude Code）・ソリューション（GitHub・AWS）、横に 7 段階（依頼〜反映・還流・運用する）。各マスに使う製品・機能。IaC（③ で書き、④ で差分、⑥ で AWS の環境へ反映）と、⑦ 運用する（AWS Ops Agent と Claude Code が読み取りで調べ、人が判断・承認し、Issue と改善の PR が次の依頼になる）を含む。最下段に各段階で扱うもの（知識の YAML・DDL・プログラム・検査・記録）。人・Claude Code・GitHub・Actions・AWS とオブジェクトの種類のアイコン付き | [AI 駆動開発の将来像](architecture/06-ai-driven-future.md)・システムインプリメント設計 §2.2 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-11** | **知識のメタモデル（ER 風）** | 案件・要求・業務・用語・分類・アプリ・利用・エンティティ・属性・ルール・関連・決定・ADR の 13 個のつながり | AI 駆動開発の将来像 | SVG | ★★ | **✅** |
| **A-12** | **生成の流れ（9 手順）** | 人・GitHub・Claude Code・Actions の 4 レーン。差し戻しと還流 | AI 駆動開発の将来像 | SVG | ★★ | **✅** |
| **A-13** | **Aurora・Glue への入口と経路（素案）** | 入口 5 つ（構造・リファレンス値・意味・業務の値・初期移行）。GitHub → Actions → OIDC → ECS の 1 回実行タスク → Aurora、Actions → Glue の API。原本は draw.io | インフラ構成 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-14** | **スキーマ変更を反映する順番（素案）** | 人・Actions・Aurora・Glue × PR・開発・検証・本番・点検。下段に拡張 → 移行 → 縮約 | インフラ構成 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-15** | **どこで何を管理するか** | 置き場所（製品共通・ハブ・各アプリ・ハブの外）× 区分。ハブの中にゴールデン・共通コード・共通トランザクション | データモデル | SVG（原本は draw.io） | ★★ | **✅** |
| **A-16** | **サービス HUB 案 A（今のハブを広げる）** | アプリ → 同期 API → ハブサービスのモジュール（在庫・マスタ・仕訳ゲートウェイ・採番・連結）→ Aurora 1 クラスタ。止まったときと強み | データの置き場所と管理 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-17** | **サービス HUB 案 B（共通ごとにサービスに分け、入口を置く）** | アプリと外部 → API の入口 → 共通サービス 5〜6 → イベントの通り道 → サービスごとのスキーマ。サービス HUB 案 A（図 A-16）と同じ骨格 | データの置き場所と管理 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-18** | **取引の時間の線引き** | 取引 23 件のうち 22 件を許容する遅れ 4 段（即時・分・時間・日次以降）に並べ（TR-52 は他のアプリに出ないため注記）、方式（同期 API・イベント・定時）を対応づけ。線の位置は案 | データモデル | SVG（原本は draw.io） | ★★ | **✅** |
| **A-19** | **システム構成のレイヤー** | 7 層 + 入口バー + 横断 3 帯。同期は入口を通る・アプリは自分のスキーマだけ・仕訳はゲートウェイ 1 経路を線で示す。生産管理は Java と仮置き | [システム構成](architecture/02-system.md) | SVG（原本は draw.io） | ★★ | **✅** |
| **A-20** | **GrowthNow 全体イメージ詳細（素案）** | ブループリントの配置のまま、AX 化・本体（入口・業務アプリ・サービス HUB・データ HUB と分析・横断）・データモデル・AI 駆動開発（過去の受託・SES の業務知識を含む）・開発 / インフラ（Ubuntu・Docker を含む）・請負・受託・SES と右列の数字を 1 枚に。製品・言語のアイコンとストレージ・データの図形つき | アーキテクチャ全体像 §1.1・PJ 運営ガイド §1.1・事前整理の計画 §2.2 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-21** | **同期 API の技術（候補）** | 呼ぶ側 → 呼び方 → 認証 → 入口 → 中の通り道 → 受ける側 → DB の 7 段に、推し・仮置き・候補を並べる。どの技術でも決める API の約束 6 点 | データの置き場所と管理 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-22** | **取引テーブルの汎化（素案）** | 上ほど汎化（取引ヘッダ・明細を 7W2H の列で）、中は 4 種（約定・移動・金銭・記録）、下は各アプリの個別テーブル 18 件。受注に 7W2H を当てた例つき | データモデル | SVG（原本は draw.io） | ★★ | **✅** |
| **A-23** | **サービス HUB とデータ HUB** | オーナーのイメージ。アプリ同士は直接つながずサービス HUB（SCM と取引の共通・中継）を通し、確定した取引とマスタは時間・日次でデータ HUB（唯一の正式データ）へ。P2P 21 本とハブ 7 本の比較つき | データの置き場所と管理 | SVG（原本は draw.io） | ★★ | **✅** |
| **A-24** | **GrowthNow のソフトウェアファクトリー（近い将来・素案）** | AI の自動ループを、両端を楕円の弧でつないだトラック型で描く（投入口 → 設計 → 開発 → テスト → リリース → 段階反映 → 打鍵 → 運用 → 投入口。工程の間は AI が承認）。設計で IaC も作り、リリースで IaC とアプリを反映し、運用・監視は AWS Ops Agent が調べてチケットにする。本番環境の操作は人へ回す例外。左の知識ベースに環境の知識 K11（案）、土台に AWS Ops Agent と IaC。ループの内側に「作る → AI のレビュー → AI の承認／差し戻し」と、例外だけ人へ呼ぶ枠。上段に人の仕事（知識ベースの整理・仕様と事業・例外の判断・打鍵の結果の確認）、左に知識ベース（AWS: S3・Glue Data Catalog・Aurora のアイコン）、左の知識ベースから投入口へ読む線。下段に設計・開発・テスト・リリースから実行の記録へ向かう矢印と、Actions × Claude Code の集計 → 改善案の PR → 人が取り込むループ。打鍵と土台に Playwright のロゴ | AI 駆動開発の将来像（§2.2。AI 駆動開発のブループリント〈図 A-10〉と並べる） | SVG（原本は draw.io） | ★★ | **✅** |
| **A-25** | **環境のデータが回る流れ（直近の形。案）** | 作る流れ（IaC のコード → PR と検査 → Actions の反映 → AWS の環境）と、読む流れ（環境のデータ → Claude Code・AWS Ops Agent が読み取りで調べて案を出す → 人が判断）。直すのは IaC の PR、復旧の操作は人が承認したものだけ | [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §9.10 | SVG（フロー） | ★ | **✅** |
| **A-26** | **3 つのエージェントチームと人の関門（案）** | 要件定義・設計・実装のチームと、間の関門 3 つ（要件の承認・設計の承認・受入）。チーム間はファイルとタグで渡す。下にハーネス・GitHub（案件ごとにアプリとインフラの 2 つ）・AWS の帯。マイグレのときに呼ぶチームは図 A-33 | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md) | SVG | ★★ | **✅** |
| **A-27** | **BDD のループ（案）** | 読む → テストの仕様（設計で決めた単体テスト仕様）を読む → テストを先に書く → 実装 → 回す → AI のレビュー → E2E とエビデンス → 人の受入。落ちたら戻る・人を呼んで止める・ループの外で守る | [インプリメント設計「BDD のループ」](implementation/09-bdd-loop.md)・インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-28** | **GitHub のリポジトリと AWS の置き場所（案）** | 案件ごとのアプリとインフラの 2 つのリポジトリ（置き場所・タグ・承認・2 つをまたぐ決まり）、共通のハーネスと知識（案件のメンバーは触らない）、Projects 1 枚、AWS の検証環境・エビデンス・仕様のカタログ | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-29** | **設計書のつながり（案）** | 要望 → 業務要件 → 機能 → 画面・API・バッチ・外部 IF → エンティティ、要件 → シナリオ → テスト。ID と外部キーでつなぎ、切れていないかを検査する | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-30** | **要件定義チーム（案）** | PMBOK 第 8 版の領域から引いた 6 担当と、SIer の要件定義に固有の 4 担当（業務要件・システム要件の機能・非機能・構成）。入力（RFP と議事録などを MCP で読む）・出すもの 12 種と RFP 項目一覧・入力の整理表・問合せ一覧・要件の承認 | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-31** | **設計チーム（案）** | 特許庁の設計書関連図・C4 モデル・arc42 から引いた 6 担当と BDD の 2 担当・単体テスト仕様の担当（test-designer）、ID のつながりの検査。書く順・出すもの・設計の承認 | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-32** | **ハーネスの部品と hooks（案）** | 汎用版のリポジトリ（写して同期する）・アプリのリポジトリ・各人の手元に置くものと、hooks H1〜H13 がセッションのどの時点で効くか | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-33** | **案件の種別とチーム** | PJ 管理チームが種別を確定し、マイグレか混在のときだけマイグレのチーム（現行の解析・非互換と変換の材料の 2 担当）を呼ぶ。データ移行は別の印で決め、移行手順書は全種別で作る。主と副の決め方と受入 | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-34** | **現新比較（案）** | 同じ入力を現行と新に流し、揺れる値を伏せて 8 観点で比べ、差を一致・許容・意図・不一致に分ける。golden master は AI が直せない | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-35** | **DB の設計から DDL とマイグレーションまで（案）** | 何で起こすか（Gherkin・画面定義・OpenAPI・エンティティ定義・決定表）。エンティティ定義の YAML → 生成器 → あるべき姿の DDL → Actions が次の版のマイグレーションを PR に足す → 検査・人の承認・反映。差分から作れないもの | インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **O-07** | **開発のループ** | 誰が・いつ・どこで・何を使って。外側＝案件の周回／内側＝やり直しの周回 | PJ 運営ガイド | SVG | ★★ | **✅** |
| **O-08** | **標準化の 2 軸** | 開発環境（直せる）とプロダクト（直せない）の対比 | [インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md) | SVG | ★★ | **✅** |
| **O-09** | **インプリメント設計の親とサブ** | 親 1 本とサブ設計 10 本（ツールと内容の設計 9 本を 3 つのまとまりで、知見集 1 本は AI 駆動開発のまとまりに）。扱う仕組みの ID つき | システムインプリメント設計 | SVG（原本は draw.io） | ★★ | **✅** |
| O-06 | 仕組み 35 項目の充足状況 | ✅3 / 🔶12 / ❌20 の分布 | システムインプリメント設計 | SVG（ヒートマップ） | ★ | ⬜ |
| **R-03** | **フェーズ × 成果物** | 横軸=フェーズ / 縦軸=成果物の系統 / 矢印=依存。束ね方と紐づきを統合 | 成果物一覧 | SVG | ★★ | **✅** |

### How much — いくら

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| M-01 | 価格比較 | D365 @20,000 / 現状 @400 / GrowthNow @8,000 | 企画書 | SVG（棒） | ★★ | ⬜（価格と業務範囲のポジショニング〈図 Y-02〉が同じ内容を扱うため、作るかは未定） |
| M-02 | 収益モデル | ライセンス / 初期移行 / 受託 / コンサルの構成 | 企画書 | SVG | ★ | ⬜ |
| M-03 | 開発費と回収 | 投資とリターンの時系列 | 企画書 | SVG | ★ | ⬜ |

---

## 3. 集計

| 観点 | 件数 | うち ★★ |
|---|---|---|
| Why | 8 | 7 |
| What | 6 | 5 |
| Who | 3 | 2 |
| When | 3 | 1 |
| Where | 4 | 4 |
| How | 46 | 43 |
| How much | 3 | 1 |
| ERP 入門シリーズ | 15 | 15 |
| **合計** | **88** | **78** |

**実装済みは 69 件**（A-01〜A-35 / H-02 / O-01 / O-04 / O-05 / O-07 / O-08 / O-09 / E-01 / E-04 / E-05 / R-03 / N-01 / Y-01 / Y-02 / Y-04 / Y-05 / Y-06 / Y-07 / Y-08 / B-01〜B-15）、**残り 19 件**。★★ 78 件のうち 68 件が実装済み。

---

## 4. 作る順

| 順 | 図 | 理由 |
|---|---|---|
| 第 1 | ドキュメント立ち位置（図 O-01）✅ / **製品全体像（図 T-01）** / **人と AI の分担（図 H-01）** | 読み手が迷わないための土台。製品全体像は、唯一の全体像が目視書き起こしのため |
| 第 2 | **外部 IF 関連図（図 T-03）** / ERP モジュール間のデータの流れ（図 T-04） / **ドキュメント配置（図 E-02）** / 開発プロセスとゲート（図 O-02） | 要件定義の本体に要る |
| 第 3 | 「全データ保有」と「アドオン拡張」の対立（図 T-06） / システム全体構成（図 E-01）✅ / マルチテナント分離方式の比較（図 E-03） / 顧客改修受付の仕組み（図 O-04）✅ / 標準化の単位（図 O-05）✅ | 概要設計に要る |
| 第 4 | 目標 120 億への道筋（図 Y-01）✅ / 価格と業務範囲のポジショニング（図 Y-02）✅ / 価格比較（図 M-01） | 投資判断資料。未決の Q-14（@8,000 円を正当化する価値）が決まってから（旧 Q-13 は D-16 で決定） |
| 第 5 | 残り | — |

---

## 5. 表現手段の使い分け

| 手段 | 使う場面 | 注意 |
|---|---|---|
| **インライン SVG** | 既定。構造・流れ・比較 | 配色は CSS 変数（`var(--text)` 等）でテーマに追従させる |
| JavaScript | 絞り込み・切り替えが要るもの（外部 IF 関連図〈図 T-03〉等） | **外部 CDN を使わない**。素の DOM 操作で書く |
| Markdown の表 | 一覧・集計 | 関係を表すのには向かない |
| draw.io / AWS 構成図 | インフラ構成（システム全体構成。図 E-01） | 既存 Skill（`/company-diagram-v2` 等）がある |

### 文字で図を描かない

**囲み罫線や矢印で作る「文字の図」は使わない。** 視認性が低く、折り返しで崩れ、検索もできないためだ。

| 用途 | 使うもの |
|---|---|
| 関係・流れ・比較 | **SVG** |
| ディレクトリ構成 | コードブロック（これは図ではなく構造の列挙） |
| 式・コマンド | コードブロック |

### リンクは必ずクリックできる形にする

| 書き方 | 結果 |
|---|---|
| `[表示文字](URL)` | ✅ クリックできる |
| URL をコードスパンに入れる | ❌ クリックできない |
| 裸の URL | ❌ クリックできない |
| 全角 `【表示文字】(URL)` | ❌ **リンクにならない** |

L0 の検査 H がこの 3 つを警告する。

### 種別は形で表す

何がアプリで何がデータかを形で区別する。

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

各図の右上の「⤢ 拡大」ボタン（または図そのもの）をクリックすると全画面表示になり、＋／−／等倍で倍率を変えられる（Esc または背景クリックで閉じる）。

### 形と色の使い分け

「どこで動くか」を形で区別する。

| 対象 | 形 |
|---|---|
| 手元（ローカル端末） | 角丸パネル（破線の囲み） |
| 繰り返す工程 | **円環**（直線だと「終わる」と言ってしまう） |
| クラウド | **雲の形** |
| 文書 | **書類の形**（下辺が波打つ） |
| 文書群 | 書類を**重ねる** |
| 担い手 | **円の台座にアイコン**（人 / AI / Git / サーバ / 鍵 / DB 等 9 種） |

アイコンはすべてパスで描く（外部アセットを読まない方針のため）。

### 書き方の決まり

1. `<svg viewBox="...">` を**行頭から**書く（生成器が素通しする条件）
2. `role="img"` と `aria-label` を付ける
3. `style="width:100%;height:auto;max-width:NNNpx"` で横はみ出しを防ぐ
4. 色は `var(--text)` `var(--muted)` `var(--border)` `var(--bg2)` `var(--bg3)` `var(--accent)` を使う
5. 強調だけ固定色を使ってよい（締切の赤、未決の橙）

---

## 関連

- [PJ 運営ガイド](pj-operation-guide.md)
- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
