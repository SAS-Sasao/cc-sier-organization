# 01 — ビジネスアーキテクチャ（事業の全体・顧客・訴求点と、業務の流れ）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-01** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | A-2・A-4・A-5・A-9・B-2・B-3 |
| 対象 | GrowthNow の事業の全体（入口の事業と GrowthNow）でどこから収益を取るか、誰に何を訴えるか、業務のどこが減るか |
| 答える問い | 旧 Q-13「既存の 830 社・18 万 Lic は移行対象か、新規開拓か」（D-16 で決定）・**Q-14**「@8,000 円（現状比 20 倍）を正当化する価値は何か」 |
| 数字の出どころ | [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1.1（ブループリントの目視書き起こし）。ターゲットと道筋は D-16（2026-12-17 オーナー決定）。DX のレベルは経済産業省・IPA「DX推進指標」のガイダンス（2026 年 8 月） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md) / [未決事項台帳](../open-questions.md) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: ビジネスアーキテクチャ<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">アーキテクチャシリーズ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体像ほか 7 本。製品の構造</text>
  <rect x="572" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 1 本 + 10 本。開発の仕組み</text>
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

## 0. 先に結論

| 問い | いま言えること | 言えないこと |
|---|---|---|
| **どこで収益を取るか** | 入口の事業（AX コンサルティング・AX マイグレーション・受託開発・SES）は一回・人月の収益、GrowthNow は月額で積み上がる収益。**既存顧客は GrowthNow へ広げ、新規顧客は AX マイグレーション・AX コンサルティングから GrowthNow へつなげる**（D-16） | 入口の事業の単価・件数と、GrowthNow へ移る割合 |
| **誰に売るか** | **国内の中小企業で、製造・販売が主、年商 20 億円以上が目安、DX レベル 3 以下**（D-16。最終的なターゲット（図 Y-08））。既存の勤怠・経費・明細の利用企業と、案件で取引のある企業から当たる | 条件に合う企業が何社あるか。既存 830 社のうち何社が合うか |
| **何を訴えるか** | **守り**: 業務を 1 つにして二重入力と突合を減らす。大手 ERP より安い。自社で直せる。**攻め**: 1 つに持ったデータで、受注ごとの人件費込みの利益や資金の見通しを月次を待たずに出し、値決めや人の配置を決められる（案。§3.2） | どれも連携層・課金単位・分析基盤の未決に依存する |
| **どこが減るか** | 工程の間の受け渡しを **10 箇所**洗い出した（9 箇所は人手を想定、1 箇所は未確認）。連携層だけで消せるのは 2 箇所 | **顧客の実業務は 1 社も見ていない。削減時間は 1 件も測っていない** |
| **120 億に届くか** | 一律 @8,000 円なら、既存 18 万ライセンスの **69%（12.5 万）が移れば年 120 億**（ライセンスフィーだけ） | 何割が移るか。120 億が年額か累計か |
| **@8,000 円は見合うか** | 1 社あたり**年 約 1,979 万円**増える（置き換わる他製品の費用は引いていない）。埋めるには、全従業員の工数の 1〜2% の削減か、売上の約 1.0% の利益の改善が要る | 課金の単位（Q-41） |

**表記**: 決定には決定番号（D-16 等）を付ける。「（案）」と「素案」は執筆者の案でオーナー未確認、「（見立て）」はオーナーの見立てで決定ではない。指示の経緯は[改版履歴](../revision-history.md)に、決定の発言の原文は[未決事項台帳](../open-questions.md)の D-16 に、確かめていないことは[確認事項一覧](../verification-items.md)に置く。

---

## 1. 事業の全体像 — どこで収益を取るか

GrowthNow はアプリケーションだけの事業ではない。**顧客と最初に関係を作る入口の事業**と、**月額で積み上がる GrowthNow** の 2 層で整理する。全体イメージ詳細（図 A-20。[アーキテクチャ全体像](00-overview.md) §1.1）の AX 化・請負・受託・SES の段もここに入る。

**図 Y-06** 事業の全体と、GrowthNow への道筋

<!-- diagram:y-06 -->

<svg viewBox="0 0 1160 510" role="img" aria-label="事業の全体と、GrowthNow への道筋。左に顧客 3 種（既存の勤怠・経費・明細の利用企業、既存の案件で取引のある企業、新規の DX レベル 3 以下の中小企業: 製造・販売、年商 20 億円以上の目安、国内）。中央に入口の事業 4 つ（AX コンサルティング、AX マイグレーション、受託開発・ERP カスタマイズ、SES）で、一回・人月の収益。右に GrowthNow で、ライセンスフィー（月額）・初期移行費用・受託追加開発・導入と活用の AX コンサルの 4 つの収益。顧客はどれも、国内・中小・DX レベル 3 以下・製造と販売・年商 20 億円以上の目安の条件で絞る。緑の実線は D-16（オーナー決定）の道筋で、AX コンサルティングと AX マイグレーションから GrowthNow へ、既存顧客（勤怠・経費・明細の利用企業と、案件で取引のある企業）から GrowthNow へ広げるアップセル。案件の取引先の売り方の目安として、ERP カスタマイズと AX の取引先は置き換え（執筆者の読み）、SES と ERP と無関係の受託の取引先はクロスセルにもなる（オーナーの見立て 2026-12-18）。受託開発からは将来の素案として点線。下に、原価の側の土台として AI 駆動開発。" style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="y6a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="y6g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker></defs>
  <text x="20" y="30" font-size="13.5" font-weight="700" fill="var(--accent2)">顧客（どれも §2.1 の条件で絞る）</text>
  <text x="340" y="30" font-size="13.5" font-weight="700" fill="var(--accent2)">入口の事業（一回・人月の収益）</text>
  <text x="740" y="30" font-size="13.5" font-weight="700" fill="var(--accent2)">GrowthNow（月額で積み上がる収益）</text>
  <rect x="20" y="84" width="260" height="92" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="105" font-size="13" font-weight="700" fill="var(--text)">既存: 勤怠・経費・明細の利用企業</text>
  <text x="32" y="124" font-size="10.5" fill="var(--muted)">現状クラウドサービスの 830 社・18 万 Lic</text>
  <text x="32" y="140" font-size="10.5" fill="var(--muted)">と読める（Q-15: 数字の突き合わせ）</text>
  <text x="32" y="156" font-size="10.5" fill="var(--muted)">業種・規模の内訳は未確認</text>
  <rect x="20" y="192" width="260" height="88" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="213" font-size="13" font-weight="700" fill="var(--text)">既存: 案件で取引のある企業</text>
  <text x="32" y="232" font-size="10.5" fill="var(--muted)">AX・受託・SES・ERP カスタマイズの取引先</text>
  <text x="32" y="248" font-size="10.5" fill="var(--muted)">ERP カスタマイズ・AX → 置き換え（読み）</text>
  <text x="32" y="264" font-size="10.5" fill="var(--muted)">SES・無関係の受託 → クロスセルにも（見立て）</text>
  <rect x="20" y="292" width="260" height="108" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="32" y="313" font-size="13" font-weight="700" fill="var(--text)">新規: DX レベル 3 以下の中小企業</text>
  <text x="32" y="332" font-size="10.5" fill="var(--muted)">業種: 製造（生産管理）・販売</text>
  <text x="32" y="348" font-size="10.5" fill="var(--muted)">規模: 年商 20 億円以上（目安）</text>
  <text x="32" y="364" font-size="10.5" fill="var(--muted)">地域: 国内（当面）</text>
  <text x="32" y="380" font-size="10.5" fill="var(--muted)">オーナー決定 D-16</text>
  <rect x="340" y="84" width="300" height="64" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="352" y="105" font-size="13" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="352" y="124" font-size="10.5" fill="var(--muted)">業務と AI 活用の支援 / コンサルフィー</text>
  <rect x="340" y="164" width="300" height="64" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="352" y="185" font-size="13" font-weight="700" fill="var(--text)">AX マイグレーション</text>
  <text x="352" y="204" font-size="10.5" fill="var(--muted)">現行レガシーの移行 / 請負</text>
  <rect x="340" y="244" width="300" height="64" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="352" y="265" font-size="13" font-weight="700" fill="var(--text)">受託開発・ERP カスタマイズ</text>
  <text x="352" y="284" font-size="10.5" fill="var(--muted)">他新規開発・AI 受託開発 / 請負</text>
  <rect x="340" y="324" width="300" height="64" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="352" y="345" font-size="13" font-weight="700" fill="var(--text)">SES</text>
  <text x="352" y="364" font-size="10.5" fill="var(--muted)">要員の提供 / 人月</text>
  <line x1="280" y1="234" x2="306" y2="234" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="280" y1="346" x2="306" y2="346" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="306" y1="116" x2="306" y2="356" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="306" y1="116" x2="336" y2="116" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#y6a)"/>
  <line x1="306" y1="196" x2="336" y2="196" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#y6a)"/>
  <line x1="306" y1="276" x2="336" y2="276" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#y6a)"/>
  <line x1="306" y1="356" x2="336" y2="356" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#y6a)"/>
  <rect x="740" y="84" width="400" height="304" rx="12" fill="color-mix(in srgb,var(--ok) 7%,var(--bg2))" stroke="var(--ok)" stroke-width="2"/>
  <text x="756" y="108" font-size="14" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="1124" y="108" text-anchor="end" font-size="10.5" fill="var(--muted)">全業務アプリ + 全データを保有</text>
  <rect x="756" y="122" width="368" height="54" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="768" y="143" font-size="12" font-weight="700" fill="var(--text)">ライセンスフィー（月額・継続）</text>
  <text x="768" y="162" font-size="10.5" fill="var(--muted)">@8,000 円 / 月の想定。課金単位は Q-41</text>
  <rect x="756" y="186" width="368" height="54" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="768" y="207" font-size="12" font-weight="700" fill="var(--text)">初期移行費用（一回）</text>
  <text x="768" y="226" font-size="10.5" fill="var(--muted)">既存データの取り込み・名寄せ</text>
  <rect x="756" y="250" width="368" height="54" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="768" y="271" font-size="12" font-weight="700" fill="var(--text)">受託追加開発・アドオン（一回）</text>
  <text x="768" y="290" font-size="10.5" fill="var(--muted)">ユーザー固有アドオン環境</text>
  <rect x="756" y="314" width="368" height="54" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="768" y="335" font-size="12" font-weight="700" fill="var(--text)">導入・活用の AX コンサル（一回）</text>
  <text x="768" y="354" font-size="10.5" fill="var(--muted)">製品の「コンサル不要」と逆向き（§1.3）</text>
  <line x1="640" y1="116" x2="736" y2="116" stroke="var(--ok)" stroke-width="2.4" marker-end="url(#y6g)"/>
  <text x="688" y="108" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">導入へつなぐ</text>
  <line x1="640" y1="196" x2="736" y2="196" stroke="var(--ok)" stroke-width="2.4" marker-end="url(#y6g)"/>
  <text x="688" y="188" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">移行先に提案</text>
  <line x1="640" y1="276" x2="736" y2="276" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#y6g)"/>
  <text x="688" y="268" text-anchor="middle" font-size="10" fill="var(--muted)">将来（素案）</text>
  <path d="M20,234 H10 V62 H940 V80" fill="none" stroke="var(--ok)" stroke-width="2.4" marker-end="url(#y6g)"/>
  <path d="M150,84 V62" fill="none" stroke="var(--ok)" stroke-width="2.4"/>
  <rect x="370" y="52" width="260" height="20" rx="4" fill="var(--bg2)"/>
  <text x="500" y="66" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">既存顧客は GrowthNow へ広げる（アップセル。D-16）</text>
  <rect x="20" y="420" width="1120" height="48" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="580" y="449" text-anchor="middle" font-size="12" fill="var(--text)"><tspan font-weight="700">AI 駆動開発（Claude Code）</tspan> — 自社の開発力。受託・移行・GrowthNow の開発の原価を下げる（原価の側に置いたのは執筆者の整理）</text>
  <text x="580" y="494" text-anchor="middle" font-size="10.5" fill="var(--muted)">緑の実線は D-16（オーナー決定 2026-12-17）の道筋。取引先の箱の置き換え・クロスセルは読みと見立てで未決。入口の事業の売上と、GrowthNow へ移る割合は、まだ 1 つも数字が無い</text>
</svg>

<!-- /diagram:y-06 -->

### 1.1 事業ごとの収益の取り方

| 事業 | 何を売るか | 収益の形 | GrowthNow とのつながり |
|---|---|---|---|
| **GrowthNow ライセンス** | 全業務アプリ + 全データの保有 | **月額・継続**（@8,000 円 / 月の想定。Q-41: 課金単位） | 本体 |
| GrowthNow 初期移行費用 | 現行システムからの取り込み・名寄せ | 一回 | 導入のたびに発生 |
| GrowthNow 受託追加開発 | 個社向けのアドオン | 一回 | 導入後の拡張 |
| GrowthNow 導入・活用の AX コンサル | 導入と活用の支援 | 一回 | 導入後。入口の AX コンサルティングとの分け方は §1.3（案） |
| **AX コンサルティング** | 業務と AI 活用の支援 | 一回（コンサルフィー） | **入口**。GrowthNow の導入につなげる（D-16） |
| **AX マイグレーション** | 現行レガシーの移行 | 一回（請負） | **入口**。移行先として GrowthNow を提案する（D-16） |
| 受託開発・ERP カスタマイズ | 他新規開発・AI 受託開発・ERP のカスタマイズ | 一回（請負） | 将来の移行先として GrowthNow（素案） |
| SES | 要員の提供 | 人月 | 業務知識の蓄積（使ってよい範囲は N31: 過去案件の知識を読ませる範囲） |

- 出どころはブループリントと全体イメージ詳細。導入・活用の AX コンサルを入口と導入後に分けたのは執筆者
- AI 駆動開発は収益源ではなく、受託・移行・GrowthNow の開発を安く速くする**原価の側**に置いた（案。外販にするかは未確認）
- **単価・件数・粗利は、どの事業も手元に無い。** ブループリントの数字（6 億・830 社・18 万 Lic）は現状クラウドサービスのもの

### 1.2 GrowthNow へつなげる道筋

道筋は 3 本（D-16）。売り方の言葉は、**アップセル** = いま買っている自社製品の上位・拡張を売る、**置き換え** = 他社製品やレガシーの代わりに入れる、**クロスセル** = 別の製品を合わせて売る、の意味で使う（分け方は案）。

| # | 道筋 | 対象 | 売り方 | 取る収益 |
|---|---|---|---|---|
| 1 | **AX マイグレーション → GrowthNow** | DX レベル 3 以下の企業（§2.5）、案件の取引先 | 移行先として提案する | 移行の請負 → ライセンス + 初期移行費用 |
| 2 | **AX コンサルティング → GrowthNow** | 同上 | 業務の見直しの結果として導入する | コンサルフィー → ライセンス |
| 3 | **既存顧客 → GrowthNow** | 勤怠・経費・明細の利用企業 | **アップセル**。勤怠・経費・明細 → HCM・会計 → ERP と段階的に広げる（案） | 単価の引き上げ（@400 → @8,000 円）+ 初期移行費用 |
| 3 | 同上 | 案件で取引のある企業 | ERP カスタマイズ・AX の取引先は**置き換え**（案）。SES・ERP と無関係の受託の取引先は**クロスセル**にもなる（見立て） | ライセンス + 初期移行費用 |

- 道筋 1・2 は、**入口の事業で先に売上が立ち、GrowthNow の売上は後から積み上がる**。GrowthNow へ移る割合と時期の実績はまだ無い
- 道筋 3 のうち勤怠・経費・明細の利用企業の分が、§5 の 120 億の計算そのもの。案件の取引先の分は入っていない
- 830 社とはすでに契約があり、勤怠・経費・明細のデータも手元にある。新規より獲得の費用がかからず、データの引き継ぎ（§3.1 の訴求点 2）がそのまま言える。これが道筋 3 の強み（案）
- 830 社の全部が §2.1 の条件に合うわけではない。合う企業には ERP まで、合わない企業には HCM・会計までを提案する分け方が考えられる（案）
- 受託開発・ERP カスタマイズからの移行（図 Y-06 の点線）は、全体イメージ詳細の「将来の移行」の矢印を写した素案

**気をつけること**（案。顧客には確かめていない）

| 売り方 | 気をつけること |
|---|---|
| アップセル | 単価が一度に 20 倍になると移りにくい。段階的に広げるのはこのため。課金をモジュール別にする素案（§6.3）と合う |
| 置き換え | 改修を請けている ERP を置き換えると、その改修の売上は減る |
| クロスセル | SES・受託の窓口は情報システム部門や開発の担当であることが多く、ERP を決める部門とは別。**客先で知った業務やシステムの情報を営業に使うと、契約の守秘義務に触れるおそれがある**（契約は確かめていない。営業での利用は N31: 過去案件の知識を読ませる範囲 の問いに入っておらず、扱いは未決。確認事項一覧の AR-01-39） |

### 1.3 収益の性質と、ぶつかるところ

- **事業の規模（120 億）はライセンスの側で作る**と読める。入口の事業の売上を含むかは未確認（§5）
- 製品の売り文句と収益が逆を向く。「顧客が自分で改修できる」「コンサル不要」を進めるほど、受託追加開発と AX コンサルフィーは減る。どちらを主にするかは経営判断（Q-01: 顧客が改修できる範囲 / Q-06: 「BI 不要」の水準）
- 入口の AX コンサルティング（導入前の業務の見直し）と、製品が目指す「コンサル不要」（導入後の分析・活用）は対象の時期が違う、という読み方はできる（案）

---

## 2. 誰に売るか — 最終的なターゲット

**図 Y-08** 最終的なターゲット — 狙う顧客と、どこから当たるか

<!-- diagram:y-08 -->

<svg viewBox="0 0 1160 556" role="img" aria-label="最終的なターゲット。左は条件を入れ子の枠で絞った図で、外から法人 233 万社・企業 163 万社（ブループリントの数字。2 つの関係と国内かは未確認）、中小企業・年商 20 億円以上（目安）、製造（生産管理）・販売が主、DX レベル 3 以下（狙う顧客、D-16）。社数は外側以外は未確認。レベル 4〜5 は未決。一番内側を 2 つに分け、レベル 0〜1 は DX が進んでいない企業で、入口は AX コンサルティングと AX マイグレーション、訴求は守り（案）。レベル 2〜3 は既存システムの移行の対象で、入口は AX マイグレーションか直接の導入（未確認）、訴求は攻め（案）。右はどこから当たるか: 既存の勤怠・経費・明細の利用企業（830 社）はアップセル（D-16）で、勤怠・経費・明細から HCM・会計・ERP へ段階的に広げる案。既存の案件で取引のある企業は、ERP カスタマイズと AX の取引先は置き換え（案）、SES と ERP と無関係の受託の取引先はクロスセル（見立て）。新規は入口の事業から（D-16）。" style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="y8g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker></defs>
  <rect x="20" y="40" width="700" height="470" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="36" y="67" font-size="13.5" font-weight="700" fill="var(--text)">法人 233 万社・企業 163 万社</text>
  <text x="704" y="67" text-anchor="end" font-size="10.5" fill="var(--muted)">ブループリントの数字（関係と国内かは未確認）</text>
  <rect x="40" y="84" width="660" height="414" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="56" y="111" font-size="13.5" font-weight="700" fill="var(--text)">中小企業・年商 20 億円以上（目安）</text>
  <text x="684" y="111" text-anchor="end" font-size="10.5" fill="var(--muted)">社数は未確認</text>
  <rect x="60" y="128" width="620" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="76" y="155" font-size="13.5" font-weight="700" fill="var(--text)">製造（生産管理）・販売が主</text>
  <text x="664" y="155" text-anchor="end" font-size="10.5" fill="var(--muted)">社数は未確認</text>
  <rect x="80" y="172" width="580" height="302" rx="12" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4"/>
  <text x="96" y="199" font-size="13.5" font-weight="700" fill="var(--text)">DX レベル 3 以下 — 狙う顧客（D-16）</text>
  <text x="644" y="199" text-anchor="end" font-size="10.5" fill="var(--muted)">レベル 4〜5 は未決（N40）</text>
  <rect x="100" y="214" width="265" height="240" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2"/>
  <text x="116" y="244" font-size="15" font-weight="700" fill="var(--warn)">レベル 0〜1</text>
  <text x="116" y="266" font-size="12.5" font-weight="700" fill="var(--text)">DX が進んでいない</text>
  <line x1="116" y1="280" x2="349" y2="280" stroke="var(--border)"/>
  <text x="116" y="302" font-size="11" fill="var(--text)">入口: AX コンサルティング・</text>
  <text x="116" y="324" font-size="11" fill="var(--text)">　AX マイグレーション（道筋 1・2）</text>
  <text x="116" y="346" font-size="11" fill="var(--text)">訴求: 守り — 二重入力と突合を</text>
  <text x="116" y="368" font-size="11" fill="var(--text)">　減らす（案）</text>
  <text x="116" y="390" font-size="11" fill="var(--muted)">業務の見直しとシステムの入れ替えの</text>
  <text x="116" y="412" font-size="11" fill="var(--muted)">両方が要る（案）</text>
  <rect x="375" y="214" width="265" height="240" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="391" y="244" font-size="15" font-weight="700" fill="var(--ok)">レベル 2〜3</text>
  <text x="391" y="266" font-size="12.5" font-weight="700" fill="var(--text)">既存システムの移行の対象</text>
  <line x1="391" y1="280" x2="624" y2="280" stroke="var(--border)"/>
  <text x="391" y="302" font-size="11" fill="var(--text)">入口: AX マイグレーション、または</text>
  <text x="391" y="324" font-size="11" fill="var(--text)">　直接の導入（どちらかは未確認）</text>
  <text x="391" y="346" font-size="11" fill="var(--text)">訴求: 攻め — 1 つに持ったデータで</text>
  <text x="391" y="368" font-size="11" fill="var(--text)">　経営を決める（案）</text>
  <text x="391" y="390" font-size="11" fill="var(--muted)">部門ごとのシステムの寄せ集めを</text>
  <text x="391" y="412" font-size="11" fill="var(--muted)">1 つにまとめる（案）</text>
  <text x="770" y="30" font-size="13.5" font-weight="700" fill="var(--accent2)">どこから当たるか</text>
  <rect x="770" y="70" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="782" y="91" font-size="13" font-weight="700" fill="var(--text)">既存: 勤怠・経費・明細の利用企業</text>
  <text x="782" y="110" font-size="10.5" fill="var(--muted)">830 社・18 万 Lic と読める（Q-15）</text>
  <text x="782" y="126" font-size="10.5" fill="var(--muted)">→ アップセル（道筋 3。D-16）</text>
  <text x="782" y="142" font-size="10.5" fill="var(--muted)">勤怠・経費・明細 → HCM・会計 → ERP（案）</text>
  <text x="782" y="158" font-size="10.5" fill="var(--muted)">条件に合わない企業は HCM・会計まで（案）</text>
  <line x1="770" y1="125" x2="664" y2="125" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#y8g)"/>
  <rect x="770" y="200" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="782" y="221" font-size="13" font-weight="700" fill="var(--text)">既存: 案件で取引のある企業</text>
  <text x="782" y="240" font-size="10.5" fill="var(--muted)">ERP カスタマイズ・AX → 置き換え（案）</text>
  <text x="782" y="256" font-size="10.5" fill="var(--muted)">SES・ERP と無関係の受託</text>
  <text x="782" y="272" font-size="10.5" fill="var(--muted)">　→ クロスセルにもなる（見立て）</text>
  <text x="782" y="288" font-size="10.5" fill="var(--muted)">数と内訳は未確認</text>
  <line x1="770" y1="255" x2="664" y2="255" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="5 4" marker-end="url(#y8g)"/>
  <rect x="770" y="330" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="782" y="351" font-size="13" font-weight="700" fill="var(--text)">新規</text>
  <text x="782" y="370" font-size="10.5" fill="var(--muted)">入口の事業から（道筋 1・2。D-16）</text>
  <text x="782" y="386" font-size="10.5" fill="var(--muted)">AX マイグレーション・AX コンサルティング</text>
  <text x="782" y="402" font-size="10.5" fill="var(--muted)">届け方はマーケティング素案（A-9）で決める</text>
  <line x1="770" y1="385" x2="664" y2="385" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#y8g)"/>
  <text x="580" y="540" text-anchor="middle" font-size="10.5" fill="var(--muted)">緑の実線は D-16（オーナー決定）。点線は売り方が案・見立てで未決。外側の 233 万社・163 万社（ブループリント）を除き、どの層も社数は未確認。実際の振り分けは戦略・体制と IT システムの 2 群の組み合わせで決める（§2.5.4）</text>
</svg>

<!-- /diagram:y-08 -->

### 2.1 狙う顧客層

条件は D-16。DX の進み具合は §2.5 で判定する。

| 軸 | 条件 | 確かめること |
|---|---|---|
| 地域 | **国内**（当面） | — |
| 規模 | **中小企業**、**年商 20 億円以上**が目安 | 中小企業基本法（第 2 条）の定義は資本金と従業員数で、年商では決まっていない。どちらの物差しで絞るかは未確認 |
| 業種 | **製造（生産管理）・販売**が主 | GrowthNow の ERP 群（販売管理・生産管理・店舗管理。D-09）と合う。生産の形態は N36（既存 830 社のうち製造業は何社で、どの生産形態か） |
| DX の進み具合 | **DX 推進指標のレベル 3 以下**。0〜1 は DX が進んでいない企業、2〜3 は既存システムの移行の対象 | レベル 4 以上を入れるかとしきい値は未決（N40: DX レベルのしきい値） |

### 2.2 既存顧客への当て方

| 既存顧客 | 当て方 | 確かめること |
|---|---|---|
| **勤怠・経費・明細の利用企業**（現状クラウドサービスの 830 社・18 万 Lic と読める。Q-15: 現状クラウドサービスの正体） | 道筋 3 のアップセル（§1.2） | 830 社のうち §2.1 の条件に合う社数。いま販売・生産・会計を何で運用しているか |
| **案件で取引のある企業**（AX・受託・SES・ERP カスタマイズの取引先。数は未確認） | 置き換え・クロスセル（§1.2）。レガシーを抱えていれば道筋 1・2 の入口から入る（案） | 取引先の数と内訳 |

### 2.3 新規顧客の獲得

- 入口は道筋 1・2。DX レベル 0〜1 の企業には、いきなり ERP を入れ替えるのではなく、レガシーの移行や業務の見直しを先に請けて関係を作る（案）
- 届け方（直販・販売パートナー・展示会・Web など）は、企画の成果物「マーケティング素案」（A-9）で決める
- 市場の大きさはブループリントの法人 233 万社・企業 163 万社まで。**§2.1 の条件で絞った社数は無い**

### 2.4 まだ数字が無いもの

| 要るもの | 何に使うか | 取り方 |
|---|---|---|
| §2.1 の条件に合う国内の企業数 | 市場の大きさ（企画の成果物「ターゲット市場・顧客像」） | 公的統計（経済センサス等）や企業データベース。**どれを使えるかは未確認** |
| 既存 830 社の業種・規模の内訳 | 道筋 3 の対象の数 | 現状クラウドサービスの契約データ（N36 と同じ） |
| 案件の取引先の数と内訳 | 道筋 1・2、置き換え・クロスセルの対象の数 | 社内の案件の記録 |
| 入口の事業の単価・件数と、GrowthNow へ移る割合 | 120 億の道筋を入口の側から組む（企画の成果物「目標と達成シナリオ」） | 過去の案件の実績、または仮置き |
| 顧客ごとの DX レベル | 入口の振り分け（§2.5） | ヒアリング。既存顧客は案件の担当から聞く（案） |

### 2.5 DX レベルの判定 — DX 推進指標で測る

物差しは、経済産業省と情報処理推進機構（IPA）の「DX 推進指標」（2026 年 2 月改訂）。**顧客の成熟度レベルをヒアリングで聞き取り、そのレベルで判定する。** 出典は [「DX推進指標」のガイダンス](https://www.meti.go.jp/policy/it_policy/investment/dx-suishin-guidance.pdf)（2026 年 8 月、84 ページ。以下「ガイダンス」）。本節のページ番号は PDF のページ番号（下端に印刷されたページ番号より 1 大きい）。

**図 Y-07** DX レベルの判定と入口への振り分け（案）

<!-- diagram:y-07 -->

<svg viewBox="0 0 1160 440" role="img" aria-label="DX レベルの判定と入口への振り分け。上に DX 推進指標の成熟度レベル 0〜5（未着手、一部の部門で散発的、全社戦略に基づく一部の部門、各部門、不断の見直しと部門横断、社会価値の創出）。レベル 0〜1 は DX が進んでいない企業、レベル 2〜3 は既存システムの移行の対象（オーナー決定 2026-12-18）、レベル 4〜5 は狙う範囲に入れるかが未決。下に 2 行 2 列の振り分け案: 横は戦略・体制の設問 4・10・17、縦は IT システムの設問 23・24・25 のレベル（0〜1 / 2〜3）。両方 0〜1 は AX コンサルティングから AX マイグレーション、戦略 2〜3 で IT 0〜1 は AX マイグレーション、戦略 0〜1 で IT 2〜3（IT の方針はあるが DX 戦略が明確でない）は AX コンサルティング、両方 2〜3 は既存システムの移行で GrowthNow へ。データの設問 5・6 は訴求点の選び方、人材の設問 22 は伴走の重み、定量指標のデータ鮮度・決算の日数・業務のデジタル化率は削減の根拠に使う。どちらかがレベル 4 以上の企業としきい値は未決。" style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="20" y="22" font-size="13.5" font-weight="700" fill="var(--accent2)">DX 推進指標の成熟度レベル（全設問共通の考え方）と、狙う範囲</text>
  <rect x="20" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--warn) 10%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="110" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 0</text>
  <text x="110" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">未着手</text>
  <rect x="208" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--warn) 10%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="298" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 1</text>
  <text x="298" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">一部の部門で散発的</text>
  <rect x="396" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--ok) 10%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="486" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 2</text>
  <text x="486" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">全社戦略・一部の部門</text>
  <rect x="584" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--ok) 10%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="674" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 3</text>
  <text x="674" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">全社戦略・各部門</text>
  <rect x="772" y="66" width="180" height="52" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="862" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 4</text>
  <text x="862" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">不断の見直し・部門横断</text>
  <rect x="960" y="66" width="180" height="52" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="1050" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 5</text>
  <text x="1050" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">社会価値を創出</text>
  <path d="M20,60 V54 H388 V60" fill="none" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="204.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">DX が進んでいない</text>
  <path d="M396,60 V54 H764 V60" fill="none" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="580.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ok)">既存システムの移行の対象（オーナー決定 12/18）</text>
  <path d="M772,60 V54 H1140 V60" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="956.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--muted)">狙う範囲に入れるかは未決（N40）</text>
  <text x="20" y="146" font-size="13.5" font-weight="700" fill="var(--accent2)">2 つの群がどちらもレベル 3 以下なら狙う範囲。群のレベルで入口へ振り分ける（群への当て方と振り分けは執筆者の案）</text>
  <text x="550" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">戦略・体制の設問（4・10・17）のレベル</text>
  <text x="400.0" y="200" text-anchor="middle" font-size="11" fill="var(--muted)">レベル 0〜1</text>
  <text x="700.0" y="200" text-anchor="middle" font-size="11" fill="var(--muted)">レベル 2〜3</text>
  <text x="20" y="268.0" font-size="12" font-weight="700" fill="var(--text)">IT システムの設問</text>
  <text x="20" y="286.0" font-size="12" font-weight="700" fill="var(--text)">（23・24・25）のレベル</text>
  <text x="238" y="258.0" text-anchor="end" font-size="11" fill="var(--muted)">レベル 0〜1</text>
  <text x="238" y="354.0" text-anchor="end" font-size="11" fill="var(--muted)">レベル 2〜3</text>
  <rect x="256" y="210" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="270" y="236" font-size="13" font-weight="700" fill="var(--text)">AX コンサル → AX マイグレーション</text>
  <text x="270" y="258" font-size="10.5" fill="var(--muted)">経営の DX が未着手で、システムも足かせ</text>
  <text x="270" y="276" font-size="10.5" fill="var(--muted)">業務の見直しから入る</text>
  <rect x="556" y="210" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="570" y="236" font-size="13" font-weight="700" fill="var(--text)">AX マイグレーション</text>
  <text x="570" y="258" font-size="10.5" fill="var(--muted)">全社戦略はあるが、システムが足かせ</text>
  <text x="570" y="276" font-size="10.5" fill="var(--muted)">移行先として GrowthNow</text>
  <rect x="256" y="306" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="270" y="332" font-size="13" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="270" y="354" font-size="10.5" fill="var(--muted)">IT の方針はあるが、DX 戦略が不明確</text>
  <text x="270" y="372" font-size="10.5" fill="var(--muted)">業務の見直しから GrowthNow へ</text>
  <rect x="556" y="306" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="570" y="332" font-size="13" font-weight="700" fill="var(--text)">既存システムの移行</text>
  <text x="570" y="354" font-size="10.5" fill="var(--muted)">戦略もシステムもあるが部門ごとの寄せ集め</text>
  <text x="570" y="372" font-size="10.5" fill="var(--muted)">GrowthNow へ移す（オーナー決定 12/18）</text>
  <rect x="864" y="210" width="276" height="180" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="876" y="231" font-size="12" font-weight="700" fill="var(--text)">ほかの設問の使い方</text>
  <text x="876" y="250" font-size="10.5" fill="var(--muted)">データ（5・6）: 訴求点の選び方</text>
  <text x="876" y="266" font-size="10.5" fill="var(--muted)">人材（22）: 伴走の重み</text>
  <text x="876" y="282" font-size="10.5" fill="var(--muted)">定量: データ鮮度・決算の日数・</text>
  <text x="876" y="298" font-size="10.5" fill="var(--muted)">  業務のデジタル化率 → 削減の根拠</text>
  <text x="876" y="314" font-size="10.5" fill="var(--muted)">どちらかがレベル 4 以上 → 未決（N40）</text>
  <text x="876" y="330" font-size="10.5" fill="var(--muted)">しきい値も未決（N40）</text>
  <text x="580" y="424" text-anchor="middle" font-size="10.5" fill="var(--muted)">レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。設問の絞り込み・群の分け方・振り分けは執筆者の案で、オーナー未確認</text>
</svg>

<!-- /diagram:y-07 -->

#### 2.5.1 DX 推進指標の作り

経営者と社内の関係者が DX の現状と課題を共有するための**自己診断の指標**で、規模・業種を問わず全事業者が対象（p.4・p.6・p.9）。デジタルガバナンス・コード 3.0 の 5 つの柱ごとに設問があり、「望ましい方向性」に基づく **35 問**（設問 1〜35）を**成熟度レベル 0〜5 で答える**（p.13・p.17。35 問は p.24〜p.79 で数えた）。

<details>
<summary>指標の構成・提出の利点の詳細</summary>

| 項目 | 中身（ガイダンスの記載） |
|---|---|
| 5 つの柱 | 1 経営ビジョン・ビジネスモデル / 2 DX 戦略 / 3 DX 戦略の推進（3-1 組織づくり・3-2 デジタル人材・3-3 IT システム・サイバーセキュリティ）/ 4 成果指標と見直し / 5 ステークホルダーとの対話（p.13） |
| 設問の種類 | 定性指標が 2 種類。「認定基準」に基づく設問（している／していない。DX 認定を取っていない事業者は回答必須）と、「望ましい方向性」に基づく設問（レベル 0〜5）。ほかに定量指標（任意）（p.13・p.16・p.17・p.19） |
| 提出すると | IPA に提出すると、全国や業界内での位置づけが分かるベンチマークレポートを受け取れる。提出した中小企業者は、設備投資等の資金について日本政策金融公庫から基準利率より 0.2% 低い利率で融資を受けられる（p.8・p.9） |

</details>

#### 2.5.2 成熟度レベル

全設問に共通の考え方（p.18）を、全社戦略の有無と広がりで 3 段にまとめる（**まとめ方は案**。段の文言は p.18 から取った）。

| レベル | 考え方（p.18） | GrowthNow から見た読み（案） |
|---|---|---|
| 0 未着手 / 1 一部の部門での散発的実施 | 全社戦略が無いか明確でない（段のまとめは案） | **DX が進んでいない**。業務の見直しとシステムの入れ替えの両方が要る |
| 2 全社戦略に基づく一部の部門での戦略的実施 / 3 全社戦略に基づく各部門での実施 | 全社戦略はあるが、各部門の取組をまとめたもの | 部門ごとのシステムの寄せ集めが残りやすく、**既存システムを GrowthNow へ移す**余地がある（訴求点 1 の「1 つにまとめる」が効く） |
| 4 全社戦略に基づく不断の見直し・部門横断的な実施 / 5 個社の取組を超え、社会価値を創出している | 全社戦略が浸透し、不断に見直し、部門横断で実施。5 は個社を超えた取組 | 全社最適がすでに進んでいる |

回答の決まり（p.20・p.21）: 要件を**全て**満たすレベルを選ぶ。部門が無い中堅・中小企業は「部門」を役割・チームに読み替えてよい。

#### 2.5.3 ヒアリングで聞く設問（案）

35 問を全部聞くのは商談の場では多いため、GrowthNow と道筋の判断に効く 9 問に絞る（**絞り込みは案**）。設問の文はガイダンス p.24〜p.79 の要旨。

| 群 | 設問 | 要旨 | 何に使うか |
|---|---|---|---|
| 戦略・体制 | 4 / 10 / 17 | 経営者自らが DX 戦略を構築しているか / 全社を巻き込む推進体制があるか / 推進の責任者が組織上に位置づけられ任命されているか | 道筋 2（AX コンサルティング）の要否。商談で誰と話すか |
| IT システム | 23 / 24 / 25 | 情報資産の現状を分析・評価しているか / 技術的負債を生まない全社戦略と対策があるか / 既存の IT システムとデータが新しい技術と短期間に連携できているか | 道筋 1（AX マイグレーション）の要否。GrowthNow の連携・AI の訴求 |
| データ | 5 / 6 | データマネジメントの全社戦略があるか / 経営陣がデータを資産と認識し活用しているか | §3 の訴求点の選び方（守りか攻めか） |
| 人材 | 22 | DX を推進する人材のスキルと量が明確で、確保しているか | 伴走（§3.1 の訴求点 7）の重み |

定量指標（任意）のうち、データ鮮度・決算処理スピード・業務プロセスのデジタル化率は、§4 の削減と §3 の訴求点の根拠に使える（p.19）。

<details>
<summary>採らなかった設問と理由（案）</summary>

| 設問 | 中身 | 採らなかった理由 |
|---|---|---|
| 1〜3・8・9 | 企業間連携、社会課題、ビジネスモデルの変革 | 経営ビジョン・事業の変革の設問で、入口の振り分けに直接は効かない |
| 7 | サプライチェーン内の取引先とのデータ連携 | ERP に効くが、法令・ガイドラインに基づく方針の有無を問う設問。入れるかは N40 で決める |
| 11〜16・18・19 | 外部リソース、役割と権限、投資・予算、マインドセット等 | 体制は 10・17 で代表させた。15（DX の予算を IT の保守予算と別に管理しているか）は投資の余力に効く可能性があり、入れるかは N40 で決める |
| 20・21 | スキルの明確化、リテラシー教育 | 人材は 22 で代表させた |
| 26〜29 | サイバーセキュリティ | 入口の振り分けには使わない |
| 30・31 | 成果指標の設定と評価、取締役会のモニタリング | 導入後の評価に効く。31 は取締役会設置会社が前提 |
| 32〜35 | 対外発信・開示 | 中小企業の商談では聞きにくいと考える（未確認） |

</details>

#### 2.5.4 判定と、入口への振り分け

**レベル 3 以下を狙う範囲とし、レベル 2〜3 も既存システムの移行の対象とする**（D-16）。群に当てはめ、**戦略・体制と IT システムの 2 つの群がどちらもレベル 3 以下の企業を狙う範囲とする**（群への当て方と振り分けは案）。

| 戦略・体制（4・10・17） | IT システム（23・24・25） | 読み | 入口 |
|---|---|---|---|
| 0〜1 | 0〜1 | 経営の DX が始まっておらず、システムも足かせ | AX コンサルティング → AX マイグレーション |
| 2〜3 | 0〜1 | 全社戦略はあるが、システムが足かせ | AX マイグレーション（道筋 1） |
| 0〜1 | 2〜3 | IT の方針はあるが、DX 戦略・推進体制が明確でない | AX コンサルティング（道筋 2） |
| 2〜3 | 2〜3 | 戦略もシステムもあるが、部門ごとの寄せ集め | **既存システムの移行**で GrowthNow へ（D-16）。道筋 1 に含めて請けるか、直接の導入として受けるかは未確認 |
| どちらかが 4 以上 | — | 少なくとも片方の群で全社最適が進んでいる | 狙う範囲に入れるかは未決（N40） |

- 既存顧客にも同じヒアリングを当て、売り方の順と入口の事業を挟むかの判断に使う（案）
- 聞くのは**顧客の自己申告**で、IPA への提出とは別。提出済みなら結果とベンチマークレポートを見せてもらう（案）
- AX コンサルティングの中で自己診断と提出を支援すれば、顧客はベンチマークと融資の金利の優遇を受けられる可能性がある。訴求に使える（案。融資の条件は公庫の側で確かめていない）
- **しきい値（群の何問がそのレベルなら群のレベルとするか）、群の分け方、レベル 4 以上の扱い、ヒアリングの担い手は未決**（N40）

---

## 3. 何を訴えるか — アプリケーションの訴求点

§2 の顧客（DX レベル 3 以下の、製造・販売の中小企業）に向けた訴求点の素案。**どれも裏付けの途中**で、表の右の列が埋まるまでは言い切れない。訴求点は守りと攻めに分ける。

| | 守り — 減らす | 攻め — データで決める |
|---|---|---|
| 言うこと | 二重入力・突合・費用が減る | 経営と現場の判断が、数字に基づいて早くできる |
| 効く顧客（案） | DX レベル 0〜1。まず手作業を減らしたい企業 | DX レベル 2〜3。部門ごとの数字をつないで使いたい企業（設問 6: データ活用） |
| 測り方 | 削減時間・削減費用（§4・§6） | 判断の速さと利益の改善（金額に直していない） |

### 3.1 守り — 減らす

| # | 訴求点 | 誰に効くか | 裏付け（いまの状態） |
|---|---|---|---|
| 1 | **販売・生産から勤怠・給与・会計までを 1 つにする**。二重入力と突合が減る | 業務ごとに別のシステムや表計算を使う企業 | §4 の 10 箇所のうち 7 箇所が連携層を前提にし、連携層は未実装。会計を中に持つかは Q-39 |
| 2 | **いまの勤怠・経費・明細のデータをそのまま引き継げる** | 既存の利用企業 | 移行機能の設計が無い。範囲は未決 |
| 3 | **大手の ERP より安い**（@8,000 円 / 月。ブループリントは D365 BC を @20,000 円と記載） | ERP の費用で導入をあきらめていた企業 | 課金単位が未決（Q-41）で、比べる単位が揃っていない（§6.3。[ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)） |
| 4 | **自社で画面や項目を直せる**（キントーン化。D-02） | 業務の変化が速い企業 | 直せる範囲が未決（Q-01） |
| 5 | **BI ツールやコンサルなしで経営の数字が見える** | 月次の集計を手でまとめている企業 | 指標定義を誰が持つか（Q-06）、分析基盤（Q-32）が未決 |
| 6 | **AI を業務の中で使える**（製品の中の AI は Claude Code と Claude に寄せる。D-11） | 人手が足りない企業 | 呼ぶ経路とカスタマイズの形は未決 |
| 7 | **移行から導入・定着まで同じ会社が伴走する** | DX の担当者がいない企業 | 体制と提供できる件数は未確認 |

### 3.2 攻め — データで経営を決める

「データドリブン」を言葉で言うのではなく、**販売・生産と勤怠・給与・会計を 1 つに持つから決められること**を挙げる（どれも案）。

| # | 決められること | 使うデータ | 前提（未決・未確認） |
|---|---|---|---|
| A1 | **受注・製品・顧客ごとの、人件費まで含めた利益** → 値決め、採算の悪い受注の見直し | 受注・出荷、製造指図・実績、作業時間（勤怠）、賃率（給与） | 勤怠の打刻を受注・製造指図の単位で取れるかは未確認。原価計算の方式は未決 |
| A2 | **受注見込みから先の人員・残業・外注** → 人の配置、外注や採用の前倒し | 受注残・見込み、生産計画、勤怠の稼働と残業 | 見込みの入力を営業が続けるかは未確認 |
| A3 | **資金の見通し** → 仕入れの時期、資金の手当て | 売掛・買掛、給与・賞与の支払、経費 | 会計を中に持つか（Q-39） |
| A4 | **月次を待たずに損益の見込み** → 月の途中で手を打つ | 上の全部を日次で集計 | 分析基盤（Q-32）、指標定義（Q-06） |
| A5 | **AI による気づきと試算** → 粗利率の急な低下に早く気づく、「単価を上げたら」の試算 | 上の全部 | 製品の中の AI の呼び方とカスタマイズの形は未決 |

- **A1 が一番 GrowthNow らしい**（案）。販売・生産の ERP と勤怠・給与が別の製品だと、人件費は部門ごとの按分になりやすく、受注ごとには出しにくい
- 金額に直すなら利益の改善で見る。§6.1 の差額（1 社あたり年 約 1,979 万円）を攻めだけで埋めるには、年商 20 億円の企業で**利益を売上の約 1.0% 改善する必要がある**。損益分岐の目安で、効果の見込みではない（217 Lic と年商 20 億円を同じ 1 社に当てた仮定。217 Lic はブループリントの 1 社平均）
- データが 1 つに揃う（守り）までは攻めは出せない。AX コンサルティングで攻めの姿を先に描き、守りの移行の範囲を決める当て方が考えられる（案）

### 3.3 競合に対して言える条件

**「全データ保有」「データドリブン」という言葉だけでは、競合も同じことを言っているため訴求にならない。** 言える条件は次の 3 つ（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.6 の提案で、決定ではない）。

| # | 条件 | 売上のどこに効くか |
|---|---|---|
| 1 | 既存 830 社に届くこと（すでに取引がある） | §5 の移行率そのもの |
| 2 | 安く届けられること（運用費が単価に収まることが前提。Q-34: イベント配信基盤と運用費） | 新規獲得 |
| 3 | 販売・生産から日本の勤怠・給与まで 1 つで持つこと。攻めの A1 の根拠にもなる | §4 の箇所 8（給与 → 仕訳）が繋がって初めて言える |

---

## 4. 業務の流れと、人手が挟まっていると想定した箇所

**3 本の流れを追い、工程の間で人が繋いでいると想定した箇所に番号を打った。**

<!-- diagram:y-05 -->

<svg viewBox="0 0 1200 800" role="img" aria-label="業務の流れと、工程の間の受け渡し 10 箇所。現状の人手は想定で、1 箇所は未確認。モノとカネの流れ（受注、製造指示、出荷、請求、仕訳、月次締め）、ヒトの流れ（入社、勤怠、給与、仕訳）、経営の流れ（締め、レポート、意思決定）の 3 本について、工程の間で人が繋いでいると想定した箇所に番号を付け、現状の作業と GrowthNow での扱いを対比している。型は二重入力 4、突合・確認 2、集計・待ち 2、マスタ個別保守 1、未確認 1。" style="width:100%;height:auto;min-width:min(100%,983px);max-width:1200px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="16" y="24" font-size="15" font-weight="700" fill="var(--text)">業務の流れと、工程の間の受け渡し 10 箇所（人手は想定・1 箇所は未確認）</text>
  <text x="16" y="43" font-size="11.5" fill="var(--muted)">番号の箇所は、いま人が繋いでいると想定した箇所。カードの上段が現状（想定）、下段が GrowthNow での扱い</text>
  <rect x="12" y="56" width="1176" height="210" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="12" y="56" width="100" height="210" rx="12" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="62" y="144" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">モノとカネ</text>
  <text x="62" y="164" text-anchor="middle" font-size="10" fill="var(--muted)">受注から</text>
  <text x="62" y="178" text-anchor="middle" font-size="10" fill="var(--muted)">月次締めまで</text>
  <rect x="126" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="190.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">見積・受注</text>
  <text x="190.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">販売管理</text>
  <rect x="312" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="376.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">製造指示・在庫引当</text>
  <text x="376.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">生産管理</text>
  <line x1="257" y1="99.0" x2="308" y2="99.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="498" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="562.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">出荷</text>
  <text x="562.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">販売管理</text>
  <line x1="443" y1="99.0" x2="494" y2="99.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="684" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="748.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">請求・入金消込</text>
  <text x="748.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">販売管理</text>
  <line x1="629" y1="99.0" x2="680" y2="99.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="870" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="934.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">仕訳計上</text>
  <text x="934.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">会計</text>
  <line x1="815" y1="99.0" x2="866" y2="99.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="1056" y="70" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="1120.0" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">月次締め</text>
  <text x="1120.0" y="114" text-anchor="middle" font-size="10.5" fill="var(--muted)">会計</text>
  <line x1="1001" y1="99.0" x2="1052" y2="99.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <line x1="283.0" y1="110.0" x2="283.0" y2="146" stroke="var(--ng)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="283.0" cy="99.0" r="11" fill="var(--ng)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="283.0" y="103.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">1</text>
  <rect x="195.0" y="146" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.4"/>
  <path d="M196.0,202 H370.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="205.0" y="162" font-size="10.5" font-weight="700" fill="var(--ng)">いま</text>
  <rect x="310.0" y="151" width="54" height="16" rx="8" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width=".8"/>
  <text x="337.0" y="163" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">二重入力</text>
  <text x="205.0" y="180" font-size="11.5" fill="var(--text)">受注内容を生産側へ</text>
  <text x="205.0" y="195" font-size="11.5" fill="var(--text)">打ち直す</text>
  <text x="205.0" y="218" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="205.0" y="234" font-size="11.5" fill="var(--text)">受注確定イベントで</text>
  <text x="205.0" y="249" font-size="11.5" fill="var(--text)">製造指示へ自動連携</text>
  <line x1="469.0" y1="110.0" x2="469.0" y2="146" stroke="var(--warn)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="469.0" cy="99.0" r="11" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="469.0" y="103.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">2</text>
  <rect x="381.0" y="146" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <path d="M382.0,202 H556.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="391.0" y="162" font-size="10.5" font-weight="700" fill="var(--warn)">いま</text>
  <rect x="486.0" y="151" width="64" height="16" rx="8" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width=".8"/>
  <text x="518.0" y="163" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">突合・確認</text>
  <text x="391.0" y="180" font-size="11.5" fill="var(--text)">在庫と製造の進みを</text>
  <text x="391.0" y="195" font-size="11.5" fill="var(--text)">電話・Excel で確認</text>
  <text x="391.0" y="218" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="391.0" y="234" font-size="11.5" fill="var(--text)">在庫は共通基盤に 1 つ</text>
  <text x="391.0" y="249" font-size="11.5" fill="var(--text)">販売からも直接見える</text>
  <line x1="655.0" y1="110.0" x2="655.0" y2="146" stroke="var(--ng)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="655.0" cy="99.0" r="11" fill="var(--ng)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="655.0" y="103.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">3</text>
  <rect x="567.0" y="146" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.4"/>
  <path d="M568.0,202 H742.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="577.0" y="162" font-size="10.5" font-weight="700" fill="var(--ng)">いま</text>
  <rect x="682.0" y="151" width="54" height="16" rx="8" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width=".8"/>
  <text x="709.0" y="163" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">二重入力</text>
  <text x="577.0" y="180" font-size="11.5" fill="var(--text)">出荷実績を請求へ転記</text>
  <text x="577.0" y="195" font-size="11.5" fill="var(--text)">分納は手で按分</text>
  <text x="577.0" y="218" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="577.0" y="234" font-size="11.5" fill="var(--text)">出荷明細の ID で</text>
  <text x="577.0" y="249" font-size="11.5" fill="var(--text)">請求へそのまま連結</text>
  <line x1="841.0" y1="110.0" x2="841.0" y2="146" stroke="var(--ng)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="841.0" cy="99.0" r="11" fill="var(--ng)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="841.0" y="103.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">4</text>
  <rect x="753.0" y="146" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.4"/>
  <path d="M754.0,202 H928.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="763.0" y="162" font-size="10.5" font-weight="700" fill="var(--ng)">いま</text>
  <rect x="868.0" y="151" width="54" height="16" rx="8" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width=".8"/>
  <text x="895.0" y="163" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">二重入力</text>
  <text x="763.0" y="180" font-size="11.5" fill="var(--text)">売上・入金を会計へ</text>
  <text x="763.0" y="195" font-size="11.5" fill="var(--text)">CSV 取込か手入力</text>
  <text x="763.0" y="218" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="763.0" y="234" font-size="11.5" fill="var(--text)">仕訳ゲートウェイが</text>
  <text x="763.0" y="249" font-size="11.5" fill="var(--text)">自動で起票</text>
  <line x1="1027.0" y1="110.0" x2="1027.0" y2="146" stroke="var(--warn)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="1027.0" cy="99.0" r="11" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="1027.0" y="103.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">5</text>
  <rect x="939.0" y="146" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <path d="M940.0,202 H1114.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="949.0" y="162" font-size="10.5" font-weight="700" fill="var(--warn)">いま</text>
  <rect x="1044.0" y="151" width="64" height="16" rx="8" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width=".8"/>
  <text x="1076.0" y="163" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">突合・確認</text>
  <text x="949.0" y="180" font-size="11.5" fill="var(--text)">販売と会計の数字を</text>
  <text x="949.0" y="195" font-size="11.5" fill="var(--text)">月末に突き合わせる</text>
  <text x="949.0" y="218" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="949.0" y="234" font-size="11.5" fill="var(--text)">仕訳から元伝票まで</text>
  <text x="949.0" y="249" font-size="11.5" fill="var(--text)">ID で辿れる</text>
  <rect x="12" y="276" width="1176" height="210" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="12" y="276" width="100" height="210" rx="12" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="62" y="364" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ヒト</text>
  <text x="62" y="384" text-anchor="middle" font-size="10" fill="var(--muted)">入社から</text>
  <text x="62" y="398" text-anchor="middle" font-size="10" fill="var(--muted)">人件費の計上まで</text>
  <rect x="126" y="290" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="190.0" y="316" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">入社・異動</text>
  <text x="190.0" y="334" text-anchor="middle" font-size="10.5" fill="var(--muted)">人事</text>
  <rect x="312" y="290" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="376.0" y="316" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">勤怠</text>
  <text x="376.0" y="334" text-anchor="middle" font-size="10.5" fill="var(--muted)">労務管理</text>
  <line x1="257" y1="319.0" x2="308" y2="319.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="498" y="290" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="562.0" y="316" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">給与計算</text>
  <text x="562.0" y="334" text-anchor="middle" font-size="10.5" fill="var(--muted)">給与管理</text>
  <line x1="443" y1="319.0" x2="494" y2="319.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="684" y="290" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="748.0" y="316" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">仕訳計上（人件費）</text>
  <text x="748.0" y="334" text-anchor="middle" font-size="10.5" fill="var(--muted)">会計</text>
  <line x1="629" y1="319.0" x2="680" y2="319.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <line x1="283.0" y1="330.0" x2="283.0" y2="366" stroke="var(--info)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="283.0" cy="319.0" r="11" fill="var(--info)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="283.0" y="323.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">6</text>
  <rect x="195.0" y="366" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.4"/>
  <path d="M196.0,422 H370.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="205.0" y="382" font-size="10.5" font-weight="700" fill="var(--info)">いま</text>
  <rect x="280.0" y="371" width="84" height="16" rx="8" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width=".8"/>
  <text x="322.0" y="383" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--info)">マスタ個別保守</text>
  <text x="205.0" y="400" font-size="11.5" fill="var(--text)">社員・所属を</text>
  <text x="205.0" y="415" font-size="11.5" fill="var(--text)">システムごとに登録</text>
  <text x="205.0" y="438" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="205.0" y="454" font-size="11.5" fill="var(--text)">組織・従業員マスタを</text>
  <text x="205.0" y="469" font-size="11.5" fill="var(--text)">ハブが全体へ配信</text>
  <line x1="469.0" y1="330.0" x2="469.0" y2="366" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="469.0" cy="319.0" r="11" fill="var(--muted)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="469.0" y="323.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">7</text>
  <rect x="381.0" y="366" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M382.0,422 H556.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="391.0" y="382" font-size="10.5" font-weight="700" fill="var(--muted)">いま</text>
  <rect x="506.0" y="371" width="44" height="16" rx="8" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width=".8"/>
  <text x="528.0" y="383" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--muted)">未確認</text>
  <text x="391.0" y="400" font-size="11.5" fill="var(--text)">HCM の中の受け渡し</text>
  <text x="391.0" y="415" font-size="11.5" fill="var(--text)">連携の実装状況が未確認</text>
  <text x="391.0" y="438" font-size="10.5" font-weight="700" fill="var(--muted)">GrowthNow</text>
  <text x="391.0" y="454" font-size="11.5" fill="var(--text)">確認してから記載</text>
  <text x="391.0" y="469" font-size="11.5" fill="var(--text)"></text>
  <line x1="655.0" y1="330.0" x2="655.0" y2="366" stroke="var(--ng)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="655.0" cy="319.0" r="11" fill="var(--ng)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="655.0" y="323.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">8</text>
  <rect x="567.0" y="366" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.4"/>
  <path d="M568.0,422 H742.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="577.0" y="382" font-size="10.5" font-weight="700" fill="var(--ng)">いま</text>
  <rect x="682.0" y="371" width="54" height="16" rx="8" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width=".8"/>
  <text x="709.0" y="383" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">二重入力</text>
  <text x="577.0" y="400" font-size="11.5" fill="var(--text)">給与結果を部門別に</text>
  <text x="577.0" y="415" font-size="11.5" fill="var(--text)">集計して会計へ入力</text>
  <text x="577.0" y="438" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="577.0" y="454" font-size="11.5" fill="var(--text)">人件費の仕訳を自動起票</text>
  <text x="577.0" y="469" font-size="11.5" fill="var(--text)">（最初の連携候補）</text>
  <rect x="12" y="496" width="1176" height="210" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="12" y="496" width="100" height="210" rx="12" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="62" y="584" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">経営</text>
  <text x="62" y="604" text-anchor="middle" font-size="10" fill="var(--muted)">締めから</text>
  <text x="62" y="618" text-anchor="middle" font-size="10" fill="var(--muted)">判断まで</text>
  <rect x="126" y="510" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="190.0" y="536" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">月次締め</text>
  <text x="190.0" y="554" text-anchor="middle" font-size="10.5" fill="var(--muted)">会計</text>
  <rect x="312" y="510" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="376.0" y="536" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">経営レポート作成</text>
  <text x="376.0" y="554" text-anchor="middle" font-size="10.5" fill="var(--muted)">経営企画</text>
  <line x1="257" y1="539.0" x2="308" y2="539.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <rect x="498" y="510" width="128" height="58" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" filter="url(#shY5)"/>
  <text x="562.0" y="536" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">意思決定</text>
  <text x="562.0" y="554" text-anchor="middle" font-size="10.5" fill="var(--muted)">経営</text>
  <line x1="443" y1="539.0" x2="494" y2="539.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arY5)"/>
  <line x1="283.0" y1="550.0" x2="283.0" y2="586" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="283.0" cy="539.0" r="11" fill="var(--accent2)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="283.0" y="543.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">9</text>
  <rect x="195.0" y="586" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M196.0,642 H370.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="205.0" y="602" font-size="10.5" font-weight="700" fill="var(--accent2)">いま</text>
  <rect x="300.0" y="591" width="64" height="16" rx="8" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width=".8"/>
  <text x="332.0" y="603" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">集計・待ち</text>
  <text x="205.0" y="620" font-size="11.5" fill="var(--text)">各システムから抽出し</text>
  <text x="205.0" y="635" font-size="11.5" fill="var(--text)">Excel で集計</text>
  <text x="205.0" y="658" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="205.0" y="674" font-size="11.5" fill="var(--text)">データが 1 箇所に揃い</text>
  <text x="205.0" y="689" font-size="11.5" fill="var(--text)">組み込み分析で出る</text>
  <line x1="469.0" y1="550.0" x2="469.0" y2="586" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <circle cx="469.0" cy="539.0" r="11" fill="var(--accent2)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="469.0" y="543.0" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">10</text>
  <rect x="381.0" y="586" width="176" height="108" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M382.0,642 H556.0" stroke="var(--border2)" stroke-dasharray="3 3"/>
  <text x="391.0" y="602" font-size="10.5" font-weight="700" fill="var(--accent2)">いま</text>
  <rect x="486.0" y="591" width="64" height="16" rx="8" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width=".8"/>
  <text x="518.0" y="603" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">集計・待ち</text>
  <text x="391.0" y="620" font-size="11.5" fill="var(--text)">指標の定義が人で違い</text>
  <text x="391.0" y="635" font-size="11.5" fill="var(--text)">数字の説明に時間</text>
  <text x="391.0" y="658" font-size="10.5" font-weight="700" fill="var(--ok)">GrowthNow</text>
  <text x="391.0" y="674" font-size="11.5" fill="var(--text)">指標定義を製品が持つ</text>
  <text x="391.0" y="689" font-size="11.5" fill="var(--text)">（水準は Q-06 で未決）</text>
  <rect x="668" y="510" width="504" height="182" rx="10" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="684" y="534" font-size="12.5" font-weight="700" fill="var(--accent2)">人手の型と、当たる箇所</text>
  <rect x="684" y="548" width="104" height="18" rx="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width=".9"/>
  <text x="736" y="561" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">二重入力</text>
  <text x="800" y="561" font-size="11.5" fill="var(--text)">同じ内容を別のシステムへ打ち直す</text>
  <text x="1156" y="561" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--ng)">1 / 3 / 4 / 8</text>
  <rect x="684" y="575" width="104" height="18" rx="9" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width=".9"/>
  <text x="736" y="588" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">突合・確認</text>
  <text x="800" y="588" font-size="11.5" fill="var(--text)">システム間で数字や状況を合わせる</text>
  <text x="1156" y="588" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--warn)">2 / 5</text>
  <rect x="684" y="602" width="104" height="18" rx="9" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width=".9"/>
  <text x="736" y="615" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">集計・待ち</text>
  <text x="800" y="615" font-size="11.5" fill="var(--text)">集めて揃えるまで見えない</text>
  <text x="1156" y="615" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--accent2)">9 / 10</text>
  <rect x="684" y="629" width="104" height="18" rx="9" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width=".9"/>
  <text x="736" y="642" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--info)">マスタ個別保守</text>
  <text x="800" y="642" font-size="11.5" fill="var(--text)">同じマスタを複数箇所で持つ</text>
  <text x="1156" y="642" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--info)">6</text>
  <rect x="684" y="656" width="104" height="18" rx="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width=".9"/>
  <text x="736" y="669" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認</text>
  <text x="800" y="669" font-size="11.5" fill="var(--text)">現状を確認できていない</text>
  <text x="1156" y="669" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--muted)">7</text>
  <rect x="12" y="718" width="1176" height="42" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="28" y="744" font-size="12" fill="var(--text)"><tspan font-weight="700">提供側（自社）で減るもの</tspan>　個社カスタムの保守（拡張を本体の外に置けた場合。Q-01 未決。いまの保守量は未確認）</text>
  <text x="16" y="784" font-size="11" fill="var(--muted)">「いま」は、モジュール間の連携が未実装（D-08）であることからの想定。顧客の実業務は未確認</text>
</svg>

<!-- /diagram:y-05 -->

> **「いま」の欄は想定。** モジュール間の連携は未実装（D-08: 各モジュールの完成度）なので、受け渡しは人が行っていると推論した。顧客が販売・生産・会計を何で運用しているかは未確認（Q-15）で、他社の統合 ERP を使っていれば二重入力は元から無い可能性がある。

### 4.1 10 箇所の内訳

| # | どこからどこへ | 型 | GrowthNow での扱い | 消すのに要る決定 |
|---|---|---|---|---|
| 1 | 受注 → 製造指示 | 二重入力 | 受注確定イベントで自動連携 | 連携の方式（Q-33 / Q-34） |
| 2 | 製造・在庫 → 出荷 | 突合・確認 | 在庫を共通基盤に 1 つ持つ | 連携層 + Q-40（MDM にどこまで上げるか） |
| 3 | 出荷 → 請求 | 二重入力 | 出荷明細の ID で請求へ連結 | 連携の方式（Q-33 / Q-34） |
| 4 | 請求・入金 → 仕訳 | 二重入力 | 仕訳ゲートウェイが自動起票 | 連携層 + Q-39（会計の群） |
| 5 | 仕訳 → 月次締め | 突合・確認 | 仕訳から元伝票まで ID で辿れる | 連携層 + Q-39 |
| 6 | 入社・異動 → 各システム | マスタ個別保守 | 組織・従業員マスタをハブが配信 | 連携層 + Q-37（既存アプリの組み込み方） |
| 7 | 勤怠 → 給与 | **未確認** | — | HCM の中の連携が実装済みかを確認していない |
| 8 | 給与 → 仕訳 | 二重入力 | 人件費の仕訳を自動起票。**最初の連携候補** | 連携層 + Q-39 |
| 9 | 月次締め → 経営レポート | 集計・待ち | 組み込みの分析で出す | Q-32（分析基盤） |
| 10 | 経営レポート → 意思決定 | 集計・待ち | 指標の定義を製品が持つ | Q-06（指標定義を誰が持つか） |

支える構造（非同期イベント・伝票の連結・仕訳は 1 経路のみ・共通マスタの正本はハブ）は[システム構成](02-system.md) §1・§2、最初の連携候補は[アーキテクチャ全体像](00-overview.md) §2.1。

### 4.2 消すのに要る決定で分けると

| 区分 | 箇所 | 数 | 消すのに要る決定 |
|---|---|---|---|
| 連携層だけで消せる | 1 / 3 | **2** | 連携の方式（Q-33: 配信方式 / Q-34: イベント配信基盤） |
| 業務側の未決も要る | 2 / 4 / 5 / 6 / 8 | **5** | 連携層 + Q-37 / Q-39 / Q-40 |
| 分析側の未決が要る | 9 / 10 | 2 | Q-32（DWH）/ Q-06（指標定義） |
| 現状が未確認 | 7 | 1 | — |

**10 箇所のうち 7 箇所が連携層を前提にしている**（箇所の数で、削減量の割合ではない）。連携層を後回しにすると売り文句の中身が出ない。

### 4.3 減らないもの、増えるもの

**減る話だけを並べると見積もりを誤る。**

| | 中身 | 理由 |
|---|---|---|
| **増える** | マスタの申請・承認 | 所有権をハブへ寄せると、各部門が自由に登録できなくなる |
| **増える** | 移行時の名寄せ・コード対応づけ | 別々だった取引先・品目を 1 つにする。**1 回きりだが重い** |
| 減らない | 業務上の判断（与信・値引き・例外処理）、締めてよいかの確認 | 連携で消えるのは転記と突合であって、判断ではない |
| 提供側で減る | 個社カスタムの保守 | 拡張を本体の外に置けた場合（Q-01）。**いまの保守量は確認していない** |

---

## 5. 売上の計算 — 目標 120 億への道筋

<!-- diagram:y-01 -->

<svg viewBox="0 0 920 432" role="img" aria-label="目標 120 億への道筋。現状はブループリント記載で 6 億、18 万ライセンス × 400 円 × 12 か月の計算では 8.64 億。月額 8,000 円で既存 18 万ライセンスの 30% が移行すると 51.8 億、50% で 86.4 億、69%（12.5 万ライセンス）で 120 億、全数で 172.8 億。ライセンス収入のみで、新規獲得や初期移行費用は含まない。" style="width:100%;height:auto;min-width:min(100%,754px);max-width:920px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="26" font-size="15" font-weight="700" fill="var(--text)">既存 18 万ライセンスの何割が移れば、年 120 億か</text>
  <text x="20" y="45" font-size="10.5" fill="var(--muted)">ライセンス数 × 月額 × 12 か月。ライセンス収入だけを数えている</text>
  <line x1="682" y1="66" x2="682" y2="334" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="682" y="60" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ef4444">目標 120 億</text>
  <text x="20" y="94" font-size="11.5" fill="var(--text)" font-weight="400">現状（ブループリントの記載）</text>
  <rect x="352" y="78" width="16.5" height="24" rx="5" fill="color-mix(in srgb,var(--muted) 40%,transparent)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="376.5" y="95" font-size="12.5" font-weight="700" fill="var(--text)">6 億</text>
  <text x="20" y="138" font-size="11.5" fill="var(--text)" font-weight="400">現状（18 万 Lic × @400 円 × 12 か月）</text>
  <rect x="352" y="122" width="23.8" height="24" rx="5" fill="color-mix(in srgb,var(--muted) 40%,transparent)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="383.8" y="139" font-size="12.5" font-weight="700" fill="var(--text)">8.64 億</text>
  <text x="449.8" y="139" font-size="10.5" fill="var(--warn)" font-weight="700">記載と 1.44 倍ずれる（Q-15）</text>
  <text x="20" y="182" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で 30% が移行（5.4 万 Lic）</text>
  <rect x="352" y="166" width="142.6" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="502.6" y="183" font-size="12.5" font-weight="700" fill="var(--text)">51.8 億</text>
  <text x="20" y="226" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で 50% が移行（9 万 Lic）</text>
  <rect x="352" y="210" width="237.6" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="597.6" y="227" font-size="12.5" font-weight="700" fill="var(--text)">86.4 億</text>
  <text x="20" y="270" font-size="11.5" fill="var(--text)" font-weight="700">@8,000 円で 69% が移行（12.5 万 Lic）</text>
  <rect x="352" y="254" width="330.0" height="24" rx="5" fill="color-mix(in srgb,var(--ok) 55%,transparent)" stroke="var(--ok)" stroke-width="1.4"/>
  <text x="690.0" y="271" font-size="12.5" font-weight="700" fill="var(--text)">120 億</text>
  <text x="747.0" y="271" font-size="10.5" fill="var(--ok)" font-weight="700">ここで目標に届く</text>
  <text x="20" y="314" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で全数が移行（18 万 Lic）</text>
  <rect x="352" y="298" width="475.2" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="835.2" y="315" font-size="12.5" font-weight="700" fill="var(--text)">172.8 億</text>
  <rect x="20" y="350" width="880" height="58" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="373" font-size="10.5" fill="var(--text)">含めていないもの: 新規顧客の獲得 ／ 初期移行費用 ／ 受託追加開発 ／ AX コンサルフィー</text>
  <text x="36" y="393" font-size="10.5" fill="var(--text)">確認できていないこと: 120 億が年額か 5 年累計か ／ 18 万 Lic が何を数えた数字か（Q-15）</text>
</svg>

<!-- /diagram:y-01 -->

**ブループリントの「6 億 × 20 倍 = 120 億」は、土台の 6 億をどう読むかで意味が変わる。**

| 読み方 | 現状 | @8,000 円で 120 億に届く条件 |
|---|---|---|
| ブループリントの記載どおり | 6 億 | **全数が移行**（6 億 × 20） |
| ライセンス数 × 単価で計算 | 8.64 億 | **69% が移行**（12.5 万 Lic）。全数なら 172.8 億 |

- **どちらの読み方でも、要るのは 12.5 万ライセンス**（120 億 ÷ @8,000 円 ÷ 12 か月）。違うのは、それが全数か 18 万の 69% かだけ。どちらかは Q-15（現状サービスの正体）が決まるまで分からない
- **この計算はライセンスフィーだけ。** 入口の事業の売上と、初期移行費用・受託追加開発は入っていない。ブループリントの 120 億がこれらを含むかは未確認

---

## 6. @8,000 円は見合うか — 1 社あたりで見る

Q-14（@8,000 円を正当化する価値）に答えるための枠組み。**数字はブループリントの平均値を割っただけ**で、実在の顧客のものではない。

### 6.1 負担の増え方

| | 計算 | 年額 |
|---|---|---|
| 平均ライセンス数 | 18 万 Lic ÷ 830 社 | **217 Lic / 社** |
| 現状 | 217 × @400 円 × 12 か月 | 約 104 万円 |
| GrowthNow | 217 × @8,000 円 × 12 か月 | 約 2,083 万円 |
| **差額** | | **約 1,979 万円** |

**自社のライセンス料だけの差**で、置き換わる他製品の費用は引いていない（顧客がいま何を使っているか分からないため）。ブループリントは比較対象に D365 BC（@20,000 円/月）と SAS 導入（初期 7,000 万円 / ランニング 1,000 万円）を挙げている。

### 6.2 何が見合えばよいか

差額はライセンスあたり月 7,600 円。業務の削減だけで埋めるなら次の水準になる。

| 見方 | 仮定 | 必要な削減 |
|---|---|---|
| 1 ライセンスあたり | 人件費 時給 3,000 円 | **月 2.5 時間** |
| 1 社あたり（217 Lic） | 人件費 年 600 万円 / 人 | **3.3 人分** |
| 割合 | 同上 | **全員の人件費の約 1.5%** |

時給と年収は仮定（時給 2,500 円なら月 3.0 時間、4,000 円なら月 1.9 時間）。見るべきは **「全従業員の 1〜2% の工数」という桁**。攻め（§3.2）の利益の改善で埋めるなら、売上の約 1.0%。

### 6.3 ここで前提が割れる

上の計算は **「ライセンス＝全従業員」** と置いている（1 社 217 ライセンスが、打刻や給与明細の閲覧のように全員に配るものを数えているように見えるため）。

| 課金の単位 | 何が起きるか |
|---|---|
| **全従業員** | 打刻しかしない人にも @8,000 円がかかる。§4 の削減は一部の人の作業なので、3.3 人分を少人数で出す必要がある |
| **業務を行う利用者だけ** | ライセンス数が大きく減り、**§5 の 120 億の計算が成り立たなくなる** |
| モジュール別 | HCM は全員・低単価、ERP は利用者・高単価。計算は作り直し |

- **素案は「モジュール別」**。全従業員一律では打刻だけの人の分を削減で埋められず、利用者だけでは §5 が崩れるため（根拠は上の表の消去法だけ）
- D365 BC の公式価格は業務を行う利用者ごとのプラン別（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.2）。ブループリントの @20,000 円が何を指すかは未確認（確認事項一覧の AR-01-14・LB-06-2）で、数え方が揃わないと「@20,000 円より安い」という比較自体が成立しない
- → **Q-41**（課金の単位）。Q-15（現状サービスの正体）と組で決まる

### 6.4 削減を金額に直すために要るもの

§4 の 10 箇所を金額にするには次の 3 つが要る。**いずれも手元にない。**

| # | 要るもの | 取り方 |
|---|---|---|
| 1 | 箇所ごとの**月あたり件数**（受注・出荷・仕訳など） | 既存アプリのデータから数える（Q-35: 既存 DB の 6 項目と同じ接続で取れる） |
| 2 | 箇所ごとの **1 件あたり作業時間** | 既存顧客 2〜3 社への聞き取り |
| 3 | その作業をしている**人数** | 同上 |

---

## 7. 企画フェーズの成果物へ渡すもの

本書の整理を、成果物一覧の企画（A 群）へ渡す。成果物一覧の材料の列に本書を挙げているのは A-2・A-4・A-5・A-9 で、ほかの行は参考。

| 成果物 | 本書から渡すもの | まだ要る入力 | 関わる未決 |
|---|---|---|---|
| A-1 事業背景・目的 | （参考）§1 事業の全体像 | ブループリントの意図 | — |
| A-2 ターゲット市場・顧客像 | §2 最終的なターゲット（図 Y-08）、§2.5 DX レベルの判定 | §2.4 の社数、顧客ごとの DX レベル | N36・N40。前提は D-16 |
| A-3 競合比較表 | （参考）§3 訴求点と競合に対して言える条件 | 国産クラウド ERP の価格と機能 | — |
| A-4 価格・収益モデルと根拠 | §1.1 収益の取り方、§6 @8,000 円の見合い | 課金単位、入口の事業の単価 | Q-14・Q-41 |
| A-5 目標と達成シナリオ | §1.2 道筋、§5 売上の計算 | 入口の事業の件数と移る割合、120 億が年額か累計か | Q-15。前提は D-16 |
| A-7 プロダクトロードマップ | （参考）§1.2 勤怠・経費・明細から広げる順 | 最初に出す範囲（MVP） | Q-39 |
| A-8 ブランディング素案 | （参考）§3 訴求点（守りと攻め） | 名前・トーン、訴求点の顧客への確認 | — |
| A-9 マーケティング素案 | §2 誰に・§3 何を、§2.5.3 ヒアリングで聞く設問（ヒアリングシートの素案） | 届け方、道筋の各段の数字 | N40 |

A-6（開発費・要員・期間の概算）は本書の範囲外。

---

## 8. ビジネスからアーキテクチャへの要求

| ビジネス上の狙い | 必要な構造 | 書いてある場所 | 状態 |
|---|---|---|---|
| 二重入力をなくす | イベント連携と仕訳ゲートウェイ | [システム構成](02-system.md) §2 | 方式案あり・未実装（Q-33 / Q-34 / Q-39） |
| 突合をなくす | 共通 ID と、明細どうしの連結 | [システム構成](02-system.md) §1・§2 | 方式案あり（Q-39 / Q-40） |
| マスタを 1 つにする | ハブが正本を持つ | [システム構成](02-system.md) §1・§5 | Q-37 未決 |
| 月次を待たずに見える | 分析基盤 | [システム構成](02-system.md) §3 | **Q-32 未決** |
| 受注・製品ごとの人件費込みの利益（攻め A1） | 勤怠の作業時間を受注・製造指図に結ぶ ID と、原価の計算 | — | **文書なし**。打刻の粒度は未確認、原価計算の方式は未決 |
| 説明の手間をなくす | 指標定義を製品に載せる | — | **Q-06 未決。文書なし** |
| 既存 830 社と AX マイグレーションの顧客を移す | 移行機能・取込 IF・名寄せ | — | **文書なし**。既存顧客を移すことは D-16 で決定、移行機能の範囲は未決 |
| @8,000 円で利益を出す | 運用対象を増やさない構成 | [システム構成](02-system.md) §3 / [インフラ構成](03-infrastructure.md) | **未試算** |
| 個社対応を本体に入れない | 拡張機構を本体の外に置く | [システム構成](02-system.md) §6 | Q-01 未決 |

**「文書なし」の 3 行（原価・指標定義・移行）は、売上と削減の両方に直結するのに、設計がまだ無い。**

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)
- [未決事項台帳](../open-questions.md)
- [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)
