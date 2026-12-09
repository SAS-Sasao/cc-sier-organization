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
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 39 / 決定 9</text>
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

<svg viewBox="0 0 1180 790" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。左に業務モジュール、中央に業務連携・データハブ、右に将来の分析基盤。形はアプリ・データベース・ストレージ・IF・イベント・処理の種別を表す。共通マスタの正本はハブ、業務トランザクションの正本は各モジュール。" style="width:100%;height:auto;min-width:min(100%,991px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="20" y="42" font-size="10" fill="var(--warn)">橙の破線＝まだ決まっていない要素。形は種別を表す（下の凡例）</text>
  <rect x="20" y="56" width="240" height="560" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.6" opacity=".95"/>
  <rect x="20" y="56" width="240" height="34" rx="14" fill="var(--accent2)" opacity="1"/>
  <rect x="20" y="76" width="240" height="14" fill="var(--accent2)" opacity="1"/>
  <text x="34" y="79" font-size="13.5" font-weight="700" fill="#fff">業務モジュール</text>
  <text x="246" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">正本はここ</text>
  <rect x="276" y="56" width="594" height="620" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.6" opacity=".95"/>
  <rect x="276" y="56" width="594" height="34" rx="14" fill="var(--accent)" opacity="1"/>
  <rect x="276" y="76" width="594" height="14" fill="var(--accent)" opacity="1"/>
  <text x="290" y="79" font-size="13.5" font-weight="700" fill="#fff">業務連携・データハブ</text>
  <text x="856" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">共通マスタの正本</text>
  <rect x="886" y="56" width="274" height="620" rx="14" fill="color-mix(in srgb,var(--ok) 6%,var(--bg3))" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="8 6" opacity=".55"/>
  <rect x="886" y="56" width="274" height="34" rx="14" fill="var(--ok)" opacity=".7"/>
  <rect x="886" y="76" width="274" height="14" fill="var(--ok)" opacity=".7"/>
  <text x="900" y="79" font-size="13.5" font-weight="700" fill="#fff">分析基盤</text>
  <text x="1146" y="78" text-anchor="end" font-size="10" fill="#fff" opacity=".9">将来的には</text>
  <text x="34" y="96" font-size="10" font-weight="700" fill="var(--accent2)">ERP</text>
  <path d="M44,104 H236 A10,10 0 0 1 246,114 V144 A10,10 0 0 1 236,154 H44 A10,10 0 0 1 34,144 V114 A10,10 0 0 1 44,104 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,118 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="111.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="111.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="140.0" y="150" text-anchor="middle" font-size="9" fill="var(--muted)">Python / PostgreSQL</text>
  <rect x="196" y="107" width="44" height="14" rx="7" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="218.0" y="117.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M44,162 H236 A10,10 0 0 1 246,172 V202 A10,10 0 0 1 236,212 H44 A10,10 0 0 1 34,202 V172 A10,10 0 0 1 44,162 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,176 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="169.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="169.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="194" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="140.0" y="208" text-anchor="middle" font-size="9" fill="var(--muted)">製造指図・実績・原価</text>
  <rect x="208" y="165" width="32" height="14" rx="7" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="224.0" y="175.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M44,220 H236 A10,10 0 0 1 246,230 V260 A10,10 0 0 1 236,270 H44 A10,10 0 0 1 34,260 V230 A10,10 0 0 1 44,220 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,234 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="227.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="227.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="252" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="140.0" y="266" text-anchor="middle" font-size="9" fill="var(--muted)">店舗の売上・在庫</text>
  <text x="34" y="296" font-size="10" font-weight="700" fill="var(--ok)">HCM</text>
  <path d="M44,304 H236 A10,10 0 0 1 246,314 V356 A10,10 0 0 1 236,366 H44 A10,10 0 0 1 34,356 V314 A10,10 0 0 1 44,304 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M34,318 H246" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="311.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="54" cy="311.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="140.0" y="335" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="140.0" y="349" text-anchor="middle" font-size="9" fill="var(--muted)">人事・労務・評価・給与</text>
  <text x="140.0" y="363" text-anchor="middle" font-size="9" fill="var(--muted)">タレントマネジメント</text>
  <rect x="186" y="307" width="54" height="14" rx="7" fill="color-mix(in srgb,var(--ok) 20%,var(--bg2))" stroke="var(--ok)" stroke-width="1"/>
  <text x="213.0" y="317.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <text x="34" y="388" font-size="10" font-weight="700" fill="var(--warn)">位置づけ未確認（Q-39）</text>
  <path d="M44,396 H236 A10,10 0 0 1 246,406 V432 A10,10 0 0 1 236,442 H44 A10,10 0 0 1 34,432 V406 A10,10 0 0 1 44,396 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M34,410 H246" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="403.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="54" cy="403.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="140.0" y="426" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計 / 経費 / 明細発行</text>
  <text x="140.0" y="440" text-anchor="middle" font-size="9" fill="var(--muted)">どちらの群かが未確認</text>
  <path d="M44,460 H236 A10,10 0 0 1 246,470 V496 A10,10 0 0 1 236,506 H44 A10,10 0 0 1 34,496 V470 A10,10 0 0 1 44,460 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M34,474 H246" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="45" cy="467.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="54" cy="467.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="140.0" y="490" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">業務ポータル</text>
  <text x="140.0" y="504" text-anchor="middle" font-size="9" fill="var(--muted)">利用者の入口</text>
  <rect x="34" y="518" width="212" height="52" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="140.0" y="541" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">顧客改修機構</text>
  <text x="140.0" y="555" text-anchor="middle" font-size="9" fill="var(--muted)">ノーコード / AI</text>
  <rect x="292" y="100" width="148" height="86" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="366.0" y="133" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">アダプタ群</text>
  <text x="366.0" y="147" text-anchor="middle" font-size="9" fill="var(--muted)">Python / Java</text>
  <text x="366.0" y="161" text-anchor="middle" font-size="9" fill="var(--muted)">API・イベント・ファイル変換</text>
  <path d="M473,96 H617 L630,119.0 L617,142 H473 L460,119.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="545.0" y="116" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ API</text>
  <text x="545.0" y="130" text-anchor="middle" font-size="9" fill="var(--muted)">採番・承認・照会</text>
  <rect x="468" y="154" width="140" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.1" opacity=".55"/><rect x="464" y="158" width="140" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.1" opacity=".55"/><rect x="460" y="162" width="140" height="46" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="534.0" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">イベント配信</text>
  <text x="534.0" y="196" text-anchor="middle" font-size="9" fill="var(--muted)">確定した業務イベント</text>
  <rect x="636" y="162" width="90" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="681.0" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="681.0" y="196" text-anchor="middle" font-size="9" fill="var(--muted)">伝票関連付け</text>
  <path d="M754,95 a56.0,11 0 0 1 112,0 v118 a56.0,11 0 0 1 -112,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="810.0" cy="95" rx="56.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="810.0" y="143" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">PostgreSQL（MDM）</text>
  <text x="810.0" y="157" text-anchor="middle" font-size="9" fill="var(--muted)">mdm 共通マスタ</text>
  <text x="810.0" y="171" text-anchor="middle" font-size="9" fill="var(--muted)">integration 連携履歴</text>
  <text x="810.0" y="185" text-anchor="middle" font-size="9" fill="var(--muted)">ods 横断照会</text>
  <path d="M305,240 H519 L532,263.0 L519,286 H305 L292,263.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="412.0" y="260" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">業務 API</text>
  <text x="412.0" y="274" text-anchor="middle" font-size="9" fill="var(--muted)">権限確認・署名付き URL</text>
  <path d="M556,239 a86.0,9 0 0 1 172,0 l-15.5,54 a70.5,7.6 0 0 1 -141.0,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="642.0" cy="239" rx="86.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="642.0" y="269" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">オブジェクトストレージ</text>
  <text x="642.0" y="283" text-anchor="middle" font-size="9" fill="var(--muted)">画像・動画の原本</text>
  <rect x="292" y="316" width="434" height="54" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="509.0" y="340" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション（ods スキーマ内）</text>
  <text x="509.0" y="354" text-anchor="middle" font-size="9" fill="var(--muted)">document_line / document_link で伝票明細どうしを結ぶ</text>
  <rect x="292" y="394" width="564" height="86" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="306" y="414" font-size="11" font-weight="700" fill="var(--text)">横断（全モジュール共通）</text>
  <rect x="306" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="369" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">認証・権限</text>
  <text x="369" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">SSO / ロール</text>
  <rect x="444" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="507" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">監査証跡</text>
  <text x="507" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">誰が何を</text>
  <rect x="582" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="645" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">テナント分離</text>
  <text x="645" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">方式は未決</text>
  <rect x="720" y="424" width="126" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="783" y="443" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ジョブ基盤</text>
  <text x="783" y="457" text-anchor="middle" font-size="8.5" fill="var(--muted)">締め・夜間</text>
  <rect x="292" y="494" width="564" height="54" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="306" y="515" font-size="11" font-weight="700" fill="var(--text)">インフラ: AWS 一本化を推奨（Q-20 は未決）</text>
  <text x="306" y="533" font-size="9.5" fill="var(--muted)">Vercel 単独では DB・WORM・テナント別ジョブ分離が満たせず、併用の利点が消える</text>
  <rect x="292" y="562" width="564" height="100" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="306" y="582" font-size="11" font-weight="700" fill="var(--text)">この構成の要点</text>
  <text x="306" y="600" font-size="9.5" fill="var(--muted)">・各モジュールはハブのテーブルを直接更新しない。公開 API とイベント経由でのみ連携する</text>
  <text x="306" y="617" font-size="9.5" fill="var(--muted)">・共通マスタの正本はハブ。業務トランザクションの正本は各モジュール</text>
  <text x="306" y="634" font-size="9.5" fill="var(--muted)">・仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路のみ</text>
  <text x="306" y="651" font-size="9.5" fill="var(--muted)">・マスタ参照 API は基準日を必須引数にする（履歴が崩れるため）</text>
  <rect x="900" y="100" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="119" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">差分抽出</text>
  <text x="1023.0" y="133" text-anchor="middle" font-size="9" fill="var(--muted)">業務データを分析側へ</text>
  <path d="M900,165 a123.0,9 0 0 1 246,0 l-22.1,56 a100.9,7.6 0 0 1 -201.7,0 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1023.0" cy="165" rx="123.0" ry="9" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="196" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">分析用ストレージ</text>
  <text x="1023.0" y="210" text-anchor="middle" font-size="9" fill="var(--muted)">列指向 / パーティション</text>
  <path d="M900,255 a123.0,11 0 0 1 246,0 v50 a123.0,11 0 0 1 -246,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1023.0" cy="255" rx="123.0" ry="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">DWH・クエリ基盤</text>
  <text x="1023.0" y="297" text-anchor="middle" font-size="9" fill="var(--muted)">候補は未決（Q-32）</text>
  <rect x="900" y="330" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="349" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">メタデータカタログ</text>
  <text x="1023.0" y="363" text-anchor="middle" font-size="9" fill="var(--muted)">テーブル定義</text>
  <path d="M910,388 H1136 A10,10 0 0 1 1146,398 V434 A10,10 0 0 1 1136,444 H910 A10,10 0 0 1 900,434 V398 A10,10 0 0 1 910,388 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M900,402 H1146" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="911" cy="395.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="920" cy="395.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="1023.0" y="423" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="1023.0" y="437" text-anchor="middle" font-size="9" fill="var(--muted)">「BI ツール不要」の実体</text>
  <rect x="900" y="458" width="246" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1023.0" y="477" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="1023.0" y="491" text-anchor="middle" font-size="9" fill="var(--muted)">OCR・文字起こし</text>
  <rect x="900" y="514" width="246" height="150" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-dasharray="6 5"/>
  <text x="914" y="534" font-size="10.5" font-weight="700" fill="var(--text)">作るかどうかから決める</text>
  <text x="914" y="554" font-size="9" fill="var(--muted)">・そもそも 1 月の対象に入れるか</text>
  <text x="914" y="570" font-size="9" fill="var(--muted)">・DWH をどれにするか（Q-32）</text>
  <text x="914" y="586" font-size="9" fill="var(--muted)">・更新はバッチか CDC か</text>
  <text x="914" y="602" font-size="9" fill="var(--muted)">・テナント横断の集計を行うか</text>
  <text x="914" y="618" font-size="9" fill="var(--muted)">  （契約の論点）</text>
  <text x="914" y="634" font-size="9" fill="var(--muted)">・指標定義を誰が持つか（Q-06）</text>
  <text x="914" y="650" font-size="9" fill="var(--muted)">・画像・動画を分析に含めるか</text>
  <line x1="246" y1="150" x2="290" y2="150" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="246" y1="330" x2="290" y2="190" stroke="var(--ok)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="440" y1="128" x2="458" y2="120" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="440" y1="172" x2="458" y2="180" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="630" y1="118" x2="752" y2="126" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="608" y1="185" x2="634" y2="185" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="726" y1="185" x2="752" y2="180" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="246" y1="481" x2="290" y2="430" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="246" y1="419" x2="290" y2="300" stroke="var(--accent2)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="532" y1="263" x2="554" y2="263" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M810,224 V306 H730" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="858" y1="130" x2="898" y2="122" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <path d="M728,266 H874 V480 H898" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <text x="20" y="728" font-size="10.5" font-weight="700" fill="var(--text)">形の意味</text>
  <path d="M96,714 H106 A10,10 0 0 1 116,724 V724 A10,10 0 0 1 106,734 H96 A10,10 0 0 1 86,724 V724 A10,10 0 0 1 96,714 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><path d="M86,728 H116" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="97" cy="721.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="106" cy="721.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="124" y="728" font-size="10" fill="var(--muted)">アプリ</text>
  <path d="M262,725 a15.0,11 0 0 1 30,0 v-2 a15.0,11 0 0 1 -30,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="277.0" cy="725" rx="15.0" ry="11" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="300" y="728" font-size="10" fill="var(--muted)">データベース</text>
  <path d="M438,723 a15.0,9 0 0 1 30,0 l-2.7,2 a12.3,7.6 0 0 1 -24.6,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="453.0" cy="723" rx="15.0" ry="9" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="476" y="728" font-size="10" fill="var(--muted)">ストレージ</text>
  <path d="M627,714 H631 L644,724.0 L631,734 H627 L614,724.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="652" y="728" font-size="10" fill="var(--muted)">IF・ゲートウェイ</text>
  <rect x="798" y="706" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="794" y="710" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="790" y="714" width="22" height="20" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="828" y="728" font-size="10" fill="var(--muted)">イベント・キュー</text>
  <rect x="966" y="714" width="30" height="20" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="1004" y="728" font-size="10" fill="var(--muted)">処理</text>
  <text x="20" y="756" font-size="10.5" font-weight="700" fill="var(--text)">色の意味</text>
  <rect x="86" y="746" width="13" height="13" rx="4" fill="var(--accent2)"/>
  <text x="105" y="756" font-size="10" fill="var(--muted)">業務モジュール（正本）</text>
  <rect x="316" y="746" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="335" y="756" font-size="10" fill="var(--muted)">連携・ハブ</text>
  <rect x="546" y="746" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="565" y="756" font-size="10" fill="var(--muted)">分析（将来）</text>
  <rect x="776" y="746" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="795" y="756" font-size="10" fill="var(--muted)">未決・PoC</text>
  <text x="20" y="776" font-size="9.5" fill="var(--muted)">矢印の色は発信元のゾーン色。バッジはモジュールの成熟度。<tspan fill="var(--warn)">連携機能はどのモジュールでも未実装</tspan></text>
</svg>

<!-- /diagram:a-01 -->

### 1.5.0 いま何がどこまでできているか

**【オーナー確認 2026-12-09】** 既存システムの状況が判明しました。

<!-- diagram:a-02 -->

<svg viewBox="0 0 960 558" role="img" aria-label="モジュールの成熟度と連携の状況。HCM はほぼ完成、販売管理はベータ、生産管理は PoC、残りは未確認または未着手。一方で他システムとの連携機能はどのモジュールでも未実装であり、残っている仕事の本体は連携層である。" style="width:100%;height:auto;min-width:min(100%,787px);max-width:960px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="28" font-size="14" font-weight="700" fill="var(--text)">モジュールの成熟度と、欠けている連携</text>
  <text x="24" y="48" font-size="10.5" fill="var(--muted)">オーナー確認（2026-12-09）。単体の作り込みは進んでいるが、<tspan font-weight="700" fill="var(--ng)">連携機能はどのモジュールでも未実装</tspan></text>
  <rect x="200" y="70" width="300" height="30" rx="8" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="350.0" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">単体機能</text>
  <rect x="528" y="70" width="300" height="30" rx="8" fill="color-mix(in srgb,var(--ng) 12%,transparent)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="678.0" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">他システムとの連携</text>
  <rect x="24" y="108" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="130" font-size="12" font-weight="700" fill="var(--text)">HCM・GW</text>
  <text x="32" y="146" font-size="8.5" fill="var(--muted)">人事・労務・評価・給与</text>
  <rect x="200" y="121" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="121" width="264" height="24" rx="12" fill="color-mix(in srgb,var(--ok) 26%,transparent)"/>
  <text x="350.0" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <rect x="528" y="121" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="180" font-size="12" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="32" y="196" font-size="8.5" fill="var(--muted)">Python / PostgreSQL</text>
  <rect x="200" y="171" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="171" width="180" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 26%,transparent)"/>
  <text x="350.0" y="187" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <rect x="528" y="171" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="187" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="208" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="230" font-size="12" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="32" y="246" font-size="8.5" fill="var(--muted)">PoC レベル</text>
  <rect x="200" y="221" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="200" y="221" width="90" height="24" rx="12" fill="color-mix(in srgb,var(--warn) 26%,transparent)"/>
  <text x="350.0" y="237" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">PoC</text>
  <rect x="528" y="221" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="237" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="280" font-size="12" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="32" y="296" font-size="8.5" fill="var(--muted)">既存の有無は未確認（Q-31）</text>
  <rect x="200" y="271" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="287" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="271" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="287" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="308" width="804" height="50" fill="color-mix(in srgb,var(--bg3) 55%,transparent)"/>
  <text x="32" y="330" font-size="12" font-weight="700" fill="var(--text)">会計</text>
  <text x="32" y="346" font-size="8.5" fill="var(--muted)">仕訳の正本になる</text>
  <rect x="200" y="321" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="337" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="321" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="337" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <text x="32" y="380" font-size="12" font-weight="700" fill="var(--text)">勤怠 / 経費 / 明細</text>
  <text x="32" y="396" font-size="8.5" fill="var(--muted)">未確認</text>
  <rect x="200" y="371" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="350.0" y="387" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="528" y="371" width="300" height="24" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="678.0" y="387" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">未実装</text>
  <rect x="24" y="422" width="912" height="62" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8" stroke-dasharray="7 5"/>
  <text x="42" y="446" font-size="12.5" font-weight="700" fill="var(--text)">残っている仕事の本体は「連携層」</text>
  <text x="42" y="465" font-size="10.5" fill="var(--muted)">右の列が 1 つも埋まっていない。共通マスタ・イベント配信・仕訳の受け渡しが無いため、モジュールが個別に完成しても「全データを保有」は成立しない</text>
  <text x="42" y="479" font-size="10" fill="var(--warn)">HCM がほぼ完成していながら連携だけ残っているのが、この構図を端的に示している</text>
  <text x="24" y="511" font-size="10.5" font-weight="700" fill="var(--text)">凡例</text>
  <rect x="80" y="500" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="99" y="511" font-size="10" fill="var(--muted)">ほぼ完成</text>
  <rect x="240" y="500" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="259" y="511" font-size="10" fill="var(--muted)">ベータ</text>
  <rect x="400" y="500" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="419" y="511" font-size="10" fill="var(--muted)">PoC</text>
  <rect x="560" y="500" width="13" height="13" rx="4" fill="var(--muted)"/>
  <text x="579" y="511" font-size="10" fill="var(--muted)">未確認 / 未着手</text>
  <rect x="720" y="500" width="13" height="13" rx="4" fill="var(--ng)"/>
  <text x="739" y="511" font-size="10" fill="var(--muted)">未実装</text>
</svg>

<!-- /diagram:a-02 -->

| 括り | モジュール | 単体機能 | 連携 |
|---|---|---|---|
| **HCM** | 人事・労務・評価・給与・タレマネ | **ほぼ完成** | **未実装** |
| **ERP** | 販売管理 | **ベータ版あり** | **未実装** |
| **ERP** | 生産管理 | **PoC レベル** | **未実装** |
| **ERP** | 店舗管理 | 未確認・未着手 | 未実装 |
| 未確認 | 会計 / 経費 / 明細発行 | 未確認（Q-39） | 未実装 |

**この表で見るべきは右の列です。** 1 つも埋まっていません。

> **HCM がほぼ完成していながら、連携だけが残っている。** これがこの案件の構図を
> 端的に示しています。モジュールを個別に完成させても、繋ぐ仕組みが無ければ
> **「全業務アプリ＋全データを保有」は成立しません。**

### 1.5.0.1 これが示すこと

| # | 読み取り |
|---|---|
| 1 | **残っている仕事の本体は連携層**（下図の中央ゾーン）。モジュールの作り込みではない |
| 2 | 1 月の要件定義・概要設計は、**連携層の設計に重心を置くべき** |
| 3 | HCM が先行しているので、**最初の連携は HCM ↔ 会計（人件費の仕訳）が現実的**。相手が無いと検証できない |
| 4 | 生産管理が PoC レベルなので、**ここだけ要件定義のやり方が違う**（As-Is が薄く、To-Be を書く比重が高い） |

> **「既存アプリのブラッシュアップ」という言葉の意味が、モジュールごとに違います。**
> HCM は仕上げ、販売管理は改良、生産管理は実質これから作る。
> 同じ扱いで工数を見積もると外します。

---

### 1.5.0.2 製品構成 — ERP / HCM / MDM

**【オーナー確認 2026-12-09】** GrowthNow の製品の括り方が判明しました。

| 括り | 中身 |
|---|---|
| **ERP** | **販売管理 / 生産管理 / 店舗管理** |
| **HCM** | **人事 / 労務管理 / 評価制度 / 給与管理 / タレントマネジメント**（人の管理） |
| **MDM** | 上の両方が**共有する**共通データ基盤 |

<!-- diagram:a-03 -->

<svg viewBox="0 0 1080 614" role="img" aria-label="GrowthNow の製品構成。ERP は販売管理・生産管理・店舗管理、HCM は人事・労務・評価・給与・タレントマネジメント。両方が MDM を共有し、MDM には共通マスタだけでなく在庫情報などの共通トランザクションも含まれる。" style="width:100%;height:auto;min-width:min(100%,907px);max-width:1080px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="arEA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="arSA3" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <defs>
  <marker id="arA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA3" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="36" y="26" font-size="14" font-weight="700" fill="var(--text)">製品構成と、MDM が共有するもの</text>
  <text x="36" y="46" font-size="10.5" fill="var(--muted)">オーナー確認 2026-12-09。<tspan font-weight="700" fill="var(--warn)">MDM にはマスタだけでなくトランザクションも入る</tspan></text>
  <rect x="36" y="64" width="492" height="182" rx="14" fill="color-mix(in srgb,var(--accent2) 7%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="36" y="64" width="492" height="32" rx="14" fill="var(--accent2)"/>
  <rect x="36" y="82" width="492" height="14" fill="var(--accent2)"/>
  <text x="52" y="86" font-size="13.5" font-weight="700" fill="#fff">ERP</text>
  <text x="512" y="85" text-anchor="end" font-size="10" fill="#fff" opacity=".9">GrowthNow が ERP と呼ぶ範囲</text>
  <path d="M62,108 H188 A10,10 0 0 1 198,118 V164 A10,10 0 0 1 188,174 H62 A10,10 0 0 1 52,164 V118 A10,10 0 0 1 62,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M52,122 H198" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="63" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="72" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="125" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="125" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">受注・出荷・請求</text>
  <rect x="151" y="111" width="42" height="13" rx="6.5" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="172.0" y="121" text-anchor="middle" font-size="8" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M220,108 H346 A10,10 0 0 1 356,118 V164 A10,10 0 0 1 346,174 H220 A10,10 0 0 1 210,164 V118 A10,10 0 0 1 220,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M210,122 H356" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="221" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="230" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="283" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="283" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">製造指図・実績・原価</text>
  <rect x="321" y="111" width="30" height="13" rx="6.5" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="336.0" y="121" text-anchor="middle" font-size="8" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M378,108 H504 A10,10 0 0 1 514,118 V164 A10,10 0 0 1 504,174 H378 A10,10 0 0 1 368,164 V118 A10,10 0 0 1 378,108 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M368,122 H514" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="379" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="388" cy="115.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="441" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="441" y="158" text-anchor="middle" font-size="8.5" fill="var(--muted)">店舗の売上・在庫</text>
  <text x="52" y="200" font-size="9.5" fill="var(--muted)">笹尾さんがメインで担当する範囲</text>
  <rect x="52" y="210" width="460" height="24" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-dasharray="5 4"/>
  <text x="64" y="226" font-size="9.5" fill="var(--warn)">会計 / 経費 / 明細発行 がこの群に入るかは未確認（Q-39）</text>
  <rect x="560" y="64" width="484" height="182" rx="14" fill="color-mix(in srgb,var(--ok) 7%,var(--bg3))" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="560" y="64" width="484" height="32" rx="14" fill="var(--ok)"/>
  <rect x="560" y="82" width="484" height="14" fill="var(--ok)"/>
  <text x="576" y="86" font-size="13.5" font-weight="700" fill="#fff">HCM</text>
  <text x="1028" y="85" text-anchor="end" font-size="10" fill="#fff" opacity=".9">人の管理</text>
  <path d="M586,106 H708 A10,10 0 0 1 718,116 V150 A10,10 0 0 1 708,160 H586 A10,10 0 0 1 576,150 V116 A10,10 0 0 1 586,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M576,120 H718" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="587" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="596" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="647" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">人事</text>
  <text x="647" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">組織・社員</text>
  <path d="M740,106 H862 A10,10 0 0 1 872,116 V150 A10,10 0 0 1 862,160 H740 A10,10 0 0 1 730,150 V116 A10,10 0 0 1 740,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M730,120 H872" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="741" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="750" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="801" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">労務管理</text>
  <text x="801" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">勤怠・社会保険</text>
  <path d="M894,106 H1016 A10,10 0 0 1 1026,116 V150 A10,10 0 0 1 1016,160 H894 A10,10 0 0 1 884,150 V116 A10,10 0 0 1 894,106 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M884,120 H1026" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="895" cy="113.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="904" cy="113.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="955" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">評価制度</text>
  <text x="955" y="152" text-anchor="middle" font-size="8.5" fill="var(--muted)">目標・考課</text>
  <path d="M586,168 H708 A10,10 0 0 1 718,178 V212 A10,10 0 0 1 708,222 H586 A10,10 0 0 1 576,212 V178 A10,10 0 0 1 586,168 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M576,182 H718" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="587" cy="175.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="596" cy="175.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="647" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">給与管理</text>
  <text x="647" y="214" text-anchor="middle" font-size="8.5" fill="var(--muted)">計算・明細</text>
  <path d="M740,168 H862 A10,10 0 0 1 872,178 V212 A10,10 0 0 1 862,222 H740 A10,10 0 0 1 730,212 V178 A10,10 0 0 1 740,168 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M730,182 H872" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="741" cy="175.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="750" cy="175.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="801" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">タレントマネジメント</text>
  <text x="801" y="214" text-anchor="middle" font-size="8.5" fill="var(--muted)">スキル・配置</text>
  <rect x="884" y="168" width="142" height="54" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-dasharray="5 4"/>
  <text x="955" y="190" text-anchor="middle" font-size="10" fill="var(--ok)">ほぼ完成</text>
  <text x="955" y="205" text-anchor="middle" font-size="8.5" fill="var(--muted)">連携機能はまだ</text>
  <line x1="284" y1="248" x2="284" y2="286" stroke="var(--muted)" stroke-width="2" marker-start="url(#arSA3)" marker-end="url(#arEA3)"/>
  <line x1="800" y1="248" x2="800" y2="286" stroke="var(--muted)" stroke-width="2" marker-start="url(#arSA3)" marker-end="url(#arEA3)"/>
  <text x="300" y="272" font-size="9.5" fill="var(--muted)">共有</text>
  <text x="816" y="272" font-size="9.5" fill="var(--muted)">共有</text>
  <rect x="36" y="290" width="1008" height="196" rx="14" fill="color-mix(in srgb,var(--accent) 7%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="36" y="290" width="1008" height="32" rx="14" fill="var(--accent)"/>
  <rect x="36" y="308" width="1008" height="14" fill="var(--accent)"/>
  <text x="52" y="312" font-size="13.5" font-weight="700" fill="#fff">MDM（共通データ基盤）</text>
  <text x="1028" y="311" text-anchor="end" font-size="10" fill="#fff" opacity=".9">ERP と HCM の両方が参照する</text>
  <rect x="56" y="332" width="486" height="136" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/>
  <circle cx="86" cy="358" r="14" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.56"><ellipse cx="86" cy="353.66" rx="5.7288" ry="2.2568"/><path d="M80.2712,353.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M80.2712,358 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="110" y="363" font-size="12.5" font-weight="700" fill="var(--text)">共通マスタ</text>
  <text x="110" y="379" font-size="9" fill="var(--muted)">正本はここ。各アプリは参照のみ</text>
  <rect x="72" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">会社</text>
  <rect x="188" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="241" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">所属部署</text>
  <rect x="304" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="357" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">社員番号</text>
  <rect x="420" y="394" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="473" y="410" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">取引先</text>
  <rect x="72" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">品目</text>
  <rect x="188" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="241" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">勘定科目</text>
  <rect x="304" y="426" width="106" height="24" rx="12" fill="color-mix(in srgb,var(--accent) 12%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="357" y="442" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">税区分</text>
  <rect x="562" y="332" width="462" height="136" rx="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <circle cx="592" cy="358" r="14" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.6"/><g fill="none" stroke="var(--warn)" stroke-width="1.56" stroke-linejoin="round"><path d="M587.4864,351.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M589.5696,358.3472 h4.8608"/><path d="M589.5696,361.1248 h4.8608"/></g>
  <text x="616" y="363" font-size="12.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="616" y="379" font-size="9" fill="var(--warn)">マスタだけではない。ここが見落とされやすい</text>
  <rect x="578" y="394" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="408" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">在庫情報</text>
  <rect x="578" y="418" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="432" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">受注・出荷の対応</text>
  <rect x="578" y="442" width="150" height="20" rx="10" fill="color-mix(in srgb,var(--warn) 12%,transparent)" stroke="var(--warn)" stroke-width="1"/>
  <text x="653" y="456" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">仕訳との対応</text>
  <text x="744" y="408" font-size="9.5" fill="var(--muted)">例: 在庫は販売・生産・店舗の 3 つが</text>
  <text x="744" y="424" font-size="9.5" fill="var(--muted)">見るため、どれか 1 つの中に置けない</text>
  <text x="744" y="446" font-size="9.5" fill="var(--warn)">どこを MDM に上げるかが Q-40</text>
  <rect x="36" y="502" width="1008" height="88" rx="11" fill="var(--bg3)" stroke="var(--accent)" stroke-dasharray="6 5"/>
  <text x="54" y="526" font-size="11.5" font-weight="700" fill="var(--text)">MDM の線引きが、この製品の設計そのもの</text>
  <text x="54" y="546" font-size="10" fill="var(--muted)">・ERP 側と HCM 側で同じものを別々に持つと、「全データを保有」は名乗れない</text>
  <text x="54" y="563" font-size="10" fill="var(--muted)">・マスタは分かりやすいが、トランザクションのどこを共通化するかが難しい（在庫・受注と仕訳の対応など）</text>
  <text x="54" y="580" font-size="10" fill="var(--muted)">・上げすぎると各アプリが身動きできず、上げ足りないと統合が成立しない</text>
</svg>

<!-- /diagram:a-03 -->

> **MDM にはマスタだけでなくトランザクションも入ります。** ここが見落とされやすい箇所です。
> 所属部署・会社・社員番号のようなマスタは分かりやすいのですが、
> **在庫情報のように複数アプリが見るトランザクション**も共通化が要ります。
> 在庫は販売・生産・店舗の 3 つが見るため、**どれか 1 つの中には置けません**。

**MDM の線引きがこの製品の設計そのものです。** 上げすぎると各アプリが身動きできず、
上げ足りないと統合が成立しません（Q-40）。

---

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
