# インプリメント設計 01 AI 駆動開発の環境（Claude Code）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-01** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-5 |
| 対象 | 案件リポジトリに置く Claude Code 一式（CLAUDE.md・settings.json・Skill・Subagent・ルール・Memory・Plugin） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) / [インプリメント設計「GitHub」](03-github.md) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: インプリメント設計 01 AI 駆動開発の環境<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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

**AI（Claude Code）が動く環境を、案件ごとに同じ形で用意するための設計。** ここが揃っていないと、知識からの生成も GitHub での検査も案件ごとにばらつく。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | 🔶 一部 | `/company-spawn` はあるが初期構成の標準が未定義 |
| X-01 | Subagent カタログ | ❌ 不整合 | **共通 0 件**、命名規則なし |
| X-02 | Skill カタログ | 🔶 一部 | 台帳はあるが **3 件が真ソース未同期** |
| X-03 | ルール体系 | ✅ あり | 9 本。ただし変更に人のレビューが無い |
| X-04 | Memory 運用 | 🔶 一部 | 8 件。運用基準が未定義 |
| X-05 | ハーネスの配布（D-20） | 🔶 一部 | 汎用版のリポジトリに版（`.harness/lock.yaml`）と作成・同期のコマンドがある。GitHub を実際に使う作成と同期は試していない |
| X-06 | 秘密情報管理 | 🔶 一部 | 個別対応。標準なし |
| X-07 | 権限設計 | ❌ 無し | AI に許す操作の定義が無い |
| X-10 | コスト管理 | 🔶 一部 | 方針設定のみ |

**X-03・X-06・X-07・X-10 は、本書では「決めること」をまだ書いていない**（[確認事項一覧](../verification-items.md) の AI-01-2）。

---

## 2. 標準化の単位

<!-- diagram:o-05 -->

<svg viewBox="0 0 900 514" role="img" aria-label="Claude Code で標準化すべきファイルの一覧。.claude 配下の 12 分類について、標準あり・一部・無しを色で示している。" style="width:100%;height:auto;min-width:738px;max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="24" y="26" font-size="13" font-weight="700" fill="var(--text)">.claude/ で標準化する単位</text>
  <rect x="24" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="68" font-size="13.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <text x="42" y="89" font-size="11" fill="var(--muted)">プロジェクト指示書</text>
  <rect x="40" y="98" width="60" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="70" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">201 行</text>
  <rect x="316" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="42" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="68" font-size="13.5" font-weight="700" fill="var(--text)">settings.json</text>
  <text x="334" y="89" font-size="11" fill="var(--muted)">許す操作 / 許さない操作</text>
  <rect x="332" y="98" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="366" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">方針未定</text>
  <rect x="608" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="608" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="626" y="68" font-size="13.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <text x="626" y="89" font-size="11" fill="var(--muted)">外部接続（版を固定）</text>
  <rect x="624" y="98" width="45" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="646" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">あり</text>
  <rect x="24" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="170" font-size="13.5" font-weight="700" fill="var(--text)">rules/ ※非公式</text>
  <text x="42" y="191" font-size="11" fill="var(--muted)">CLAUDE.md の分割</text>
  <rect x="40" y="200" width="46" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="63" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">9 本</text>
  <rect x="316" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="316" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="334" y="170" font-size="13.5" font-weight="700" fill="var(--text)">skills/</text>
  <text x="334" y="191" font-size="11" fill="var(--muted)">工程の手順＋スラッシュ</text>
  <rect x="332" y="200" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="358" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">19 種</text>
  <rect x="608" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="144" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="170" font-size="13.5" font-weight="700" fill="var(--text)">agents/</text>
  <text x="626" y="191" font-size="11" fill="var(--muted)">役割（Subagent）</text>
  <rect x="624" y="200" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="664" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">命名未統一</text>
  <rect x="24" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="246" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="272" font-size="13.5" font-weight="700" fill="var(--text)">hooks/</text>
  <text x="42" y="293" font-size="11" fill="var(--muted)">自動実行</text>
  <rect x="40" y="302" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="66" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">26 本</text>
  <rect x="316" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="272" font-size="13.5" font-weight="700" fill="var(--text)">plugins/</text>
  <text x="334" y="293" font-size="11" fill="var(--muted)">配布の単位</text>
  <rect x="332" y="302" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="372" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">版管理なし</text>
  <rect x="608" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="272" font-size="13.5" font-weight="700" fill="var(--text)">memory</text>
  <text x="626" y="293" font-size="11" fill="var(--muted)">持ち越す事実</text>
  <rect x="624" y="302" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="658" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">基準未定</text>
  <rect x="24" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="24" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="42" y="374" font-size="13.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <text x="42" y="395" font-size="11" fill="var(--muted)">並列編成の定義</text>
  <rect x="40" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="62" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="316" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="316" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="334" y="374" font-size="13.5" font-weight="700" fill="var(--text)">keybindings</text>
  <text x="334" y="395" font-size="11" fill="var(--muted)">操作の割り当て</text>
  <rect x="332" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="354" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="608" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="608" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="626" y="374" font-size="13.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="626" y="395" font-size="11" fill="var(--muted)">表示・出力スタイル</text>
  <rect x="624" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="646" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="24" y="456" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="46" y="468" font-size="11.5" fill="var(--muted)">標準あり</text>
  <rect x="224" y="456" width="14" height="14" rx="4" fill="var(--warn)"/>
  <text x="246" y="468" font-size="11.5" fill="var(--muted)">一部・基準未定</text>
  <rect x="424" y="456" width="14" height="14" rx="4" fill="var(--ng)"/>
  <text x="446" y="468" font-size="11.5" fill="var(--muted)">無し（作る）</text>
  <text x="24" y="496" font-size="11" fill="var(--muted)">※ commands/（カスタムスラッシュコマンド）は入れない — Skills に統合済み。公式ドキュメントの /slash-commands は /skills へリダイレクトする</text>
</svg>

<!-- /diagram:o-05 -->

### 2.1 リポジトリ初期構成（L-01）

案件リポジトリに最初から入れるもの。**AI 駆動開発の案件（要件定義・設計・実装のエージェントチームで回す形）のリポジトリの構成は、[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §9.2 が正本**（アプリとインフラの 2 つ。設計書は YAML が原本。共通の Skill・Subagent は汎用版のリポジトリから写す。D-20）。下の構成はその前に置いた素案だ。

```
{repo}/
├── CLAUDE.md              規約（AI が常時読む）
├── .claude/
│   ├── agents/            役割定義
│   ├── skills/            工程手順
│   ├── rules/             詳細ルール
│   └── settings.json      許可・禁止操作
├── .mcp.json              外部接続（**版を固定する**）
├── .github/workflows/     CI/CD
└── docs/
    ├── design/            設計書（MD 原本）
    └── decisions/         決定記録
```

| 決めること | 論点 |
|---|---|
| CLAUDE.md の構成 | 何を書き、何を `rules/` に外出しするか |
| `settings.json` | **AI に許さない操作**をどう表現するか（X-07） |
| `.mcp.json` | 版を固定する（固定していなかったため再現不能になった実例あり） |

### 2.2 Subagent カタログ（X-01）

| 決めること | 案 |
|---|---|
| 命名 | 役割名で統一（`-engineer` / `-developer` のどちらかに寄せる） |
| 粒度 | 工程 × 観点。多すぎると選べない |
| 権限 | 役割ごとに使える操作を制限する |
| レビュー系 | **観点ごとに分ける**（decision-cockpit の 3 観点レビュアーが参考） |

> **レビューは観点を分けたほうが効く。** 同じ指示の複数実行は同じ見落としをするが、観点が違えば別の穴を見つける。

要件定義・設計・実装の 3 チームで要る Subagent と Skill の一覧（約 30 と約 20。マイグレーションの型で足す分を含む）は [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8 に置く。本節は作り方の決まりだけを持つ。

### 2.3 Skill カタログ（X-02）

工程（L-01〜L-21）に対応させる。足りないものは[システムインプリメント設計](../system-implementation-design.md) §7（作る順）で作る。

| 決めること | 論点 |
|---|---|
| 真ソースとランタイムの同期 | **手動コピーは守られていない**（3 件ずれ）。自動化するか、二重配置をやめる |
| 長さ | 長い手順書は読まれない。詳細は参照ファイルへ |
| 対話と自動の境界 | 人が決める部分を手前に寄せ、以降は自動 |

### 2.4 Memory 運用（X-04）

| 決めること | 案 |
|---|---|
| 何を置くか | **検証済みの事実**と**人からの指示**。推測は置かない |
| 何を置かないか | コード構造・履歴（リポジトリを見れば分かる） |
| 鮮度 | 古くなったら消す。**書いた時点の観測**であることを明示 |
| 案件を越えるか | 案件固有 / 人固有 / 組織共通を分ける |

### 2.5 ハーネスの配布（X-05。D-20）

**GrowthNow の案件のハーネス（Skill・Subagent・hooks・ルール・検査）は Plugin では配らず、汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）から案件のリポジトリを作るときに写し、直しは同期のコマンドの PR で届ける（D-20。[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.1・§8.9）。** 下の表の論点は、汎用版では次が受け持つ。版は `.harness/lock.yaml`、配布は `/new-project`、汎用版から案件への更新は `/sync-projects`、案件から汎用版へ戻す道筋は、案件の `docs/00-project/harness-feedback.yaml` を汎用版の `bin/collect_feedback.py` で集めることだ。Plugin で入れるのは、Anthropic の公式の Plugin（`frontend-design` など）のようにハーネスの外のものだけだ。

| 決めること | 論点 |
|---|---|
| 版 | 版を付ける。どの案件がどの版か追える |
| 配布 | 他メンバーが入れられる手順 |
| 更新 | 案件側で改変されたものを本体へ戻す道筋 |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) — この環境の上で動く生成の仕組み
- [インプリメント設計「GitHub」](03-github.md) — PR・Actions・承認の設定
