# PJ 運営ガイド（AI 駆動開発前提）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 運営ガイド（v0.1 素案） |
| 対象 | GrowthNow 開発、および今後の AI 駆動開発案件 |
| 前提 | Claude Code × GitHub（`gh` コマンド操作） / AWS または Vercel |
| 関連 | [システムインプリメント設計](system-implementation-design.md) / [未決事項台帳](open-questions.md) |

---

## 0. このガイドの立ち位置

**案件が決まっていない段階のガイドです。** 特定案件の運営手順ではなく、**案件が来たときにそのまま持ち込める運営の型**を定めます。

従来の PJ 運営ガイドと決定的に違うのは、**作業者の多くが AI になる**ことです。そこから次の 3 つが変わります。

1. **役割分担の記述先が変わる** — 人の職務記述書ではなく、Subagent 定義と Skill が実体になる
2. **「完了」の扱いが変わる** — AI の「できました」は主張であって事実ではない（§6）
3. **ドキュメントが実行対象になる** — ルールを書けば AI の挙動が変わる。読まれない規約は存在しないのと同じ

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
  <path d="M126,278 H346 A8,8 0 0 1 354,286 V379 C287.9,397 184.1,365 118,379 V286 A8,8 0 0 1 126,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M119,304 H353" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="236.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PJ 運営ガイド</text>
  <text x="236.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう進めるか</text>
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・ゲート・完了判定</text>
  <rect x="294" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="324" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V379 C565.9,397 462.1,365 396,379 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">インプリメント設計</text>
  <text x="514.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう作るか</text>
  <text x="514.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">仕組み 28 項目・標準化</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V319 C843.9,337 740.1,305 674,319 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">成果物一覧</text>
  <text x="792.0" y="320" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">文書 34 件 / 1 月必須 20</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V379 C843.9,397 740.1,365 674,379 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">図の棚卸し</text>
  <text x="792.0" y="380" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 31 件 / 1 月必須 22</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 38 / 決定 7</text>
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


**3 本の基準文書は「どう進めるか / どう作るか / 何を出すか」で割れています。**
本書は左の「どう進めるか」にあたります。必要な図の一覧は[図の棚卸し](diagram-inventory.md)を参照してください。

---

## 1. 体制と役割

### 1.0 開発のループ

**誰が・いつ・どこで・何を使って**作るのかを 1 枚にしたものです。

**一方向の流れではなく、ループとして描いています。** 直線で描くと「動かす」で終わる絵になりますが、
実際には**レビューの指摘**と**記録**が次の周回の入力になります。

さらに **ループは入れ子**です。

| | 何が回るか | どれくらい回るか |
|---|---|---|
| **外側** | 案件の周回（決める → 作る → 検証 → レビュー → 公開 → 動かす） | 案件ごと |
| **内側** | やり直しの周回（CI/CD・L0/L1/L2） | **1 周の中で何度も** |

中心の**記録**（未決事項台帳 / task-log / Case Bank）が、周回をまたいで残る唯一のものです。
ここが更新されないまま回ると、**同じ議論と同じ失敗を繰り返します**。

<!-- diagram:o-07 -->

<svg viewBox="0 0 900 806" role="img" aria-label="開発のループ図。決める・作る・検証する・レビューする・公開する・動かすの 6 段が円環に並び、最後から最初へ戻って次の開発につながる。内側には作ると検証を往復するやり直しのループがあり、中心には周回をまたいで残る記録が置かれている。" style="width:100%;height:auto;min-width:min(100%,738px);max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shL" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlL" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <path d="M559.7,137.1 A272,272 0 0,1 615.0,169.8" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="615" y="107" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">依頼</text>
  <path d="M719.8,351.2 A272,272 0 0,1 719.8,420.8" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="774" y="386" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">成果物</text>
  <path d="M615.0,602.2 A272,272 0 0,1 559.7,634.9" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="615" y="665" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">合格したら</text>
  <path d="M340.3,634.9 A272,272 0 0,1 285.0,602.2" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="285" y="665" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">承認</text>
  <path d="M180.2,420.8 A272,272 0 0,1 180.2,351.2" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="126" y="386" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">配信</text>
  <path d="M285.0,169.8 A272,272 0 0,1 340.3,137.1" fill="none" stroke="var(--accent2)" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#arAL)"/>
  <text x="285" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">次の開発へ</text>
  <path d="M620,460 C598,386 598,386 620,312" fill="none" stroke="var(--warn)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arWL)"/>
  <text x="634" y="382" font-size="10" font-weight="700" fill="var(--warn)">不合格なら直す</text>
  <text x="634" y="397" font-size="9" fill="var(--muted)">何度でも回る</text>
  <circle cx="450" cy="386" r="102" fill="var(--bg3)" stroke="var(--border2)" stroke-width="2" filter="url(#shlL)"/>
  <circle cx="450" cy="342" r="19" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.12"><ellipse cx="450" cy="336.11" rx="7.7748" ry="3.0627999999999997"/><path d="M442.2252,336.11 v11.78 a7.7748,3.0627999999999997 0 0 0 15.5496,0 v-11.78"/><path d="M442.2252,342 a7.7748,3.0627999999999997 0 0 0 15.5496,0"/></g>
  <text x="450" y="384" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">記録</text>
  <text x="450" y="404" text-anchor="middle" font-size="9.5" fill="var(--muted)">未決事項台帳</text>
  <text x="450" y="420" text-anchor="middle" font-size="9.5" fill="var(--muted)">task-log / Case Bank</text>
  <text x="450" y="444" text-anchor="middle" font-size="9" fill="var(--accent2)">周回ごとに更新され</text>
  <text x="450" y="458" text-anchor="middle" font-size="9" fill="var(--accent2)">次の入力になる</text>
  <rect x="344" y="60" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="361" cy="77" r="12" fill="var(--accent2)"/>
  <text x="361" y="81" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">1</text>
  <circle cx="382.0" cy="120.0" r="18" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.46" stroke-linecap="round"><circle cx="382.0" cy="115.3128" r="3.7944000000000004"/><path d="M375.0808,128.0352 a6.9192,6.472799999999999 0 0 1 13.8384,0"/></g>
  <text x="410" y="108" font-size="14" font-weight="700" fill="var(--text)">決める</text>
  <text x="410" y="126" font-size="9.5" fill="var(--muted)">人 / 手元</text>
  <rect x="408" y="136" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent2) 13%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="475" y="151" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">未決事項台帳・論点</text>
  <rect x="580" y="196" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="597" cy="213" r="12" fill="var(--accent)"/>
  <text x="597" y="217" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">2</text>
  <circle cx="617.5589098293674" cy="256.0" r="18" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.01" stroke-linecap="round"><circle cx="617.5589098293674" cy="256.0" r="6.9192"/><path d="M610.6397098293673,256.0 h13.8384"/><path d="M617.5589098293674,249.0808 v13.8384"/><circle cx="617.5589098293674" cy="256.0" r="2.0088" fill="var(--accent)" stroke="none"/></g>
  <text x="646" y="244" font-size="14" font-weight="700" fill="var(--text)">作る</text>
  <text x="646" y="262" font-size="9.5" fill="var(--muted)">AI / 手元</text>
  <rect x="644" y="272" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent) 13%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="711" y="287" text-anchor="middle" font-size="8.0" font-weight="700" fill="var(--accent)">Skill / Subagent / Memory</text>
  <rect x="580" y="468" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="597" cy="485" r="12" fill="var(--accent)"/>
  <text x="597" y="489" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">3</text>
  <circle cx="617.5589098293674" cy="528.0" r="18" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.01" stroke-linejoin="round"><path d="M617.5589098293674,519.072 l6.9192,2.9016 v5.58 a10.044,10.044 0 0 1 -6.9192,9.3744 a10.044,10.044 0 0 1 -6.9192,-9.3744 v-5.58 Z"/></g>
  <text x="646" y="516" font-size="14" font-weight="700" fill="var(--text)">検証する</text>
  <text x="646" y="534" font-size="9.5" fill="var(--muted)">AI＋仕組み / CI</text>
  <rect x="644" y="544" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent) 13%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="711" y="559" text-anchor="middle" font-size="8.0" font-weight="700" fill="var(--accent)">L0 → L1 → L2 / Playwright</text>
  <rect x="344" y="604" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="361" cy="621" r="12" fill="var(--accent2)"/>
  <text x="361" y="625" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">4</text>
  <circle cx="382.0" cy="664.0" r="18" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.46" stroke-linecap="round"><circle cx="382.0" cy="659.3128" r="3.7944000000000004"/><path d="M375.0808,672.0352 a6.9192,6.472799999999999 0 0 1 13.8384,0"/></g>
  <text x="410" y="652" font-size="14" font-weight="700" fill="var(--text)">レビューする</text>
  <text x="410" y="670" font-size="9.5" fill="var(--muted)">人 / GitHub</text>
  <rect x="408" y="680" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent2) 13%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="475" y="695" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">PR レビュー・受入判定</text>
  <rect x="108" y="468" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="125" cy="485" r="12" fill="var(--ok)"/>
  <text x="125" y="489" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">5</text>
  <circle cx="146.44109017063266" cy="528.0" r="18" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="2.12" stroke-linecap="round"><circle cx="140.86109017063265" cy="521.862" r="2.5668"/><circle cx="140.86109017063265" cy="534.9192" r="2.5668"/><circle cx="152.91389017063267" cy="521.862" r="2.5668"/><path d="M140.86109017063265,524.4288 V532.3524"/><path d="M152.91389017063267,524.4288 v3.5712 a5.022,5.022 0 0 1 -5.022,5.022 h-2.0088"/></g>
  <text x="174" y="516" font-size="14" font-weight="700" fill="var(--text)">公開する</text>
  <text x="174" y="534" font-size="9.5" fill="var(--muted)">仕組み / GitHub</text>
  <rect x="172" y="544" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--ok) 13%,transparent)" stroke="var(--ok)" stroke-width="1"/>
  <text x="239" y="559" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">Actions / Pages</text>
  <rect x="108" y="196" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--info)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="125" cy="213" r="12" fill="var(--info)"/>
  <text x="125" y="217" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">6</text>
  <circle cx="146.4410901706327" cy="255.99999999999997" r="18" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90"><rect x="137.73629017063269" y="246.84879999999998" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="249.1924" r="0.7812000000000001" fill="var(--info)" stroke="none"/><rect x="137.73629017063269" y="253.54479999999998" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="255.8884" r="0.7812000000000001" fill="var(--info)" stroke="none"/><rect x="137.73629017063269" y="260.2407999999999" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="262.58439999999996" r="0.7812000000000001" fill="var(--info)" stroke="none"/></g>
  <text x="174" y="244" font-size="14" font-weight="700" fill="var(--text)">動かす・学ぶ</text>
  <text x="174" y="262" font-size="9.5" fill="var(--muted)">クラウド / 記録</text>
  <rect x="172" y="272" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--info) 13%,transparent)" stroke="var(--info)" stroke-width="1"/>
  <text x="239" y="287" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--info)">稼働・task-log・Case Bank</text>
  <text x="24" y="774" font-size="11.5" font-weight="700" fill="var(--text)">凡例</text>
  <rect x="80" y="762" width="14" height="14" rx="4" fill="var(--accent2)"/>
  <text x="102" y="774" font-size="11" fill="var(--muted)">人が担う</text>
  <rect x="264" y="762" width="14" height="14" rx="4" fill="var(--accent)"/>
  <text x="286" y="774" font-size="11" fill="var(--muted)">AI が担う</text>
  <rect x="448" y="762" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="470" y="774" font-size="11" fill="var(--muted)">仕組みが自動で担う</text>
  <rect x="632" y="762" width="14" height="14" rx="4" fill="var(--info)"/>
  <text x="654" y="774" font-size="11" fill="var(--muted)">実行環境・記録</text>
  <text x="24" y="794" font-size="10" fill="var(--muted)">外側＝案件の周回（レビューの指摘と記録が次の入力になる）／内側＝やり直しの周回（CI/CD・L0/L1/L2。1 周の中で何度も回る）</text>
</svg>

<!-- /diagram:o-07 -->

### 1.1 人と AI の分担

| 区分 | 担当 | 具体 |
|---|---|---|
| **決める** | 人 | 範囲、優先順位、トレードオフ、投資判断、顧客合意 |
| **確かめる** | 人 + 仕組み | 証拠の確認、受入判定、統制系変更のレビュー |
| **作る** | AI | 調査、設計案、実装、文書、図、テスト |
| **回す** | 仕組み | CI、レビュー、公開、記録 |

> **人の仕事は減りますが、難しくなります。** 「どこまでを AI に任せ、どこで引き取るか」の設計が主業務になるため、**判断の質がそのまま成果物の質**になります。

### 1.2 ロール定義の置き場所

| ロール記述 | 置き場所 | 版管理 |
|---|---|---|
| AI の役割 | Subagent 定義（`.claude/agents/*.md`） | Git |
| 工程の手順 | Skill（`SKILL.md`） | Git |
| 守らせたい制約 | `CLAUDE.md` / `rules/` | Git |
| 人の役割 | 本ガイド §1.1 + 体制図 | Git（MD 原本） |

**人の体制図と AI の体制定義を別管理にしないこと。** 片方だけ更新されると、誰も気づかないまま分担がズレます。

---

## 1.5 アーキテクチャ全体図（ブループリント）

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

<svg viewBox="0 0 1160 742" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。左に業務モジュール、中央に業務連携・データハブ、右に分析基盤の 3 ゾーン。共通マスタの正本はハブ、業務トランザクションの正本は各モジュールに置く。DWH とインフラとテナント分離は未決として破線で示している。" style="width:100%;height:auto;min-width:min(100%,951px);max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="20" y="42" font-size="10" fill="var(--warn)">橙の破線＝まだ決まっていない要素。実線＝前提が確定しているもの</text>
  <rect x="20" y="56" width="230" height="540" rx="14" fill="color-mix(in srgb,var(--accent2) 7%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.4" opacity=".95"/>
  <rect x="20" y="56" width="230" height="34" rx="14" fill="var(--accent2)"/>
  <rect x="20" y="76" width="230" height="14" fill="var(--accent2)"/>
  <text x="34" y="79" font-size="13.5" font-weight="700" fill="#fff">業務モジュール</text>
  <text x="236" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".85">正本はここ</text>
  <rect x="266" y="56" width="600" height="600" rx="14" fill="color-mix(in srgb,var(--accent) 7%,var(--bg3))" stroke="var(--accent)" stroke-width="1.4" opacity=".95"/>
  <rect x="266" y="56" width="600" height="34" rx="14" fill="var(--accent)"/>
  <rect x="266" y="76" width="600" height="14" fill="var(--accent)"/>
  <text x="280" y="79" font-size="13.5" font-weight="700" fill="#fff">業務連携・データハブ</text>
  <text x="852" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".85">共通マスタの正本</text>
  <rect x="882" y="56" width="258" height="600" rx="14" fill="color-mix(in srgb,var(--ok) 7%,var(--bg3))" stroke="var(--ok)" stroke-width="1.4" opacity=".95"/>
  <rect x="882" y="56" width="258" height="34" rx="14" fill="var(--ok)"/>
  <rect x="882" y="76" width="258" height="14" fill="var(--ok)"/>
  <text x="896" y="79" font-size="13.5" font-weight="700" fill="#fff">分析基盤</text>
  <text x="1126" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".85">DWH は未決</text>
  <rect x="34" y="104" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="124.0" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="46" y="139.0" font-size="9" fill="var(--muted)">Python / PostgreSQL</text>
  <rect x="192" y="109" width="39" height="15" rx="7.5" fill="color-mix(in srgb,var(--accent2) 18%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="211.5" y="120" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent2)">既存</text>
  <rect x="34" y="162" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="182.0" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="46" y="197.0" font-size="9" fill="var(--muted)">既存アプリ</text>
  <rect x="192" y="167" width="39" height="15" rx="7.5" fill="color-mix(in srgb,var(--accent2) 18%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="211.5" y="178" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent2)">既存</text>
  <rect x="34" y="220" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="240.0" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="46" y="255.0" font-size="9" fill="var(--muted)">Java 系 または Python</text>
  <rect x="34" y="278" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="298.0" font-size="11.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="46" y="313.0" font-size="9" fill="var(--muted)">仕訳の正本</text>
  <rect x="34" y="336" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="356.0" font-size="11.5" font-weight="700" fill="var(--text)">HCM・GW</text>
  <text x="46" y="371.0" font-size="9" fill="var(--muted)">人事・労務・評価</text>
  <rect x="34" y="394" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="46" y="421.0" font-size="11.5" font-weight="700" fill="var(--text)">勤怠 / 経費 / 明細</text>
  <rect x="34" y="470" width="202" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="56" cy="493.0" r="13" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.77" stroke-linecap="round"><circle cx="56" cy="489.6148" r="2.7404"/><path d="M51.0028,498.8032 a4.9972,4.6748 0 0 1 9.9944,0"/></g>
  <text x="76" y="490.0" font-size="11.5" font-weight="700" fill="var(--text)">業務ポータル</text>
  <text x="76" y="505.0" font-size="9" fill="var(--muted)">利用者の入口</text>
  <rect x="34" y="530" width="202" height="52" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4" filter="url(#shA1)"/>
  <circle cx="56" cy="556.0" r="13" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.45" stroke-linecap="round"><rect x="51.3252" y="551.3252" width="9.3496" height="9.3496" rx="1.4508"/><rect x="54.0656" y="554.0656" width="3.8688000000000002" height="3.8688000000000002" rx="0.6448"/><path d="M53.582,551.3252 V549.2296"/><path d="M53.582,560.6748 V562.7704"/><path d="M51.3252,553.582 H49.2296"/><path d="M60.6748,553.582 H62.7704"/><path d="M56,551.3252 V549.2296"/><path d="M56,560.6748 V562.7704"/><path d="M51.3252,556.0 H49.2296"/><path d="M60.6748,556.0 H62.7704"/><path d="M58.418,551.3252 V549.2296"/><path d="M58.418,560.6748 V562.7704"/><path d="M51.3252,558.418 H49.2296"/><path d="M60.6748,558.418 H62.7704"/></g>
  <text x="76" y="553.0" font-size="11.5" font-weight="700" fill="var(--text)">顧客改修機構</text>
  <text x="76" y="568.0" font-size="9" fill="var(--muted)">ノーコード / AI</text>
  <rect x="282" y="104" width="150" height="92" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="304" cy="150.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.45" stroke-linecap="round"><path d="M299.97,144.358 v4.03 a4.03,4.03 0 0 0 8.06,0 v-4.03"/><path d="M302.2268,143.2296 v2.418"/><path d="M305.7732,143.2296 v2.418"/><path d="M304,152.418 v4.03"/></g>
  <text x="324" y="154.0" font-size="11.5" font-weight="700" fill="var(--text)">アダプタ群</text>
  <text x="324" y="158" font-size="9" fill="var(--muted)">Python / Java</text>
  <text x="324" y="171" font-size="9" fill="var(--muted)">API・イベント・</text>
  <text x="324" y="184" font-size="9" fill="var(--muted)">ファイル変換</text>
  <rect x="452" y="100" width="164" height="44" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="474" cy="122.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.45" stroke-linejoin="round"><path d="M469.8088,115.55199999999999 h5.4808 l2.9016,2.9016 v9.9944 h-8.3824 Z"/><path d="M471.7432,122.3224 h4.5136"/><path d="M471.7432,124.9016 h4.5136"/></g>
  <text x="494" y="119.0" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ API</text>
  <text x="494" y="134.0" font-size="9" fill="var(--muted)">採番・承認・照会</text>
  <rect x="452" y="156" width="164" height="44" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="474" cy="178.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.53" stroke-linecap="round"><circle cx="469.97" cy="173.567" r="1.8538000000000001"/><circle cx="469.97" cy="182.9972" r="1.8538000000000001"/><circle cx="478.6748" cy="173.567" r="1.8538000000000001"/><path d="M469.97,175.42079999999999 V181.1434"/><path d="M478.6748,175.42079999999999 v2.5792 a3.6270000000000002,3.6270000000000002 0 0 1 -3.6270000000000002,3.6270000000000002 h-1.4508"/></g>
  <text x="494" y="175.0" font-size="11.5" font-weight="700" fill="var(--text)">イベント配信</text>
  <text x="494" y="190.0" font-size="9" fill="var(--muted)">確定した業務イベント</text>
  <rect x="628" y="156" width="104" height="44" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <text x="640" y="175.0" font-size="11.5" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="640" y="190.0" font-size="9" fill="var(--muted)">伝票関連付け</text>
  <path d="M748,106 a52.0,14 0 0 1 104,0 v100 a52.0,14 0 0 1 -104,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.2" filter="url(#shlA1)"/>
  <ellipse cx="800.0" cy="106" rx="52.0" ry="14" fill="var(--bg3)" stroke="var(--accent)" stroke-width="2.2"/>
  <text x="800.0" y="138" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">PostgreSQL</text>
  <text x="800.0" y="156" text-anchor="middle" font-size="9" fill="var(--muted)">mdm — 共通マスタ</text>
  <text x="800.0" y="174" text-anchor="middle" font-size="9" fill="var(--muted)">integration — 連携履歴</text>
  <text x="800.0" y="192" text-anchor="middle" font-size="9" fill="var(--muted)">ods — 横断照会</text>
  <rect x="282" y="236" width="250" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="304" cy="259.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.45" stroke-linejoin="round"><path d="M304,252.552 l4.9972,2.0956 v4.03 a7.2540000000000004,7.2540000000000004 0 0 1 -4.9972,6.7704 a7.2540000000000004,7.2540000000000004 0 0 1 -4.9972,-6.7704 v-4.03 Z"/></g>
  <text x="324" y="256.0" font-size="11.5" font-weight="700" fill="var(--text)">業務 API</text>
  <text x="324" y="271.0" font-size="9" fill="var(--muted)">権限確認・署名付き URL</text>
  <rect x="560" y="236" width="172" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="582" cy="259.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.37"><rect x="575.7132" y="252.3908" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="577.8088" cy="254.0834" r="0.5642" fill="var(--accent)" stroke="none"/><rect x="575.7132" y="257.22679999999997" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="577.8088" cy="258.9194" r="0.5642" fill="var(--accent)" stroke="none"/><rect x="575.7132" y="262.0628" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="577.8088" cy="263.7554" r="0.5642" fill="var(--accent)" stroke="none"/></g>
  <text x="602" y="256.0" font-size="11.5" font-weight="700" fill="var(--text)">オブジェクトストレージ</text>
  <text x="602" y="271.0" font-size="9" fill="var(--muted)">画像・動画の原本</text>
  <rect x="282" y="310" width="450" height="44" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="304" cy="332.0" r="13" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.45"><ellipse cx="304" cy="327.97" rx="5.3196" ry="2.0956"/><path d="M298.6804,327.97 v8.06 a5.3196,2.0956 0 0 0 10.6392,0 v-8.06"/><path d="M298.6804,332.0 a5.3196,2.0956 0 0 0 10.6392,0"/></g>
  <text x="324" y="329.0" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション（受注・出荷・仕訳の対応）</text>
  <text x="324" y="344.0" font-size="9" fill="var(--muted)">document_line / document_link で伝票明細どうしを結ぶ</text>
  <rect x="282" y="376" width="568" height="86" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="296" y="396" font-size="11" font-weight="700" fill="var(--text)">横断（全モジュール共通）</text>
  <rect x="296" y="406" width="128" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="360" y="425" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">認証・権限</text>
  <text x="360" y="439" text-anchor="middle" font-size="8.5" fill="var(--muted)">SSO / ロール</text>
  <rect x="435" y="406" width="128" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="499" y="425" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">監査証跡</text>
  <text x="499" y="439" text-anchor="middle" font-size="8.5" fill="var(--muted)">誰が何を</text>
  <rect x="574" y="406" width="128" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="638" y="425" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">テナント分離</text>
  <text x="638" y="439" text-anchor="middle" font-size="8.5" fill="var(--muted)">方式は未決</text>
  <rect x="713" y="406" width="128" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="777" y="425" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ジョブ基盤</text>
  <text x="777" y="439" text-anchor="middle" font-size="8.5" fill="var(--muted)">締め・夜間</text>
  <rect x="282" y="478" width="568" height="56" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="296" y="500" font-size="11" font-weight="700" fill="var(--text)">インフラ: AWS または Vercel（未決 Q-20）</text>
  <text x="296" y="518" font-size="9.5" fill="var(--muted)">基幹データと監査証跡の所在をどちらに置くかで、以降の選択がすべて決まる</text>
  <rect x="282" y="550" width="568" height="90" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="296" y="570" font-size="11" font-weight="700" fill="var(--text)">この構成の要点</text>
  <text x="296" y="588" font-size="9.5" fill="var(--muted)">・各モジュールはハブのテーブルを直接更新しない。公開 API とイベント経由でのみ連携する</text>
  <text x="296" y="605" font-size="9.5" fill="var(--muted)">・共通マスタの正本はハブ。業務トランザクションの正本は各モジュール</text>
  <text x="296" y="622" font-size="9.5" fill="var(--muted)">・伝票は明細どうしを結ぶ（分納・合算計上を表現するため、ヘッダに 1 対 1 で持たせない）</text>
  <rect x="896" y="100" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="918" cy="122.0" r="13" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.45" stroke-linecap="round"><rect x="913.3252" y="117.3252" width="9.3496" height="9.3496" rx="1.4508"/><rect x="916.0656" y="120.0656" width="3.8688000000000002" height="3.8688000000000002" rx="0.6448"/><path d="M915.582,117.3252 V115.2296"/><path d="M915.582,126.6748 V128.7704"/><path d="M913.3252,119.582 H911.2296"/><path d="M922.6748,119.582 H924.7704"/><path d="M918,117.3252 V115.2296"/><path d="M918,126.6748 V128.7704"/><path d="M913.3252,122.0 H911.2296"/><path d="M922.6748,122.0 H924.7704"/><path d="M920.418,117.3252 V115.2296"/><path d="M920.418,126.6748 V128.7704"/><path d="M913.3252,124.418 H911.2296"/><path d="M922.6748,124.418 H924.7704"/></g>
  <text x="938" y="119.0" font-size="11.5" font-weight="700" fill="var(--text)">差分抽出</text>
  <text x="938" y="134.0" font-size="9" fill="var(--muted)">業務データを分析側へ</text>
  <rect x="896" y="158" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="918" cy="180.0" r="13" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.37"><rect x="911.7132" y="173.3908" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="913.8088" cy="175.0834" r="0.5642" fill="var(--ok)" stroke="none"/><rect x="911.7132" y="178.2268" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="913.8088" cy="179.9194" r="0.5642" fill="var(--ok)" stroke="none"/><rect x="911.7132" y="183.0628" width="12.5736" height="3.3852" rx="0.8866"/><circle cx="913.8088" cy="184.7554" r="0.5642" fill="var(--ok)" stroke="none"/></g>
  <text x="938" y="177.0" font-size="11.5" font-weight="700" fill="var(--text)">分析用ストレージ</text>
  <text x="938" y="192.0" font-size="9" fill="var(--muted)">列指向 / パーティション</text>
  <rect x="896" y="216" width="230" height="52" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4" filter="url(#shA1)"/>
  <text x="908" y="239.0" font-size="11.5" font-weight="700" fill="var(--text)">DWH・クエリ基盤</text>
  <text x="908" y="254.0" font-size="9" fill="var(--muted)">候補は未決（Q-32）</text>
  <rect x="896" y="282" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="918" cy="304.0" r="13" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.45" stroke-linejoin="round"><path d="M913.8088,297.552 h5.4808 l2.9016,2.9016 v9.9944 h-8.3824 Z"/><path d="M915.7432,304.3224 h4.5136"/><path d="M915.7432,306.9016 h4.5136"/></g>
  <text x="938" y="301.0" font-size="11.5" font-weight="700" fill="var(--text)">メタデータカタログ</text>
  <text x="938" y="316.0" font-size="9" fill="var(--muted)">テーブル定義</text>
  <rect x="896" y="340" width="230" height="52" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="918" cy="366.0" r="13" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.45" stroke-linecap="round"><circle cx="918" cy="366.0" r="4.9972"/><path d="M913.0028,366.0 h9.9944"/><path d="M918,361.0028 v9.9944"/><circle cx="918" cy="366.0" r="1.4508" fill="var(--ok)" stroke="none"/></g>
  <text x="938" y="363.0" font-size="11.5" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="938" y="378.0" font-size="9" fill="var(--muted)">「BI ツール不要」の実体</text>
  <rect x="896" y="406" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA1)"/>
  <circle cx="918" cy="428.0" r="13" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.45" stroke-linejoin="round"><path d="M913.8088,421.552 h5.4808 l2.9016,2.9016 v9.9944 h-8.3824 Z"/><path d="M915.7432,428.3224 h4.5136"/><path d="M915.7432,430.9016 h4.5136"/></g>
  <text x="938" y="425.0" font-size="11.5" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="938" y="440.0" font-size="9" fill="var(--muted)">OCR・文字起こし</text>
  <rect x="896" y="466" width="230" height="174" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-dasharray="6 5"/>
  <text x="910" y="486" font-size="10.5" font-weight="700" fill="var(--text)">分析側で先に決めること</text>
  <text x="910" y="506" font-size="9" fill="var(--muted)">・DWH をどれにするか（Q-32）</text>
  <text x="910" y="523" font-size="9" fill="var(--muted)">・更新はバッチか CDC か</text>
  <text x="910" y="540" font-size="9" fill="var(--muted)">・テナント横断の集計を</text>
  <text x="910" y="557" font-size="9" fill="var(--muted)">  行うか（契約の論点）</text>
  <text x="910" y="574" font-size="9" fill="var(--muted)">・指標定義を誰が持つか（Q-06）</text>
  <text x="910" y="591" font-size="9" fill="var(--muted)">・画像・動画を分析に</text>
  <text x="910" y="608" font-size="9" fill="var(--muted)">  含めるか</text>
  <line x1="236" y1="150" x2="280" y2="150" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="432" y1="128" x2="450" y2="122" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="432" y1="172" x2="450" y2="178" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="616" y1="122" x2="746" y2="130" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <text x="681.0" y="120.0" text-anchor="middle" font-size="8.5" fill="var(--muted)">採番・照会</text>
  <line x1="616" y1="178" x2="626" y2="178" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="732" y1="178" x2="748" y2="172" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="236" y1="493" x2="280" y2="400" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="236" y1="259" x2="280" y2="259" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="532" y1="259" x2="558" y2="259" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M800,220 V300 H736" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="852" y1="130" x2="894" y2="122" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="1011" y1="144" x2="1011" y2="156" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="1011" y1="202" x2="1011" y2="216" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="1011" y1="268" x2="1011" y2="282" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <line x1="1011" y1="326" x2="1011" y2="340" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M732,259 H866 V428 H894" fill="none" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <text x="20" y="710" font-size="10.5" font-weight="700" fill="var(--text)">凡例</text>
  <rect x="64" y="700" width="13" height="13" rx="4" fill="var(--accent2)"/>
  <text x="84" y="710" font-size="10" fill="var(--muted)">業務モジュール（正本）</text>
  <rect x="260" y="700" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="280" y="710" font-size="10" fill="var(--muted)">連携・ハブ</text>
  <rect x="456" y="700" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="476" y="710" font-size="10" fill="var(--muted)">分析</text>
  <rect x="652" y="700" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="672" y="710" font-size="10" fill="var(--muted)">未決（破線）</text>
  <text x="20" y="730" font-size="9.5" fill="var(--muted)">矢印の色は発信元のゾーン色。既存バッジ＝すでに動いているアプリ（ブラッシュアップ対象）。製品名を入れていないのは、インフラ（Q-20）が決まっていないため</text>
</svg>

<!-- /diagram:a-01 -->

### 1.5.1 この構成の核 — 「正本をどこに置くか」

| 問い | 答えるのは | 理由 |
|---|---|---|
| この得意先は全社でどの法人か | **データハブ** | コード体系が各モジュールで違うため、対応表が要る |
| この受注を変更できるか | **販売管理** | 業務ルールを持つのは各モジュール |
| この売上は仕訳計上済みか | **会計** | 計上の確定は会計の責務 |

**共通マスタの正本はハブ、業務トランザクションの正本は各モジュール**です。
ハブは「確定した結果」のうち部門をまたいで要るものだけを集め、共通 ID で結びます。

<details>
<summary>詳細: ゴールデンマスタを「項目単位」で割り当てる</summary>

「得意先マスタはどのシステムが持つか」では粗すぎます。**項目ごとに決定権を割り当てる**と設計できます。

| データ | 確定する側 | ハブが保持・配信するもの |
|---|---|---|
| 取引先 | 営業・購買が申請 → マスタ管理が承認 | 全社取引先 ID、正式名称、法人番号、各モジュールのコード対応 |
| 商品・品目 | 採番はマスタ管理、製造仕様は生産管理 | 全社品目 ID、標準名称、基準単位、販売単位との換算 |
| 組織・従業員 | 所属・異動は人事、原価センタは会計 | 組織 ID、従業員 ID、**適用期間**、原価センタ対応 |
| 受注・出荷 | 販売管理 | 受注明細 ID、出荷明細 ID、数量、確定・取消の履歴 |
| 製造・在庫 | 生産管理が実績、在庫は入出庫側 | 製造指図 ID、完了数量、入出庫伝票 ID |
| 仕訳・会計期間 | 会計 | 仕訳 ID、計上日、金額、元伝票対応、計上ステータス |

**同一法人でも請求先・納入先・支払先は別に識別します。** 法人 ID ひとつにまとめると、
名寄せはできても請求や配送が正しく処理できなくなります。

</details>

### 1.5.2 連携のしかた

**各モジュールはハブのテーブルを直接更新しません。** 公開 API とイベントだけを経由します。
これを崩すと、モジュールを差し替えたときに連携が全部壊れます。

| 経路 | 使う場面 |
|---|---|
| 同期 API | 採番、マスタ照会、権限確認 |
| 非同期イベント | 確定した業務イベント（受注確定・出荷確定・仕訳計上） |
| ファイル | 標準 API を持たない相手。件数・合計の照合を必ず入れる |

<details>
<summary>詳細: 伝票は「明細どうし」を結ぶ（分納があるため）</summary>

受注 100 個を 60 個と 40 個に分納し、出荷基準で売上計上する場合を考えます。

| 順 | 起きること | ハブで追えること |
|---|---|---|
| ① | 販売管理が受注明細 SO-100/1（100 個）を確定 | 受注明細を識別できる |
| ② | 出荷明細 SH-201/1（60 個）を確定 | 受注 100 / 出荷済 60 / 未出荷 40 |
| ③ | 会計が計上し、仕訳 ID を返す | SH-201/1 から仕訳まで辿れる |
| ④ | 残り 40 を SH-202/1 で確定 | 出荷ごとの計上状況を個別に追える |

**受注ヘッダに仕訳 ID を 1 つ持たせる設計では、分納も合算計上も表現できません。**
「元の伝票種別・明細 ID」「先の伝票種別・明細 ID」「関係種別」を**行として**持ちます。

</details>

<details>
<summary>詳細: 本番で先に決める 3 点</summary>

| # | 決めること | 中身 |
|---|---|---|
| 1 | **ハブが止まったとき何を続けるか** | 各モジュールに承認済みマスタのローカルコピーを持たせ、既存取引先の受注は継続可能にする。新規採番は復旧待ち。画面に最終反映時刻を出す |
| 2 | **再送しても二重計上しない** | 業務更新と送信イベントを**同じトランザクション**で保存する（Transactional Outbox）。受信側はイベント ID で重複排除。会計へは一意の外部参照番号を渡し、タイムアウト時はその番号で結果照会してから再送 |
| 3 | **現在値と取引当時の値を分ける** | 社名が変わっても過去の請求書は当時の宛名が要る。ハブは変更履歴と適用日を持ち、各モジュールは確定時の値を保存する |

2 を外すと、タイムアウトのたびに二重計上の調査が発生します。**後から入れるのは困難です。**

</details>

### 1.5.4 データベース構成（提案）

`data-architect` の検討結果です。**全体方針は「分析以外は PostgreSQL 1 系統に寄せる」**。

| 用途 | 第一候補 | 理由 |
|---|---|---|
| 基幹（販売・生産・会計） | **Aurora PostgreSQL** | 締め期間のロックを**DB 側にも置ける**（CONSTRAINT TRIGGER / `REVOKE UPDATE,DELETE` / `numeric` / RLS / EXCLUDE 制約）。MySQL は RLS と範囲型が無く落選 |
| マスタ管理ハブ | **同一クラスタ内の `hub` スキーマ** | 伝票登録と**同一トランザクション**でマスタ整合を検査できる。MDM 製品は単価に乗らない |
| 在庫（高頻度更新・引当） | **同じ PostgreSQL。ただし設計を変える** | 残高 UPDATE をやめ「**在庫移動の追記台帳 + 残高集約**」に。競合は製品でなく設計で消す |
| 分析 / DWH | **S3 + Iceberg（Bronze/Silver）+ Redshift Serverless（Gold）** | OSS 仕様で「データを引き取れる」と説明できる。監査が 1 クラウドに収まる |
| 検索・全文 | **PostgreSQL 内製**（`tsvector` + GIN / `pg_trgm`） | OpenSearch は必要になってから |
| キュー | **PostgreSQL のジョブテーブル** + `FOR UPDATE SKIP LOCKED` | テナント別の公平性制御は SQS の標準機能では表現しにくい |
| キャッシュ | **まず入れない** | 入れると「キャッシュとマスタ履歴の時点がずれる」事故を抱える |

> **製品を足す前に、設計で殴る。** @8,000 円/月では**運用対象の数がそのまま粗利を削る**ためです。
> ただし**分析だけは最初から外します**。会計は追記専用かつ法令で消せないので単調増加し、
> **後から剥がすのが最も高くつく**からです。

<details>
<summary>詳細: ハブからの配信方式は段階的に外す</summary>

**「読みは共有スキーマ、書きは API」から始めます。**

| 段階 | 方式 | いつ |
|---|---|---|
| 1 | 書き込みは hub サービス経由 ／ 読み取りは各アプリが `hub` スキーマを**読み取り専用ロール**で直接参照 | 〜1 月 |
| 2 | **PostgreSQL 論理レプリケーション**で射影 | 別クラスタに分かれたら |
| 3 | Outbox + EventBridge | 非 PostgreSQL のモジュールが出たら |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| 各アプリが hub に直接書く | 所有権が消えて、ハブでなくなる |
| 全部を同期 API | 明細入力で N+1、かつ単一障害点になる |
| Debezium + マネージド Kafka | **運用コストが @8,000 円/月に乗らない**（Q-34） |

**配信遅延が会計を壊さないための押さえ**: 伝票の税率・科目・宛名は確定時にスナップショットで焼き込む。
加えて、hub の版ラグ = 0 を**月次締めのゲート条件**にする。

</details>

<details>
<summary>詳細: Vercel にはデータウェアハウスが無い</summary>

Vercel を選ぶと DWH は必ず外部になり、**データの所在が 2 箇所に割れます**。

問題は性能ではなく、**監査証跡が 2 系統になること**です。会計を扱う以上、
分離の単位（データ / 処理 / ファイル / ログ / バックアップ / 鍵）を 2 クラウドに割ると、
「誰が何をしたか」を 1 本で説明できなくなります。

→ **データ層は AWS 一本を推奨**（Q-20 の判断材料）。

</details>

### 1.5.5 先に動かすべきこと

| # | やること | なぜ |
|---|---|---|
| 1 | **既存 DB の 6 項目を調べる**（Q-29 / Q-30） | `tenant_id` の有無 / 金額列に浮動小数を使っていないか / マスタに有効期間列があるか / 伝票を UPDATE・DELETE しているか / 制約の有無 / テーブル数とデータ量。**接続できれば数時間**。これなしに移行工数は 1 桁の精度でも出ない |
| 2 | **Q-15 の数字を確定させる** | テナント数とライセンス数は、パーティション設計とコスト試算の**入力**でもある |

---

### 1.5.6 レイヤー定義（7 層 + 入口バー + 横断 3 帯）

`system-architect` の提案です。上の図は 3 ゾーンで描いていますが、**設計上の層としては 7 層**になります。

| 層 | 置くもの | 技術の当て先 |
|---|---|---|
| L1 | 利用者接点（チャネル） | Vercel を使うならここだけが素直 |
| **L2** | **拡張・自動化（ノーコード / AI）** | **本体の外側**に置く |
| **＝** | **API ゲートウェイ（同期の単一入口）** | 層ではなく**層間のバー** |
| L3 | 業務アプリケーション［既存 ｜ 新規］ | **Python / Java はここだけ** |
| L4 | 統合（イベント / 仕訳 / マスタ配信 / 取込） | 契約は**言語非依存**（HTTP/JSON + イベントスキーマ） |
| L5 | 共通データ基盤（データハブ） | PostgreSQL |
| L6 | 分析・活用 | DWH（未決 Q-32） |
| L7 | 実行基盤 | AWS / Vercel（未決 Q-20） |

横断帯: **A 認証・認可・テナント** / **B 監査・記録・法令対応** / **C 運用（ジョブ・監視・課金・リリース）**

<details>
<summary>詳細: なぜこの切り方なのか（捨てた案つき）</summary>

| 判断 | 理由 |
|---|---|
| **拡張・自動化を L3 の内側に置かない** | 内側だと「全データ保有 ⇔ 個社アドオン」の衝突が**コードの中で起きる** |
| **分析をデータ層から分離する** | データ層の一部にすると、**指標定義を誰が持つか（Q-06）が図から消える** |
| **API ゲートウェイを層にしない** | L1 からも L2 からも通る単一入口にしないと、**認証・監査・課金計測を取りこぼす** |
| **横断を層にしない** | テナント分離は「L1 で識別 → 入口バーで確定 → **L5 で RLS 強制**」の 3 点が揃って成立する。1 層に押し込むと実装点の抜けに気づけない |

**言語は Python 統一が第一候補**です（既存販売管理と同じで人が行き来できる）。
Java 統一は既存と別言語になり担当が分断されるため捨てます。混在は境界 1 本に限る場合のみ。
ただし**社内のスキル分布は未確認**です。

</details>

### 1.5.7 既存アプリをどう組み込むか — 推奨は B2

| 観点 | A 作り直し | **B2 統合層で包む** | C そのまま連携 |
|---|---|---|---|
| マスタの一意性 | 保証 | **ハブが真。アプリは読む側へ** | **二重のまま** |
| 「全データ保有」 | 成立 | 成立 | **実質不成立** |
| D-07「ブラッシュアップ」との整合 | **食い違う** | 整合 | 整合 |
| Q-29 未決下で進めるか | **As-Is 分析が先に立ち締切と衝突** | 方針だけで概要設計へ進める | 進める |
| 本体更新の自由度 | 高 | 中 | **低** |

**B2 = ファサードを立て、マスタの所有権を先にハブへ移し、取引は CDC で寄せたうえで機能単位に順次ハブ側へ移す。**

<details>
<summary>詳細: 所有権の割り当てと、捨てた案の理由</summary>

**データの真の持ち主**

| データ | 真の持ち主 | 他のモジュール |
|---|---|---|
| 取引先・商品・組織・従業員・勘定科目・税区分 | **ハブ** | 読むだけ。更新はハブ API 経由 |
| 受注・出荷・請求／製造指示・原価 | 発生元モジュール | 正規化コピーをハブへ。仕訳はハブ経由で会計へ |
| 仕訳・総勘定元帳 | **会計** | ハブは参照のみ |
| 拡張データ（顧客が足した項目） | **ハブの拡張格納域** | **アプリ本体のテーブルに入れない** |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| A 作り直し | **D-07「ブラッシュアップ」と正面から食い違う。** Q-29 未決で As-Is 工数が出ず、1 月に対してリスクが取れない |
| B1（CDC を恒久構成に） | ハブとアプリ双方がデータを持ち続け、**「どちらが真か」が曖昧なまま固定**される |
| C そのまま連携 | 統合の 3 要素のうち **①マスタ共有と③参照整合が満たせない**。取引先が販売と会計で別物のまま残り、中核主張が崩れる |

</details>

### 1.5.8 連携で守る 5 つの規則

| # | 規則 | 破るとどうなる |
|---|---|---|
| **1** | **仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路のみ** | 同期 API で会計に直接書かせると、**二重仕訳と締め競合が同時に起きる** |
| 2 | マスタはハブが真。アプリ側で更新させない | 所有権が消えてハブでなくなる |
| **3** | **マスタ参照 API は基準日を必須引数にする** | 「今の所属を取る」API は**必ず誤用され**、履歴が崩れる |
| 4 | CDC は移行期限定。恒久化するなら「ハブは真ではない」と明記する | どちらが真か分からなくなる |
| 5 | 同じデータに 2 本の経路を作らない | 片方の障害が**検出されなくなる** |

### 1.5.9 顧客改修機構はどこに置くか

**L2（本体の外側・入口バーの手前）＋ L5 の拡張データ格納域。**

| # | 原則 | 破ると |
|---|---|---|
| 1 | **メタデータ駆動**（定義はデータ。コード生成して本体に混ぜない） | 本体更新で顧客の生成物が壊れ、個社保守が無限化する（Q-17） |
| 2 | **拡張データは専用格納域。本体テーブルの列を増やさない** | スキーマが顧客ごとに分裂し、横断分析が不可能になる |
| 3 | **本体 → 拡張は一方向依存** | 本体のリファクタが拡張に引っかかる |
| 4 | **実行は分離**（サンドボックス・タイムアウト・テナント別クォータ） | 1 社の重い拡張が他テナントの締めを待たせる |

> Q-01 の線引きで推奨されたのは **「既定の拡張枠まで」**（分析可能な範囲）。
> 任意項目・任意テーブルの追加は「申請・審査つき例外」とする案ですが、
> **これは売り文句のどちらを優先するかという経営判断**で、アーキだけでは決められません。

### 1.5.10 クラウド配置 — AWS 一本化を推奨

`cloud-engineer` の結論です。

| | 推奨 |
|---|---|
| 配置 | **AWS 一本化。** Vercel は画面層の高速反復が明確に必要になった時点で再検討 |
| テナント分離 | **インフラ層（RLS）で強制し、アプリ層はそれに乗る。** ベースはプール方式 |
| 最初の一歩 | **「RLS によるテナント分離 PoC」。インフラ選択より先に検証する価値がある** |

理由は 3 つです。①会計・監査証跡を持つ基幹は、法令対応機能（WORM・RLS・CloudTrail）が
ネイティブで揃う側に置くべき。Vercel 単独では DB・WORM ストレージ・テナント別ジョブ分離の
いずれも満たせず、**AWS 相当を外付けすることになって併用の利点が消える**。
②本リポジトリに **Vercel の標準が 0 件**で、1 月のスケジュールへの影響が大きい。
③Python / Java はいずれも AWS との親和性が高い。

> **@8,000 円/月で成立するかは未試算です。** 言えるのは構造だけで、
> AWS は固定費を 18 万ライセンスで希釈できる可能性がある一方、
> Vercel の使用量課金はトラフィック増で跳ねやすい、という理解にとどまります（**出典未確認**）。

<details>
<summary>詳細: バックアップ・復元で「できないこと」</summary>

プール方式を選ぶと、**構造的にできないことがあります**。

| 要求 | 答え |
|---|---|
| インフラ障害からの復旧 | PITR 等。**復元単位は全テナント。1 社だけの切り出し復元はできない** |
| 1 テナントの入力ミスを戻したい | **インフラの復元では対応しない。** 会計は追記専用なので、**アプリ機能として「訂正」を用意**する（戻すのではなく訂正を追記する運用に倒す） |
| 1 テナントの過去状態を見たい | `tenant_id` でフィルタした論理エクスポート（**本番への書き戻しではない**） |

**「顧客 A だけ昨日の状態に戻す」には、インフラのバックアップ機能だけでは応えられません。**
これは契約・SLA に関わるので、**関係者に先に明示しておく必要があります**（Q-36）。

</details>

<details>
<summary>詳細: 段階的に始める順序</summary>

| 段階 | 構成 | 検証すること |
|---|---|---|
| **1 最小（PoC）** | 単一 AWS アカウント / RDS PostgreSQL（Single-AZ）/ ECS Fargate 1 サービス / S3 1 本 | **RLS が実際に機能するか。Q-03 の判断材料にする** |
| 2 検証 | Multi-AZ / 環境分離（dev・staging アカウント）/ S3 Object Lock / CloudTrail | 電帳法・インボイス対応を**機能として**満たせるか |
| 3 本番 | 本番アカウント / WAF / テナント別ジョブキュー分離 / 監視強化 | 830 社・18 万ライセンス規模への移行 |

</details>

---

### 1.5.3 未決と、この図のどこに効くか

| 未決 | 図のどこ | 決まらないと |
|---|---|---|
| Q-20 インフラ（AWS / Vercel） | 中央下の破線 | **他のほぼ全部が決まらない** |
| Q-03 テナント分離 | 横断の「テナント分離」 | DB 構成とバックアップ単位が決まらない |
| Q-02 全データ保有の持ち方 | ハブの PostgreSQL | スキーマ設計が始まらない |
| Q-32 DWH | 分析基盤の破線 | 分析側が組めない |
| Q-01 顧客改修の線引き | 左下の破線 | データモデルを固定できない |
| Q-29 / Q-30 既存アプリ | 左の「既存」バッジ | 統合か連携かでアダプタの重さが変わる |

---

## 2. 進め方

### 2.1 フェーズとゲート

| # | フェーズ | 主な成果物 | 抜けるための条件（ゲート） |
|---|---|---|---|
| 0 | 立ち上げ | リポジトリ初期構成、ルール、体制 | 標準資産が配置され、AI が規約どおりに動くことを 1 件で確認 |
| 1 | 要件定義 | 要件定義書、外部 IF 一覧、未決台帳 | **スコープの対象外が書かれている** |
| 2 | 概要設計 | アーキ方針、データモデル、方式 | 未検証事項が列挙されている |
| 3 | 詳細設計 | 詳細設計書、IF 定義 | 受入条件が書けている |
| 4 | 実装 | コード、テスト | CI 緑 + 受入条件の証拠 |
| 5 | リリース | デプロイ、手順 | ロールバック手順が実在する |
| 6 | 運用 | 監視、ポストモーテム | — |

> **ゲート条件を「できていること」ではなく「書かれていること」で定義しています。** 曖昧な完了宣言を止めるためです（§6）。

### 2.2 スコープの扱い

**対象を書くだけでは足りず、対象外を明記します。** 本件のように案件が未確定で製品構想が大きい場合、境界を書かないと要件は際限なく広がります。

---

## 3. 意思決定と未決管理

### 3.1 未決事項は隠さず台帳にする

未決事項は [未決事項台帳](open-questions.md) に一元管理し、**HTML で公開**します。

| 列 | 意味 |
|---|---|
| ID | 追跡用 |
| 問い | **疑問形で書く**（「〜の検討」ではなく「〜をどうするか」） |
| なぜ要るか | これが決まらないと何が止まるか |
| 決める人 | 空欄にしない |
| 期限 | 空欄にしない |
| 状態 | 未決 / 決定 / 保留（理由つき） |

### 3.2 決まったことは決定記録に残す

決定は台帳から消さず、**決定日・決定者・理由**とともに残します。理由が無いと同じ議論を繰り返すためです。

### 3.3 未決のまま次工程へ進んでよい

**未決がはみ出すことは許容します。** ただし次の 2 つを満たすこと。

1. 台帳に載っていること
2. その未決が**どの成果物の前提になっているか**が分かること

載っていない未決は、「決まった」ものとして扱われます。

---

## 4. ドキュメント運用

### 4.1 原本は Markdown、Git 管理

| 形式 | 役割 |
|---|---|
| **Markdown** | **原本**。Git で差分管理 |
| HTML | 読む用。MD から自動生成。GitHub Pages |
| MS365 | 承認・社外提示用。MD から書き出す |

**手で二重管理しないこと。** MS365 側を直接編集すると原本が 2 つになり、必ず食い違います。

### 4.2 使い分け

| 文書 | 形式 | 理由 |
|---|---|---|
| 技術文書・標準・台帳 | HTML | 更新が頻繁。差分が要る |
| 要件定義書 | MD 原本 → Word | 承認が要る |
| 企画・投資判断資料 | MD 原本 → PowerPoint | 社内提示 |
| 一覧・集計 | MD/YAML 原本 → Excel | 既に `/company-sheet` がある |

> **Word / PowerPoint の生成は未整備です。** 現状 Office 系は Excel（xlsx）のみで、実績も 1 本です。**Q-10 / Q-11 として台帳に載せました。**

### 4.3 文書の鮮度

**更新されない文書は害になります。** 「いつ時点の情報か」を全文書の冒頭に置き、古いものは古いと分かるようにします。

---

## 5. GitHub 運用

### 5.1 原則

- 操作は **`gh` コマンド**で行う（画面操作は再現性が無く、AI も実行できない）
- ファイル生成を伴う作業は**ブランチ + PR**
- ブランチ名・コミットメッセージは規約に従う（AI が守れる形で書く）
- Issue / Projects でタスクを可視化する

### 5.2 PR に必ず書くこと

| 項目 | 理由 |
|---|---|
| 何を変えたか | — |
| **何を確認していないか** | §6 |
| レビュー結果（機械 / 構造 / 内容） | 判断の根拠 |
| 関連 Issue | 追跡 |

### 5.3 自動マージの条件

レビューを通さずに自動マージしないこと。**ただし「レビュー通過 = 実用可」ではありません**（§6）。

---

## 6. レビューと完了判定

### 6.1 完了は主張ではなく証拠で判定する

> AI の「終わりました」は事実ではなく、ただの主張である。

**実測（2026-08-16）**: 本リポジトリの `status: completed` のタスク記録 **237 件のうち、未検証事項を書いていたのは 18 件（7.6%）**。**92.4% が、確認していないことを書かないまま「完了」と記録していました。**

対策として、完了報告に次を必須とします。

| 必須項目 | 内容 |
|---|---|
| 証拠 | テスト結果、実行ログ、生成物のパス |
| **未検証事項** | 確認していないことを**独立した項目として**書く |
| 既知の制約 | 動くが使えない条件 |

**「未検証事項: なし」と書く場合は、なぜ無いと言えるかを書くこと。**

### 6.2 不確実さを分量で埋めない

自信のない箇所ほど説明が長くなる傾向があります。**丁寧な説明は検証の証ではありません。** 確認していないことは、説明を足すのではなく一行で申告します。

### 6.3 人が見るべき変更

**全部を人が見るのは不可能で、全部を AI に任せるのも危険です。** 線引きを定義します。

| 必ず人が見る | 理由 |
|---|---|
| ルール・規約・エージェント定義の変更 | **AI の挙動そのものが変わる** |
| 権限・認証・秘密情報に関わる変更 | 取り返しがつかない |
| データモデル・マイグレーション | 後から戻せない |
| 外部に出る変更（公開・送信・課金） | 影響が外部に及ぶ |

> **実測（2026-08-09）**: 統制系（hooks / rules / CLAUDE.md / skills）を含む PR が 60 件中 10 件（16.7%）あり、**そのすべてが機械レビューも人間レビューも通っていませんでした**。AI が自分を縛るルールを自分で書き換えている状態です。

---

## 7. 進捗の可視化

| 単位 | 方法 | 頻度 |
|---|---|---|
| 日 | 作業記録（タスクログ） | 都度 |
| 週 | 進捗・決定事項・未決の更新を HTML 配信 | 週次 |
| フェーズ | ゲート判定 | フェーズ末 |

**週次配信には「今週決まったこと」と「今週も決まらなかったこと」を両方載せること。** 後者が溜まっているときほど、進んでいるように見えて止まっています。

---

## 8. コスト管理

| 対象 | 考え方 |
|---|---|
| AI 実行コスト | 並列実行は便利だが消費が大きい。既定は単体、並列は明示指定時 |
| クラウド | AWS / Vercel の選択基準は[インプリメント設計](system-implementation-design.md) §6 |
| 人のコスト | **レビュー待ちが最大のコスト**。判断の期限を台帳に入れる |

---

## 9. 標準化資産の管理

AI 駆動開発では、Skill・Subagent・ルール・Memory 自体が**成果物であり資産**です。

| 資産 | 管理 |
|---|---|
| Skill / Subagent | Git。真ソースとランタイムの同期を定期確認 |
| ルール | Git。変更は人のレビュー必須（§6.3） |
| Memory | 事実のみ。古くなったら消す |
| Plugin | 版を付けて配布 |

> **実測（2026-12-07）**: 本リポジトリは真ソース（`plugins/`）とランタイム（`.claude/skills/`）が **3 件ずれて**います。**「同期する」と規約に書いてあるのに守られていません。** 手動コピーに頼る設計自体を見直す必要があります（Q-07）。

詳細は[システムインプリメント設計](system-implementation-design.md)。

---

## 10. このガイドで確認していないこと

1. **社内の既存 PJ 運営ルール・標準を確認していない**。本ガイドと衝突する可能性がある
2. 実際の**体制（人員・役割・決裁者）を聞いていない**。§1 は一般論に留まる
3. MS365 の運用環境（SharePoint / Teams / 承認フロー）を**確認していない**
4. §6.1・§6.3 の実測値は**本リポジトリのもの**で、GrowthNow 開発には別途計測が要る
5. 工数・コストの実績値を**持っていない**。§8 は方針のみ
6. 本ガイドは**運用して検証していない**。v0.1 素案

---

## 関連

- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [要件定義で必要な成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
