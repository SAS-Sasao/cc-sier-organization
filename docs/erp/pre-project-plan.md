# 事前整理の計画 — 2 月の要件定義を始められる状態にする（〜2027-01-29）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| ドキュメント種別 | 計画（PJ 開始前の事前整理） |
| 文書 ID | **PM-02** |
| 領域 | PJ 運営 |
| 段階 | 事前整理 |
| 成果物 | F-3 |
| 対象 | GrowthNow の PJ 開始（2 月）までに、オーナーと Claude Code が進める整理 |
| 前提 | **D-10**（2026-12-16）: 1/31 は「要件定義を始められる状態にする」期限。PJ の具体的なスケジュールは 2 月に決まる |
| 関連 | [成果物一覧](requirements-deliverables.md) / [未決事項台帳](open-questions.md) / [アーキテクチャ 全体像](architecture/00-overview.md) / [アーキ 07 共通トランザクション](architecture/07-common-transactions.md) / [インプリメント設計（親）](system-implementation-design.md) |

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
  <path d="M542.0,176 H816.0 A8,8 0 0 1 824.0,184 V232 C742.8,241 615.2,223 534.0,232 V184 A8,8 0 0 1 542.0,176 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M535.0,202 H823.0" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="679.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-02 事前整理の計画</text>
  <text x="679.0" y="216" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">〜1/29・企画 / アーキ / インプリの 3 本</text>
  <rect x="764.0" y="165" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="794.0" y="180" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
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

本書は「計画」の段にあたります。プログラム計画（12/07）の読解を受けて、1/29 までの事前整理を段取りします。

---

## 0. 先に結論

1. **1/31 の意味を変えました。** これまでは「要件定義・概要設計を出し終える締切」でしたが、**「2 月の PJ 開始時に要件定義を始められる状態にする期限」**です（D-10）。PJ のスケジュールは 2 月に決まります
2. **事前整理は 3 本の柱です。** ① 企画の素案（費用・ターゲット・ブランディング・マーケティング）、② アーキテクチャのブループリント、③ インプリメント設計の素案。**どれも「完成」ではなく、判断が要る箇所が明示された素案**を目標にします
3. **最初の詰まりは未決です。** 期限を過ぎたものが **7 件**（12/12 期限: Q-15・Q-16・Q-24・Q-25・Q-27・Q-31・Q-39）、今週末 12/19 に期限を迎えるものが 19 件あります（🔴 未決のみ。🟡 確認中の Q-29 を含めると 20 件）。期限を過ぎたもののうち **Q-15（現状サービスの数字が合わない）** は企画の柱が止まります。期限前ですが、**Q-13（既存 830 社は移行か新規か。12/26）** は企画の柱、**Q-40（MDM にどこまで上げるか。12/19）** はアーキの柱を止めます
4. **実働は約 27 日です**（12/29〜1/4 と 1/11 を休みと仮定。オーナーがこの整理に使える時間は**未確認**）
5. **2 月の入口で揃っていてほしいもの**を §5 に入場条件として書きました。ここから逆算して週の計画（§3）を組んでいます

---

## 1. なぜ計画を変えるか

| | これまで（[プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §5） | これから |
|---|---|---|
| 1/31 までに出すもの | 要件定義書 v1.0・概要設計書 v1.0 | **要件定義を始めるための素案**（企画・ブループリント・インプリメント設計） |
| PJ の体制・日程 | 前提にしていた | **2 月に決まる**（オーナー確認 2026-12-16） |
| 成果物一覧の「1 月必須（◎）22 件」 | 1 月に出す | **事前整理で素案にするもの**と **2 月以降に書くもの**に振り分け直す（§4） |

**要件定義そのものを 1 月に書き切らない理由**: 体制と日程が決まっていないまま要件を書くと、2 月に決まる体制（誰が業務要件を決めるか）で書き直しになります。1 月は、**誰が何を決めればよいかが分かる状態**まで持っていくほうが無駄が少ないと考えます。

---

## 2. 3 本の柱

### 2.1 柱 1 — 企画の素案

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 1-1 | 事業背景・目的 | A-1 | Q-16 | ブループリントの文章化（[プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1 に書き起こし済み） |
| 1-2 | **ターゲット** | A-2 | **Q-13・Q-15** | 233 万社のどこを狙うか。既存 830 社の引き上げか、新規開拓か |
| 1-3 | 競合比較 | A-3 | — | D365 BC / 国産会計クラウド / kintone / 既存クラウドサービス |
| 1-4 | **費用（価格）** | A-4 | **Q-14・Q-41** | @8,000 円/月の根拠と課金単位（全従業員か、業務を行う利用者か、モジュール別か） |
| 1-5 | 目標と達成シナリオ | A-5 | Q-15 | 120 億 / 5 年の分解（新規・単価向上・移行）。**ブループリントの数字の不整合を先に解く** |
| 1-6 | **費用（開発・運用）** | A-6 | Q-20・Q-34 | 開発費・要員の概算と、**AWS の運用費の試算**（1 テナントあたり。@8,000 円で粗利が出るか） |
| 1-7 | **ブランディング素案** | **新規** | 1-2 | 誰に・何を約束する製品か（ポジショニング）、名前の意味づけ、言葉づかい（トーン）、タグラインの候補 |
| 1-8 | **マーケティング素案** | **新規** | 1-2・1-4 | 狙う顧客への入口（チャネル）、伝える価値（メッセージ）、価格の見せ方、最初の顧客の取り方 |
| 1-9 | ロードマップ・MVP | A-7 | 1-2・柱 2 | どの順で出すか。最初に売るものは何か |

> **1-7・1-8 は成果物一覧に無かったため、新規に足します**（A-8・A-9 として §4 で追加）。
> ブランディングとマーケティングを社内で誰が持つかは**未確認**です。素案は Claude Code が書き、オーナーが方向を決める前提にしています。

### 2.2 柱 2 — アーキテクチャのブループリント

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 2-1 | **共通トランザクションの整理とサービス HUB の方式** | E-8・C-4 | **Q-40・Q-33** | 取引を洗い出し（7W2H は取引テーブルの項目の整理に使う）、サービス HUB とデータ HUB の分け方を決め、共通化するもの・個別のものを分ける。リアルタイムが要るものを API で扱う構成を 2 案で比べて選ぶ（[アーキ 07](architecture/07-common-transactions.md)、**本日着手**） |
| 2-2 | 全体図の更新 | E-8 | 2-1 | 2-1 の決定を全体図 A-01・製品構成 A-03 に反映する。ブループリントの配置での全体像は [アーキ 08](architecture/08-growthnow-overview.md) の A-20 に素案を先に置いた（12/16） |
| 2-3 | **MDM・メタデータの追加・修正・削除の入口** | C-4・C-6 | N16 | 画面・一括更新・名寄せバッチ・API・初期移行。削除と無効化の扱い |
| 2-4 | アーキの論点の起票 | — | — | 04〜06・03 §8 の候補 N1〜N19 を台帳に起票するか。04 §5.4 で見つけた 02・03 との食い違い 6 点の反映 |
| 2-5 | 技術スタックの前提 | E-2 | Q-20・Q-38 | クラウド（AWS か Vercel か）と言語。1-6 の費用試算の前提にもなる |

### 2.3 柱 3 — インプリメント設計の素案

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 3-1 | **文書の位置づけ** | E-3・E-5 | Q-24 | 親（[インプリメント設計](system-implementation-design.md)）とサブ 7 本、アーキ 06 を、**要件定義の成果物に入れるか、社内の作り方の文書として分けるか**。社内に既存の標準があるか（Q-24）で変わる |
| 3-2 | サブ設計の穴の明示 | E-5〜E-7 | 3-1 | サブ 01〜07 のうち、2 月に決めることと素案のまま持ち込むことを分ける |
| 3-3 | 小さな試行（任意） | — | N7・N10 | アーキ 06 の G1（台帳を YAML にして検査を 1 つ動かす）を試すか |

---

## 3. 週ごとの計画

週は矢羽で、左から右へ進みます。矢印は依存で、灰 = 柱の中の流れ、青 = 柱をまたぐ依存、橙 = オーナーの判断が効く先、緑 = 2 月へ、です。

<!-- diagram:n-01 -->

<svg viewBox="0 0 1430 534" role="img" aria-label="事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始 12/28〜1/4（休みと仮定）、P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。行は柱 1 企画（期限を過ぎた未決 7 件の確認、背景・競合・ターゲット、価格と開発・運用費の試算、目標シナリオとブランディング、マーケティングとロードマップ、通し読み）、柱 2 アーキ（共通トランザクションとサービス HUB 2 案、全体図の更新と MDM の入口、スタックの前提と論点の起票、食い違いの反映、整合の確認、通し読み）、柱 3 インプリ（位置づけの案、穴の明示、小さな試行は任意、素案の確定、通し読み）、オーナーの判断（比較の観点と重みとリアルタイムの線 N20、ターゲット Q-13 と削除の扱い N22、課金単位とクラウドと HUB の方式 N21・N25、価格 Q-14、MVP の範囲、2 月の入口）。灰の矢印は柱の中の流れ。青は柱をまたぐ依存で、HUB 2 案の比較から観点と重みの判断へ、スタックの前提から穴の明示へ。橙はオーナーの判断が効く先で、費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、ターゲットから目標シナリオ・ブランディングへ、価格からマーケティングへ、MVP の範囲から素案の確定へ。緑は各行の通し読みから 2 月へ。" style="width:100%;height:auto;min-width:min(100%,1172px);max-width:1430px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arN010" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arN011" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arN012" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arN013" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shN01" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">1/31 までに「2 月に要件定義を始められる状態」にする（D-10）。アーキを先に、費用は年明け、ブランド・マーケは後半</text>
  <polygon points="174,38 320,38 334,61 320,84 174,84" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="254" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P1</text><text x="254" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">12/16〜18</text>
  <polygon points="338,38 494,38 508,61 494,84 338,84 352,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="423" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P2</text><text x="423" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">12/21〜25</text>
  <polygon points="512,38 582,38 596,61 582,84 512,84 526,61" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="554" y="57.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">年末年始</text><text x="554" y="71.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">休み（仮定）</text>
  <polygon points="600,38 756,38 770,61 756,84 600,84 614,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="685" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P3</text><text x="685" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/5〜8</text>
  <polygon points="774,38 930,38 944,61 930,84 774,84 788,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="859" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P4</text><text x="859" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/12〜15</text>
  <polygon points="948,38 1104,38 1118,61 1104,84 948,84 962,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1033" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P5</text><text x="1033" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/18〜22</text>
  <polygon points="1122,38 1278,38 1292,61 1278,84 1122,84 1136,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1207" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P6</text><text x="1207" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/25〜29</text>
  <polygon points="1296,38 1396,38 1410,61 1396,84 1296,84 1310,61" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2"/><text x="1353" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">2 月</text><text x="1353" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">PJ 開始</text>
  <rect x="20" y="104" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><g transform="translate(79,111) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="90" y="138.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 1 企画</text><text x="90" y="153.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">費用・ターゲット・</text><text x="90" y="168.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブランド・マーケ</text>
  <rect x="188" y="114" width="132" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="254" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">未決の確認</text><text x="254" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">期限超過 7 件</text>
  <rect x="352" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">背景・競合</text><text x="423" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ターゲットの素案</text>
  <rect x="614" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">費用の試算</text><text x="685" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">価格・開発・運用費</text>
  <rect x="788" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="859" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">目標シナリオ</text><text x="859" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ブランディング</text>
  <rect x="962" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">マーケティング</text><text x="1033" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ロードマップ・MVP</text>
  <rect x="1136" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">企画素案 1 冊</text>
  <rect x="20" y="208" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/><g transform="translate(79,215) scale(0.916667,0.916667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="90" y="257.7" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 2 アーキ</text><text x="90" y="272.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブループリント</text>
  <rect x="188" y="218" width="132" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="254" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="254" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">サービス HUB 2 案</text>
  <rect x="352" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">全体図の更新</text><text x="423" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">MDM の入口</text>
  <rect x="614" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">スタックの前提</text><text x="685" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">論点の起票</text>
  <rect x="788" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="859" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">食い違いの反映</text><text x="859" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">02・03 の 6 点</text>
  <rect x="962" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="248.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">整合の確認</text>
  <rect x="1136" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ブループリント</text>
  <rect x="20" y="312" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="2"/><g transform="translate(79,319) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="90" y="346.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 3 インプリ</text><text x="90" y="361.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">インプリメント設計</text><text x="90" y="376.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">の素案</text>
  <rect x="352" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">位置づけの案</text><text x="423" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">親・サブ 7・06</text>
  <rect x="614" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">穴の明示</text><text x="685" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">2 月に決めること</text>
  <rect x="788" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shN01)"/><text x="859" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">小さな試行</text><text x="859" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">（任意）</text>
  <rect x="962" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="352.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">素案の確定</text>
  <rect x="1136" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">インプリ素案</text>
  <rect x="20" y="416" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><g transform="translate(79,423) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="90" y="450.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">オーナーの判断</text><text x="90" y="465.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">その週に</text><text x="90" y="480.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">決めていただく</text>
  <rect x="188" y="426" width="132" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="254" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">比較の観点と重み</text><text x="254" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">リアルタイムの線 N20</text>
  <rect x="352" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="423" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ターゲット Q-13</text><text x="423" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">削除の扱い・N22</text>
  <rect x="614" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="685" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">課金単位・クラウド</text><text x="685" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HUB の方式 N21・N25</text>
  <rect x="788" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="859" y="456.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">価格 Q-14</text>
  <rect x="962" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="1033" y="456.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">MVP の範囲</text>
  <rect x="1136" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="1207" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">2 月の入口</text><text x="1207" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">入場条件 8 つ</text>
  <rect x="1306" y="104" width="104" height="386" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2"/><text x="1358" y="265.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">2 月</text><text x="1358" y="279.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">PJ 開始</text><text x="1358" y="293.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">要件定義へ</text><text x="1358" y="307.9" text-anchor="middle" font-size="9.7" fill="var(--muted)"></text><text x="1358" y="322.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">日程は</text><text x="1358" y="336.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">2 月に決まる</text>
  <text x="20" y="516.6" text-anchor="start" font-size="10" fill="var(--muted)">灰の矢印 = 柱の中の流れ　青 = 柱をまたぐ依存　橙 = オーナーの判断が効く先　緑 = 2 月へ　｜　実働はカレンダー上 27 日（12/29〜1/4 と 1/11 を休みと仮定）。オーナーが使える時間は未確認</text>
  <path d="M320,141 L352,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,141 L614,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,141 L788,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,141 L962,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,141 L1136,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M320,245 L352,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,245 L614,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,245 L788,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,245 L962,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,245 L1136,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,349 L614,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,349 L788,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,349 L962,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,349 L1136,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1278,141 L1306,141" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,245 L1306,245" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,349 L1306,349" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,453 L1306,453" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M254,272 L254,426" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arN010)"/>
  <path d="M638,168 L638,193 L594,193 L594,401 L638,401 L638,426" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M756,453 L776,453 L776,301 L906,301 L906,272" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M494,453 L506,453 L506,199 L812,199 L812,168" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M930,461 L942,461 L942,189 L986,189 L986,168" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M715,272 L715,322" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arN010)"/>
  <path d="M1033,426 L1033,376" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
</svg>

<!-- /diagram:n-01 -->

| 週 | 期間 | 実働 | 柱 1 企画 | 柱 2 アーキ | 柱 3 インプリ | オーナーに決めていただくこと |
|---|---|---|---|---|---|---|
| **P1** | 12/16〜12/18 | 3 日 | 期限を過ぎた未決 7 件の確認（Q-15・Q-16 ほか） | **2-1 共通トランザクションと 2 案の比較**（本日） | — | **比較の観点と重み**（N21 の前段）、**リアルタイムの線**（N20） |
| **P2** | 12/21〜12/25 | 5 日 | 1-1 背景・1-3 競合・1-2 ターゲットの素案 | 2-2 全体図の更新、**2-3 MDM の入口** | 3-1 位置づけの案 | ターゲット（Q-13）、MDM の削除の扱い、与信・操作の記録を共通にするか（N22） |
| — | 12/28 | 1 日 | 予備 | 予備 | — | — |
| — | 12/29〜1/4 | 休み（仮定） | — | — | — | — |
| **P3** | 1/5〜1/8 | 4 日 | **1-4 価格・1-6 開発・運用費の試算**（サービス HUB の 2 案の費用を含む） | 2-5 スタックの前提、2-4 論点の起票 | 3-2 穴の明示 | 課金単位（Q-41）、クラウド（Q-20）、**サービス HUB の方式（N21。費用の試算の後）**、ハブが止まったときの受注（N25。04 の N6 と一緒に）、データ HUB とサービス HUB の分け方（N26〜N29。[アーキ 07](architecture/07-common-transactions.md) §5.0） |
| **P4** | 1/12〜1/15 | 4 日 | 1-5 目標シナリオ、**1-7 ブランディング** | 2-4 食い違いの反映 | 3-3 試行（任意） | 価格（Q-14） |
| **P5** | 1/18〜1/22 | 5 日 | **1-8 マーケティング**、1-9 ロードマップ | 全体の整合確認 | 素案の確定 | MVP の範囲 |
| **P6** | 1/25〜1/29 | 5 日 | 企画素案の通し読み | ブループリントの通し読み | インプリ素案の通し読み | **2 月の入口の確認**（§5） |

**順番の考え方**

- **アーキを先に進めます。** 共通トランザクションとサービス HUB の方式は、価格（運用費）にも MVP の範囲にも効くためです
- **ただしサービス HUB の方式（N21）は、費用の試算（P3）の後に決めていただきます。** 「規模・費用・保守性などあらゆる観点で比べてから決める」というご指定に合わせるためです。P1 では比べる観点と重みだけを合わせます。そのため P2 の全体図の更新は、**両案を並べた形**で進めます
- **費用は年明けの最初の週に置きます。** 価格は課金単位（Q-41）とターゲット（Q-13）が決まらないと根拠が書けず、運用費はクラウドとサービス HUB の方式で変わります
- **ブランディング・マーケティングは後半です。** ターゲットと価格が決まらないと、約束する価値が書けないためです
- **Q-14（価格）・Q-41（課金単位）・Q-38（言語）は、台帳の期限 12/26 より後（P3・P4）に決める計画です。** 費用の試算とクラウドの前提が先に要るためで、台帳の期限は N24 で引き直します

---

## 4. 成果物一覧の振り分け

[成果物一覧](requirements-deliverables.md)（PM-03）の成果物を、事前整理で素案にするものと、2 月以降に書くものに分けます。**2026-12-16 に、成果物一覧そのものをこの振り分けで 2 つの表に組み替えました**（§1 要件定義まで / §2 要件定義から。概要設計の G 群（案）も追加）。下の表はその要約です。

| 区分 | 事前整理（〜1/29）で素案にする | 2 月以降に書く |
|---|---|---|
| A 企画 | A-1〜A-7、**A-8 ブランディング（新規）**、**A-9 マーケティング（新規）** | — |
| B 業務要件 | B-1 スコープ（対象・対象外の線だけ） | B-2〜B-6（業務一覧・To-Be フロー・法令要件・帳票・用語集） |
| C 機能要件 | C-4 概念データモデル（アーキ 04 で叩き台あり）、C-5 外部 IF 一覧（済） | C-1〜C-3、C-6・C-7 |
| D 非機能 | D-2 マルチテナント（方式の候補だけ） | D-1・D-3〜D-6 |
| E 方式・前提 | E-1・E-2・E-8（ブループリント）、E-3・E-5（インプリ素案）、E-4 | E-6・E-7 |
| F 管理 | F-1 未決事項台帳（期限の引き直し）、F-2 前提・制約一覧（素案） | F-3 WBS・体制図、F-4 変更管理ルール（2 月の PJ の計画で作る） |

> **B-4 法令要件を 2 月以降に回すのは、リスクがあります。** 電子帳簿保存法・インボイスは「後から足せない」ため、成果物一覧では ◎ でした。事前整理では**対応水準の論点（Q-04）を台帳に残すところまで**とし、中身は 2 月の業務要件で書く想定です。

---

## 5. 2 月の入口で揃っていてほしいもの（入場条件）

| # | 条件 | 確かめ方 |
|---|---|---|
| 1 | 企画の素案が 1 冊にまとまっていて、**決めた箇所と決めていない箇所が分かる** | A-1〜A-9 に「決定 / 仮置き / 未決（Q-NN）」が付いている |
| 2 | **ターゲットと価格の仮置き**がある | Q-13・Q-14・Q-41 が決定か、仮置きの理由つき |
| 3 | **開発・運用費の試算**がある（1 テナントあたりの AWS 費用を含む） | 試算の前提と、確かめていない前提が書いてある |
| 4 | **ブループリントの方式が決まっている**（サービス HUB の方式、共通トランザクションの範囲） | Q-40・Q-33 が決定 |
| 5 | MDM の入口が整理されている | 画面・一括・名寄せ・API・移行 × 追加・修正・削除の表がある |
| 6 | インプリメント設計の**位置づけが決まっている** | 3-1 が決定 |
| 7 | **2 月以降に誰が何を決めるか**が分かる | Q-25（体制）が決まり、未決台帳の「決める人」が埋まっている |
| 8 | 未決台帳の期限が引き直されている | 期限を過ぎた未決が 0 件か、新しい期限が付いている |

---

## 6. この計画が出す論点

| ID | 問い | 決まらないと | 決める人 | 期限 | 状態 |
|---|---|---|---|---|---|
| N23 | ブランディング・マーケティングを社内で誰が持つか（素案のレビュー役） | 1-7・1-8 の方向が決まらない | 笹尾 | 12/25 | 🔴 未起票の候補 |
| N24 | 期限を過ぎた 7 件と、12/19 までに期限を迎える 19 件（計 26 件。🔴 のみ）に、P3 以降に決める Q-14・Q-41・Q-38 を加えた 29 件の期限を、D-10 に合わせて引き直すか | 台帳の期限が意味を失う | 笹尾 | 12/18 | 🔴 未起票の候補 |

起票はしていません。台帳への起票は、オーナーの判断を待ちます。

---

## 7. このドキュメントで確認していないこと

1. **オーナーが事前整理に使える時間を確認していません。** 実働 27 日はカレンダー上の日数です
2. 年末年始の休み（12/29〜1/4）と 12/28 の扱いは**仮定**です（前回の計画と同じ。年末年始の稼働日は Q-27 で未決）
3. **ブランディング・マーケティングを社内の誰が持つか**、既にあるブランドの決まりごと（ロゴ・言葉づかい）があるかは確認していません
4. 企画の素案を**誰が承認するか**（投資判断の会議体）は確認していません
5. 2 月の PJ の体制・期間は**未定**です（D-10）。§4 の「2 月以降に書く」は、2 月の計画で組み直す前提です
6. 期限を過ぎた未決 7 件（Q-15・Q-16・Q-24・Q-25・Q-27・Q-31・Q-39）と、期限前でも柱を止める Q-13・Q-40 が、P1〜P2 に答えを得られる見込みは確かめていません
7. 費用試算（1-6）に必要な AWS の料金は、まだ取得していません
