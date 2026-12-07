# 図の棚卸し（5W2H）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 棚卸し（随時更新） |
| 対象 | GrowthNow 関連ドキュメント全体 |
| 表現手段 | インライン SVG（テーマ追従）。動きが要るものだけ JavaScript |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [システムインプリメント設計](system-implementation-design.md) |

---

## 0. なぜ図が要るか

現状のドキュメントは**文章と表だけ**です。次の 2 つが伝わりません。

1. **関係** — 外部 IF 22 件、未決 28 件、成果物 33 件。表では「何と何が繋がっているか」が読めない
2. **立ち位置** — どの文書が何を決めるのかが、読む前に分からない

とくに 2 は、文書が 5 本に増えた時点で問題になりました。**最初に実装したのが §3 の立ち位置図**です。

---

## 1. 立ち位置図（実装済み）

<svg viewBox="0 0 920 600" role="img" aria-label="ERP ドキュメント体系図：ブループリントからプログラム計画、3 つの基準文書と未決事項台帳を経て、要件定義書と概要設計書に至る流れ" style="width:100%;height:auto;max-width:920px;display:block;margin:24px auto;font-family:system-ui,sans-serif">
  <defs>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/>
    </marker>
  </defs>

  <!-- 段ラベル -->
  <g font-size="12" fill="var(--muted)" text-anchor="end">
    <text x="92" y="48">入力</text>
    <text x="92" y="148">計画</text>
    <text x="92" y="268">基準</text>
    <text x="92" y="400">状態</text>
    <text x="92" y="520">成果</text>
  </g>
  <line x1="104" y1="20" x2="104" y2="575" stroke="var(--border)" stroke-dasharray="3 4"/>

  <!-- 入力 -->
  <rect x="300" y="20" width="320" height="52" rx="10" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="460" y="42" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">GrowthNow ブループリント</text>
  <text x="460" y="60" text-anchor="middle" font-size="11" fill="var(--muted)">画像 PDF・テキスト層なし / 目視で書き起こし</text>
  <line x1="460" y1="72" x2="460" y2="112" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 計画 -->
  <rect x="300" y="116" width="320" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="460" y="138" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">プログラム計画</text>
  <text x="460" y="156" text-anchor="middle" font-size="11" fill="var(--muted)">読解・外部 IF・論点・スケジュール</text>
  <line x1="460" y1="168" x2="460" y2="196" stroke="var(--muted)"/>
  <line x1="200" y1="196" x2="720" y2="196" stroke="var(--muted)"/>
  <line x1="200" y1="196" x2="200" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="460" y1="196" x2="460" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="720" y1="196" x2="720" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 基準 3 本 -->
  <g>
    <rect x="120" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="200" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">PJ 運営ガイド</text>
    <text x="200" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">どう進めるか</text>
    <text x="200" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">体制・ゲート・完了判定</text>
  </g>
  <g>
    <rect x="380" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="460" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">インプリメント設計</text>
    <text x="460" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">どう作るか</text>
    <text x="460" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">仕組み 28 項目・標準化</text>
  </g>
  <g>
    <rect x="640" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="720" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">成果物一覧</text>
    <text x="720" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">何を出すか</text>
    <text x="720" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">33 件 / 1 月必須 18</text>
  </g>

  <line x1="200" y1="312" x2="200" y2="340" stroke="var(--muted)"/>
  <line x1="460" y1="312" x2="460" y2="340" stroke="var(--muted)"/>
  <line x1="720" y1="312" x2="720" y2="340" stroke="var(--muted)"/>
  <line x1="200" y1="340" x2="720" y2="340" stroke="var(--muted)"/>
  <line x1="460" y1="340" x2="460" y2="364" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 未決事項台帳 -->
  <rect x="300" y="368" width="320" height="58" rx="10" fill="var(--bg3)" stroke="#f59e0b" stroke-width="2"/>
  <text x="460" y="391" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">未決事項台帳</text>
  <text x="460" y="410" text-anchor="middle" font-size="11.5" fill="var(--muted)">何が決まっていないか — 未決 28 / 決定 6</text>
  <text x="460" y="443" text-anchor="middle" font-size="10.5" fill="var(--muted)">載っていない未決は「決まった」ものとして扱われる</text>
  <line x1="460" y1="455" x2="460" y2="478" stroke="var(--muted)"/>
  <line x1="280" y1="478" x2="640" y2="478" stroke="var(--muted)"/>
  <line x1="280" y1="478" x2="280" y2="500" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="640" y1="478" x2="640" y2="500" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 成果 -->
  <rect x="170" y="504" width="220" height="56" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="280" y="527" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--text)">要件定義書 v1.0</text>
  <text x="280" y="546" text-anchor="middle" font-size="11" fill="var(--muted)">合意・投資判断・開発指示</text>
  <rect x="530" y="504" width="220" height="56" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="640" y="527" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--text)">概要設計書 v1.0</text>
  <text x="640" y="546" text-anchor="middle" font-size="11" fill="var(--muted)">方式・データモデル</text>

  <rect x="790" y="504" width="120" height="56" rx="10" fill="none" stroke="#ef4444" stroke-dasharray="4 3"/>
  <text x="850" y="528" text-anchor="middle" font-size="12" font-weight="700" fill="#ef4444">2027-01-31</text>
  <text x="850" y="546" text-anchor="middle" font-size="10.5" fill="var(--muted)">締切</text>
</svg>

| | |
|---|---|
| ID | O-01 |
| 載せる文書 | 本書 / PJ 運営ガイド / システムインプリメント設計 |
| 種類 | 階層・流れ |
| 手段 | インライン SVG |

**3 本の基準文書は「どう進めるか / どう作るか / 何を出すか」で割れています。** 重なっているように見えたら、どちらかに寄せてください。

---

## 2. 5W2H による棚卸し

凡例 — 優先度 **★★** 1 月必須 / **★** 1 月に素案 / ☆ 2 月以降
状態 ✅ 実装済み / ⬜ 未着手

### Why — なぜ作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| Y-01 | 目標 120 億の分解 | 6 億 × 20 倍の内訳。新規 / 単価向上 / 移行の比率 | 企画書 | SVG（ウォーターフォール） | ★★ | ⬜ |
| Y-02 | 市場ポジショニング | 価格 × 機能範囲の平面に D365 / 現状クラウド / kintone / GrowthNow を配置 | 企画書 | SVG（散布） | ★★ | ⬜ |
| Y-03 | 市場規模 | 233 万社 / 163 万社 / 7,000 万人の関係 | 企画書 | SVG（入れ子） | ★ | ⬜ |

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
| N-01 | **週次スケジュール** | 12/08〜01/31 の 7 週。年末年始の空白 | プログラム計画 | SVG（ガント） | ★★ | ⬜ |
| N-02 | 未決の期限分布 | 12/12 に 5 件、12/19 に 12 件 | 未決事項台帳 | SVG（棒） | ★ | ⬜ |
| N-03 | プロダクトロードマップ | MVP から先の順序 | 企画書 | SVG | ★ | ⬜ |

### Where — どこに

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| E-01 | システム配置 | AWS と Vercel の分割。データの所在 | 概要設計書 | SVG | ★★ | ⬜ |
| E-02 | **ドキュメント配置** | MD 原本 → HTML / Word / PowerPoint | PJ 運営ガイド | SVG | ★★ | ⬜ |
| E-03 | マルチテナント分離方式の比較 | 完全分離 / 共有 / 中間 | 概要設計書 | SVG | ★★ | ⬜ |

### How — どうやって

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **O-01** | **ドキュメント立ち位置** | 本書 §1 | 3 文書 | SVG | ★★ | **✅** |
| O-02 | 開発プロセスとゲート | 7 フェーズと抜ける条件 | PJ 運営ガイド | SVG | ★★ | ⬜ |
| O-03 | 3 層レビュー | L0 / L1 / L2 と致命軸 | PJ 運営ガイド | SVG | ★ | ⬜ |
| O-04 | **顧客改修受付フロー** | 画面 → CI → 結果。decision-cockpit 参照 | インプリメント設計 | SVG（シーケンス） | ★★ | ⬜ |
| O-05 | Skill / Subagent / Memory の関係 | 標準化資産の構造 | インプリメント設計 | SVG | ★★ | ⬜ |
| O-06 | 仕組み 28 項目の充足状況 | ✅3 / 🔶13 / ❌12 の分布 | インプリメント設計 | SVG（ヒートマップ） | ★ | ⬜ |

### How much — いくら

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| M-01 | 価格比較 | D365 @20,000 / 現状 @400 / GrowthNow @8,000 | 企画書 | SVG（棒） | ★★ | ⬜ |
| M-02 | 収益モデル | ライセンス / 初期移行 / 受託 / コンサルの構成 | 企画書 | SVG | ★ | ⬜ |
| M-03 | 開発費と回収 | 投資とリターンの時系列 | 企画書 | SVG | ★ | ⬜ |

---

## 3. 集計

| 観点 | 件数 | うち ★★ |
|---|---|---|
| Why | 3 | 2 |
| What | 6 | 5 |
| Who | 3 | 2 |
| When | 3 | 1 |
| Where | 3 | 3 |
| How | 6 | 4 |
| How much | 3 | 1 |
| **合計** | **27** | **18** |

**実装済みは 1 件（O-01）、残り 26 件。** ★★ が 18 件あり、1 月必須の文書成果物 18 件とほぼ同数です。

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
- [要件定義で必要な成果物一覧](requirements-deliverables.md)
