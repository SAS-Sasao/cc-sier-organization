# PJ 運営ガイド（AI 駆動開発前提）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 運営ガイド（v0.1 素案） |
| 文書 ID | **PM-01** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | E-4・F-3 |
| 対象 | GrowthNow 開発、および今後の AI 駆動開発案件 |
| 前提 | Claude Code × GitHub（`gh` コマンド操作） / AWS または Vercel |
| 関連 | [アーキテクチャ](architecture/00-overview.md) / [システムインプリメント設計](system-implementation-design.md) / [未決事項台帳](open-questions.md) |

---

## 0. このガイドの立ち位置

**案件が決まっていない段階のガイドです。** 特定案件の運営手順ではなく、**案件が来たときにそのまま持ち込める運営の型**を定めます。

従来の PJ 運営ガイドと決定的に違うのは、**作業者の多くが AI になる**ことです。そこから次の 3 つが変わります。

1. **役割分担の記述先が変わる** — 人の職務記述書ではなく、Subagent 定義と Skill が実体になる
2. **「完了」の扱いが変わる** — AI の「できました」は主張であって事実ではない（§7）
3. **ドキュメントが実行対象になる** — ルールを書けば AI の挙動が変わる。読まれない規約は存在しないのと同じ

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
  <path d="M542.0,176 H816.0 A8,8 0 0 1 824.0,184 V232 C742.8,241 615.2,223 534.0,232 V184 A8,8 0 0 1 542.0,176 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M535.0,202 H823.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="679.0" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-02 事前整理の計画</text>
  <text x="679.0" y="216" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">〜1/29・企画 / アーキ / インプリの 3 本</text>
  <line x1="679.0" y1="242" x2="679.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="792.0" y2="256" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="256" x2="236.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="514.0" y1="256" x2="514.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <line x1="792.0" y1="256" x2="792.0" y2="274" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M126,278 H346 A8,8 0 0 1 354,286 V379 C287.9,397 184.1,365 118,379 V286 A8,8 0 0 1 126,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M119,304 H353" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="236.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-01 PJ 運営ガイド</text>
  <text x="236.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう進めるか</text>
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・ゲート・完了判定</text>
  <rect x="294" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="324" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AR アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AR-00〜07 製品の構造</text>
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
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 67 件 / 実装済み 47</text>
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


**基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れています。**
本書は左の「どう進めるか」にあたります。必要な図の一覧は[図の棚卸し](diagram-inventory.md)を参照してください。

---

## 1. アーキテクチャ全体図（ブループリント）

**何をどこに置き、どこが何の正本になるか**を 1 枚にしたものです。
運営の話より先に置くのは、**以降の体制・ゲート・未決管理がすべて「これを作る」前提**だからです。

技術前提（Python / PostgreSQL）はオーナー確認済み、**DWH とインフラとテナント分離は未決**です。
また、この図は**台帳で未決の 2 点（Q-02 / Q-29）を確定として描いています**
（[アーキテクチャ 全体像](architecture/00-overview.md) §1 に経緯）。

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

### 1.1 この図から運営に効くこと

| # | 読み取り | 運営への効き方 |
|---|---|---|
| 1 | **残っている仕事の本体は連携層**（中央ゾーン）。モジュールの作り込みではない | 1 月の要件定義・概要設計は、連携層に重心を置く |
| 2 | **橙の破線と「未決」表記の箇所はまだ決まっていない**（インフラ / DWH / 顧客改修の線引き / 会計・経費・明細発行の位置づけ / テナント分離の方式） | 未決のまま進める前提で、§4 の台帳運用に乗せる |
| 3 | モジュールごとに成熟度が違う（HCM ほぼ完成 / 販売管理ベータ / 生産管理 PoC） | **同じ扱いで工数を見積もらない** |

### 1.2 詳細はアーキテクチャ文書で管理する

**本ガイドに置くのは全体図だけです。** 製品構成・データベース・連携・クラウド配置は書き足しません。

| 知りたいこと | 読む文書 |
|---|---|
| 製品構成（ERP / HCM / MDM）、いまどこまでできているか | [アーキテクチャ 00 全体像](architecture/00-overview.md) |
| 業務のどこが減り、何が売上になるか | [アーキテクチャ 01 ビジネス](architecture/01-business.md) |
| 正本の所在、連携方式、データベース、レイヤー、既存アプリの組み込み | [アーキテクチャ 02 システム構成](architecture/02-system.md) |
| 使う技術と AWS のサービス、外部とのつなぎ方、ファイルのやり取り、データの流れ | [アーキテクチャ 03 インフラ構成](architecture/03-infrastructure.md) |

> **2026-12-09 までは本ガイドの §1.5 に全部を置いていました。** 「どう進めるか」の文書の
> 約 6 割を「どう作るか」が占める状態になっていたため、2026-12-10 に切り出しています。

---

## 2. 体制と役割

### 2.0 開発のループ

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

### 2.1 人と AI の分担

| 区分 | 担当 | 具体 |
|---|---|---|
| **決める** | 人 | 範囲、優先順位、トレードオフ、投資判断、顧客合意 |
| **確かめる** | 人 + 仕組み | 証拠の確認、受入判定、統制系変更のレビュー |
| **作る** | AI | 調査、設計案、実装、文書、図、テスト |
| **回す** | 仕組み | CI、レビュー、公開、記録 |

> **人の仕事は減りますが、難しくなります。** 「どこまでを AI に任せ、どこで引き取るか」の設計が主業務になるため、**判断の質がそのまま成果物の質**になります。

### 2.2 ロール定義の置き場所

| ロール記述 | 置き場所 | 版管理 |
|---|---|---|
| AI の役割 | Subagent 定義（`.claude/agents/*.md`） | Git |
| 工程の手順 | Skill（`SKILL.md`） | Git |
| 守らせたい制約 | `CLAUDE.md` / `rules/` | Git |
| 人の役割 | 本ガイド §2.1 + 体制図 | Git（MD 原本） |

**人の体制図と AI の体制定義を別管理にしないこと。** 片方だけ更新されると、誰も気づかないまま分担がズレます。

---

## 3. 進め方

### 3.1 フェーズとゲート

| # | フェーズ | 主な成果物 | 抜けるための条件（ゲート） |
|---|---|---|---|
| 0 | 立ち上げ | リポジトリ初期構成、ルール、体制 | 標準資産が配置され、AI が規約どおりに動くことを 1 件で確認 |
| 1 | 要件定義 | 要件定義書、外部 IF 一覧、未決台帳 | **スコープの対象外が書かれている** |
| 2 | 概要設計 | アーキ方針、データモデル、方式 | 未検証事項が列挙されている |
| 3 | 詳細設計 | 詳細設計書、IF 定義 | 受入条件が書けている |
| 4 | 実装 | コード、テスト | CI 緑 + 受入条件の証拠 |
| 5 | リリース | デプロイ、手順 | ロールバック手順が実在する |
| 6 | 運用 | 監視、ポストモーテム | — |

> **ゲート条件を「できていること」ではなく「書かれていること」で定義しています。** 曖昧な完了宣言を止めるためです（§7）。

### 3.2 スコープの扱い

**対象を書くだけでは足りず、対象外を明記します。** 本件のように案件が未確定で製品構想が大きい場合、境界を書かないと要件は際限なく広がります。

---

## 4. 意思決定と未決管理

### 4.1 未決事項は隠さず台帳にする

未決事項は [未決事項台帳](open-questions.md) に一元管理し、**HTML で公開**します。

| 列 | 意味 |
|---|---|
| ID | 追跡用 |
| 問い | **疑問形で書く**（「〜の検討」ではなく「〜をどうするか」） |
| なぜ要るか | これが決まらないと何が止まるか |
| 決める人 | 空欄にしない |
| 期限 | 空欄にしない |
| 状態 | 未決 / 決定 / 保留（理由つき） |

### 4.2 決まったことは決定記録に残す

決定は台帳から消さず、**決定日・決定者・理由**とともに残します。理由が無いと同じ議論を繰り返すためです。

### 4.3 未決のまま次工程へ進んでよい

**未決がはみ出すことは許容します。** ただし次の 2 つを満たすこと。

1. 台帳に載っていること
2. その未決が**どの成果物の前提になっているか**が分かること

載っていない未決は、「決まった」ものとして扱われます。

---

## 5. ドキュメント運用

### 5.1 原本は Markdown、Git 管理

| 形式 | 役割 |
|---|---|
| **Markdown** | **原本**。Git で差分管理 |
| HTML | 読む用。MD から自動生成。GitHub Pages |
| MS365 | 承認・社外提示用。MD から書き出す |

**手で二重管理しないこと。** MS365 側を直接編集すると原本が 2 つになり、必ず食い違います。

### 5.2 使い分け

| 文書 | 形式 | 理由 |
|---|---|---|
| 技術文書・標準・台帳 | HTML | 更新が頻繁。差分が要る |
| 要件定義書 | MD 原本 → Word | 承認が要る |
| 企画・投資判断資料 | MD 原本 → PowerPoint | 社内提示 |
| 一覧・集計 | MD/YAML 原本 → Excel | 既に `/company-sheet` がある |

> **Word / PowerPoint の生成は未整備です。** 現状 Office 系は Excel（xlsx）のみで、実績も 1 本です。**Q-10 / Q-11 として台帳に載せました。**

### 5.3 文書の鮮度

**更新されない文書は害になります。** 「いつ時点の情報か」を全文書の冒頭に置き、古いものは古いと分かるようにします。

---

## 6. GitHub 運用

### 6.1 原則

- 操作は **`gh` コマンド**で行う（画面操作は再現性が無く、AI も実行できない）
- ファイル生成を伴う作業は**ブランチ + PR**
- ブランチ名・コミットメッセージは規約に従う（AI が守れる形で書く）
- Issue / Projects でタスクを可視化する

### 6.2 PR に必ず書くこと

| 項目 | 理由 |
|---|---|
| 何を変えたか | — |
| **何を確認していないか** | §7 |
| レビュー結果（機械 / 構造 / 内容） | 判断の根拠 |
| 関連 Issue | 追跡 |

### 6.3 自動マージの条件

レビューを通さずに自動マージしないこと。**ただし「レビュー通過 = 実用可」ではありません**（§7）。

---

## 7. レビューと完了判定

### 7.1 完了は主張ではなく証拠で判定する

> AI の「終わりました」は事実ではなく、ただの主張である。

**実測（2026-08-16）**: 本リポジトリの `status: completed` のタスク記録 **237 件のうち、未検証事項を書いていたのは 18 件（7.6%）**。**92.4% が、確認していないことを書かないまま「完了」と記録していました。**

対策として、完了報告に次を必須とします。

| 必須項目 | 内容 |
|---|---|
| 証拠 | テスト結果、実行ログ、生成物のパス |
| **未検証事項** | 確認していないことを**独立した項目として**書く |
| 既知の制約 | 動くが使えない条件 |

**「未検証事項: なし」と書く場合は、なぜ無いと言えるかを書くこと。**

### 7.2 不確実さを分量で埋めない

自信のない箇所ほど説明が長くなる傾向があります。**丁寧な説明は検証の証ではありません。** 確認していないことは、説明を足すのではなく一行で申告します。

### 7.3 人が見るべき変更

**全部を人が見るのは不可能で、全部を AI に任せるのも危険です。** 線引きを定義します。

| 必ず人が見る | 理由 |
|---|---|
| ルール・規約・エージェント定義の変更 | **AI の挙動そのものが変わる** |
| 権限・認証・秘密情報に関わる変更 | 取り返しがつかない |
| データモデル・マイグレーション | 後から戻せない |
| 外部に出る変更（公開・送信・課金） | 影響が外部に及ぶ |

> **実測（2026-08-09）**: 統制系（hooks / rules / CLAUDE.md / skills）を含む PR が 60 件中 10 件（16.7%）あり、**そのすべてが機械レビューも人間レビューも通っていませんでした**。AI が自分を縛るルールを自分で書き換えている状態です。

---

## 8. 進捗の可視化

| 単位 | 方法 | 頻度 |
|---|---|---|
| 日 | 作業記録（タスクログ） | 都度 |
| 週 | 進捗・決定事項・未決の更新を HTML 配信 | 週次 |
| フェーズ | ゲート判定 | フェーズ末 |

**週次配信には「今週決まったこと」と「今週も決まらなかったこと」を両方載せること。** 後者が溜まっているときほど、進んでいるように見えて止まっています。

---

## 9. コスト管理

| 対象 | 考え方 |
|---|---|
| AI 実行コスト | 並列実行は便利だが消費が大きい。既定は単体、並列は明示指定時 |
| クラウド | AWS / Vercel の選択基準は[インプリメント設計 04 クラウド](implementation/04-cloud.md) §2 |
| 人のコスト | **レビュー待ちが最大のコスト**。判断の期限を台帳に入れる |

---

## 10. 標準化資産の管理

AI 駆動開発では、Skill・Subagent・ルール・Memory 自体が**成果物であり資産**です。

| 資産 | 管理 |
|---|---|
| Skill / Subagent | Git。真ソースとランタイムの同期を定期確認 |
| ルール | Git。変更は人のレビュー必須（§7.3） |
| Memory | 事実のみ。古くなったら消す |
| Plugin | 版を付けて配布 |

> **実測（2026-12-07）**: 本リポジトリは真ソース（`plugins/`）とランタイム（`.claude/skills/`）が **3 件ずれて**います。**「同期する」と規約に書いてあるのに守られていません。** 手動コピーに頼る設計自体を見直す必要があります（Q-07）。

詳細は[システムインプリメント設計](system-implementation-design.md)。

---

## 11. このガイドで確認していないこと

1. **社内の既存 PJ 運営ルール・標準を確認していない**。本ガイドと衝突する可能性がある
2. 実際の**体制（人員・役割・決裁者）を聞いていない**。§2 は一般論に留まる
3. MS365 の運用環境（SharePoint / Teams / 承認フロー）を**確認していない**
4. §7.1・§7.3 の実測値は**本リポジトリのもの**で、GrowthNow 開発には別途計測が要る
5. 工数・コストの実績値を**持っていない**。§9 は方針のみ
6. 本ガイドは**運用して検証していない**。v0.1 素案
7. §1 の全体図は、**台帳で未決の 2 点（Q-02 / Q-29）を確定として描いている**。詳細と他の未確認事項は[アーキテクチャ 全体像](architecture/00-overview.md) §5

---

## 関連

- [アーキテクチャ 全体像](architecture/00-overview.md)
- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
