# インプリメント設計 05 プロダクトの標準

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-05** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | D-2・D-3・E-3・G-4 |
| 対象 | 製品のデータ構造・API・イベント・テナント分離・監査証跡など、後から直せない標準 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](../architecture/04-data.md) / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: インプリメント設計 05 プロダクトの標準<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| X-11 | 共通データ構造 | ❌ **無し** | 本書 §2 で扱う |
| X-12 | イベント定義 | ❌ **無し** | 本書 §2 で扱う |
| L-19 | マスタ統合 | ❌ **無し** | 方式案は [システム構成](../architecture/02-system.md)。標準は未着手 |
| L-20 | イベント連携 | ❌ **無し** | 基盤の選定も未（Q-34: イベント配信基盤） |
| L-21 | 既存アプリ統合 | ❌ **無し** | 既存の中身が未確認（Q-29: 既存アプリの中身 / Q-30: 統合か連携か） |

---

## 2. 標準化の単位

[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) が扱う**開発環境**（`.claude/` 配下）の標準化とは別に、本書は**プロダクトそのものの標準化**を扱う。

<!-- diagram:o-08 -->

<svg viewBox="0 0 1000 486" role="img" aria-label="標準化の 2 軸。左が開発環境の標準化（いつでも直せる）、右がプロダクトの標準化（後から直せない）。右の 8 単位はすべて未着手で、概要設計までに決める必要がある。" style="width:100%;height:auto;min-width:min(100%,820px);max-width:1000px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAO8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="14" font-weight="700" fill="var(--text)">標準化の 2 軸 — 直せるものと、直せないもの</text>
  <rect x="20" y="44" width="418" height="300" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="20" y="44" width="418" height="36" rx="14" fill="var(--accent)"/>
  <rect x="20" y="66" width="418" height="14" fill="var(--accent)"/>
  <text x="36" y="68" font-size="13.5" font-weight="700" fill="#fff">開発環境の標準化</text>
  <text x="422" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">いつでも直せる</text>
  <text x="36" y="100" font-size="10.5" fill="var(--muted)">Claude Code / GitHub / クラウド の使い方</text>
  <rect x="36" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <rect x="166" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">settings.json</text>
  <rect x="296" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <rect x="36" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">rules/</text>
  <rect x="166" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">skills/</text>
  <rect x="296" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agents/</text>
  <rect x="36" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">hooks/</text>
  <rect x="166" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">plugins/</text>
  <rect x="296" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">memory</text>
  <rect x="36" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <rect x="166" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">keybindings</text>
  <rect x="296" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="36" y="262" font-size="10" fill="var(--muted)">変えると開発のやり方が変わる。走りながら直してよい</text>
  <rect x="36" y="276" width="386" height="52" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-dasharray="5 4"/>
  <text x="50" y="296" font-size="10.5" font-weight="700" fill="var(--text)">現状: 標準あり 5 / 一部 4 / 無し 3</text>
  <text x="50" y="314" font-size="9.5" fill="var(--muted)">詳細はインプリメント設計「AI 駆動開発の環境」と図 O-05（標準化の単位）</text>
  <rect x="462" y="44" width="518" height="368" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="462" y="44" width="518" height="36" rx="14" fill="var(--accent2)"/>
  <rect x="462" y="66" width="518" height="14" fill="var(--accent2)"/>
  <text x="478" y="68" font-size="13.5" font-weight="700" fill="#fff">プロダクトの標準化</text>
  <text x="964" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">後から直せない</text>
  <text x="478" y="100" font-size="10.5" fill="var(--muted)">製品のデータ構造・API・イベント</text>
  <rect x="478" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="504" cy="95.66" rx="5.7288" ry="2.2568"/><path d="M498.2712,95.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M498.2712,100 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="528" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ DB</text>
  <text x="528" y="113" font-size="9" fill="var(--muted)">スキーマ・命名・全社 ID の採番</text>
  <rect x="724" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M745.4864,93.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M747.5696,100.3472 h4.8608"/><path d="M747.5696,103.1248 h4.8608"/></g>
  <text x="774" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="774" y="113" font-size="9" fill="var(--muted)">伝票明細どうしの関連</text>
  <rect x="478" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.65" stroke-linecap="round"><circle cx="499.66" cy="157.226" r="1.9964"/><circle cx="499.66" cy="167.3816" r="1.9964"/><circle cx="509.0344" cy="157.226" r="1.9964"/><path d="M499.66,159.2224 V165.3852"/><path d="M509.0344,159.2224 v2.7776 a3.906,3.906 0 0 1 -3.906,3.906 h-1.5623999999999998"/></g>
  <text x="528" y="158" font-size="11.5" font-weight="700" fill="var(--text)">イベント定義</text>
  <text x="528" y="175" font-size="9" fill="var(--muted)">名前・項目・版・互換性</text>
  <rect x="724" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linecap="round"><path d="M745.66,155.924 v4.34 a4.34,4.34 0 0 0 8.68,0 v-4.34"/><path d="M748.0904,154.7088 v2.6039999999999996"/><path d="M751.9096,154.7088 v2.6039999999999996"/><path d="M750,164.604 v4.34"/></g>
  <text x="774" y="158" font-size="11.5" font-weight="700" fill="var(--text)">API 規約</text>
  <text x="774" y="175" font-size="9" fill="var(--muted)">OpenAPI・エラー・認可</text>
  <rect x="478" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M504,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="528" y="220" font-size="11.5" font-weight="700" fill="var(--text)">テナント分離の実装</text>
  <text x="528" y="237" font-size="9" fill="var(--muted)">判定の置き場所・漏れない保証</text>
  <rect x="724" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M750,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="774" y="220" font-size="11.5" font-weight="700" fill="var(--text)">監査証跡の形式</text>
  <text x="774" y="237" font-size="9" fill="var(--muted)">誰が・いつ・何を</text>
  <rect x="478" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M499.4864,279.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M501.5696,286.3472 h4.8608"/><path d="M501.5696,289.1248 h4.8608"/></g>
  <text x="528" y="282" font-size="11.5" font-weight="700" fill="var(--text)">法令要件の実装</text>
  <text x="528" y="299" font-size="9" fill="var(--muted)">電帳法・インボイス</text>
  <rect x="724" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="750" cy="281.66" rx="5.7288" ry="2.2568"/><path d="M744.2712,281.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M744.2712,286 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="774" y="282" font-size="11.5" font-weight="700" fill="var(--text)">マスタの履歴</text>
  <text x="774" y="299" font-size="9" fill="var(--muted)">有効期間 / バイテンポラル</text>
  <rect x="478" y="332" width="486" height="62" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="492" y="352" font-size="10.5" font-weight="700" fill="var(--text)">現状: 8 単位すべて未着手</text>
  <text x="492" y="370" font-size="9.5" fill="var(--muted)">変えると顧客のデータが影響を受ける。移行が必要になる</text>
  <text x="492" y="386" font-size="9.5" fill="var(--warn)">だから概要設計までに決める（1 月の対象）</text>
  <rect x="20" y="424" width="960" height="46" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="38" y="444" font-size="11.5" font-weight="700" fill="var(--text)">先に決めるのは右側。取り返しがつかないのは右側だから</text>
  <text x="38" y="462" font-size="10" fill="var(--muted)">左は後から直しても開発者が困るだけだが、右を後から直すと顧客のデータ移行が発生する</text>
</svg>

<!-- /diagram:o-08 -->

| 単位 | 標準化すること | 決めないと起きること |
|---|---|---|
| **共通マスタ DB** | スキーマ名・テーブル命名・全社 ID の採番・コード対応表の形 | モジュールごとに別のマスタができ、統合が成立しない |
| **共通トランザクション** | 伝票明細の関連（元明細 → 先明細 → 関係種別） | 分納・合算計上を表現できず、追跡が切れる |
| **イベント定義** | 名前・項目・版の付け方・互換性の壊し方 | 片方を直すともう片方が壊れる |
| **API 規約** | OpenAPI・エラーの返し方・認可の単位 | アダプタごとに作法が違い、保守できない |
| **テナント分離の実装** | テナント判定の置き場所・漏れない保証 | 1 箇所の書き忘れで他社データが見える |
| **監査証跡の形式** | 誰が・いつ・何を・どう変えたか | 監査で答えられない。後付けは困難 |
| **法令要件の実装** | 電帳法・インボイスの保存と記載事項 | データモデルからやり直しになる |
| **マスタの履歴** | 有効期間かバイテンポラルか、全マスタで統一するか | 時点指定で引くと層ごとに答えが違う |

<details>
<summary>詳細: なぜ「共通マスタ DB」が標準化の単位なのか</summary>

GrowthNow は**複数のモジュールが 1 つの製品として売られる**。
販売管理が持つ得意先と、会計が持つ取引先が別物なら「全データを保有」は名乗れない。

共通マスタをハブに置く方式を採るなら、**次を製品の標準として固定**する必要がある。

| 決めること | 例 |
|---|---|
| スキーマの分け方 | `hub`（ゴールデンマスタ・伝票の連結・在庫の移動と残高）/ `integration`（送信待ちイベント・ジョブ・取込の履歴）と、各アプリのスキーマ（[インフラ構成](../architecture/03-infrastructure.md) §4.1） |
| 全社 ID の形 | 取引先 `BP-00042` のような、モジュール非依存の識別子 |
| コード対応表 | 販売の `C-015` と会計の `V-098` を同じ全社 ID に結ぶ表 |
| 請求先・納入先・支払先 | **同一法人でも別に識別する**（1 つにまとめると請求と配送が破綻する） |
| 配信方式 | 同期 API / イベント / CDC のどれで配るか（Q-33: マスタの配信方式） |

**ここを個別モジュールの都合で決めさせると、後から統一できない。**

</details>

<details>
<summary>詳細: 開発環境の標準化との違い</summary>

| | 開発環境の標準化（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)） | プロダクトの標準化（本書） |
|---|---|---|
| 対象 | `.claude/` 配下・GitHub・クラウド | 製品のデータ構造・API・イベント |
| 変えたときの影響 | 開発のやり方が変わる | **顧客のデータが影響を受ける** |
| 変更の自由度 | 高い。いつでも直せる | **低い。移行が必要になる** |
| 決める時期 | 走りながらでよい | **概要設計までに決める** |

**右側のほうが取り返しがつかない。** だから 1 月の対象に入れている。

</details>

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [データモデル](../architecture/04-data.md) — 共通マスタの仕分け
- [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) — 直せる側の標準
