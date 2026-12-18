# インプリメント設計 08 エージェントチームとハーネス（要件定義・設計・実装）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-18 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3・E-5 |
| 対象 | 要件定義・設計・実装の 3 つの Claude Code のエージェントチームと、それを囲むハーネス（CLAUDE.md・ルール・Skill・Subagent・hooks・設定）、GitHub のリポジトリと AWS の扱い |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「BDD のループ」](09-bdd-loop.md) / [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) / [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: インプリメント設計 08 エージェントチームとハーネス<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">親 1 本 + 9 本。開発の仕組み</text>
  <rect x="572" y="327" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="342" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
  <path d="M682,278 H902 A8,8 0 0 1 910,286 V324 C843.9,333 740.1,315 674,324 V286 A8,8 0 0 1 682,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,304 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-03 成果物一覧</text>
  <text x="792.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">要件定義まで 21 / から 24</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V384 C843.9,393 740.1,375 674,384 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-05 図の棚卸し</text>
  <text x="792.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 85 件 / 実装済み 66</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-04 未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 38・確認中 1 / 決定 16</text>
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

---

## 0. 先に結論

要件定義・設計・実装の 3 つのエージェントチームと、それを囲むハーネスの案だ。**全体が案で、決まっていない点は §10 に挙げる。**

1. **チームは 3 つ。間に人の関門を 3 つ置く。** 要件定義チームが要件定義書一式を出し、人（PM・顧客）が承認する。設計チームが基本設計書と **AI 用の設計書（Gherkin のシナリオと詳細の YAML）** を出し、人が承認して凍結する。実装チームが仕様書を読んで開発・テストのループを回し、E2E まで通したところで人がエビデンスを確かめる（[インプリメント設計「BDD のループ」](09-bdd-loop.md)）
2. **チームの構成は、要件定義は PMBOK 第 8 版の 7 つのパフォーマンス領域、設計は特許庁の設計書関連図と C4 モデル・arc42 から引いた**（§4・§5。出典は §12）
3. **要件定義と設計は手元の対話のセッションで、実装は GitHub Actions で回す（実装も G1 は手元で試し、G2 から Actions）。** Claude Code の Agent Teams（複数のセッションが話し合うチーム）は実験的な機能で、対話のセッションでしか作れない（ヘッドレスの `-p` と Agent SDK では作らず、Subagent として動く）。人と話しながら決める要件定義・設計には向き、無人で回す実装には向かない（§3）
4. **hooks と権限は案件リポジトリの設定（`settings.json`）か Plugin の hooks に置き、Subagent の定義には置かない。** 公式ドキュメントでは、プロジェクトの Subagent の定義に書いた hooks は `-p` のセッションでは動かず、Plugin の Subagent では hooks・MCP・権限のモードの項目がそもそも無視される（§7.5・§7.6）
5. **リポジトリは 3 種類**: ハーネス（Plugin）・知識・案件。**仕様書（Gherkin と AI 用の設計書）は案件リポジトリに置き、コードと同じ PR で変える**。AWS のカタログ（S3・Glue Data Catalog・AWS Context）へは、近い将来に GitHub から同期する案（正本を移すかは N44 で未決。§8・§9）

---

## 1. 扱う仕組み

[システムインプリメント設計（親）](../system-implementation-design.md) §3 の仕組みのうち、本書が受け持つもの。実装の工程（L-08 実装・L-09 テスト・L-10 受入判定）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

| # | 仕組み | 本書で書くこと | ほかのサブ設計との分担 |
|---|---|---|---|
| L-02 | 要求ヒアリング | 議事録・チケット・チャットから要望を抜き出す（§4） | — |
| L-03 | 要件定義 | 要件定義チームの構成と出すもの（§4） | — |
| L-04 | 見積もり | 工数・金額の見積もりの案（§4。金額を決めるのは人） | — |
| L-06 | 詳細設計 | 設計チームの構成と出すもの・設計書のつながり（§5） | AI 用の設計書の形はインプリメント設計「BDD のループ」 §3 |
| L-05・L-07 | 基本設計・設計レビュー | 設計チームの中での位置（§5） | 生成と検査の中身は「知識からデータモデル・アプリ構成を作る」 |
| X-01〜X-03・X-07 | Subagent・Skill・ルール・権限 | 3 チームで要る一覧と設定（§7） | 作り方の決まり（命名・粒度・同期）は「AI 駆動開発の環境」 |
| X-09 | 記録と学習 | 実行の記録を残す hooks（§7.6 の H11） | — |

[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)は Subagent・Skill の**作り方の決まり**（命名・粒度・同期）を持ち、本書は**何を作るかの一覧**を持つ。

---

## 2. 全体像 — 3 つのチームと、人の関門

<!-- diagram:a-26 -->

<svg viewBox="0 0 1180 644" role="img" aria-label="3 つのエージェントチームと人の関門（案）。顧客との接点（議事録・チケット・チャット・既存資料・過去案件の知識）を要件定義チームが読み、要件の承認（タグ req/vN）を経て設計チームが読み、設計の承認（仕様書の凍結、タグ spec/vN）を経て実装チームが読む。要件定義と設計は手元の対話のセッションで Agent Teams として、実装は GitHub Actions で Subagent として動く。実装の最後に人がエビデンスを確かめて PR を承認する受入がある。全体をハーネス（CLAUDE.md・ルール・Skill・Subagent・hooks・設定）が囲む。GitHub の案件リポジトリが正本で、docs/01-requirements、docs/02-design と specs、src・tests・infra を置く。AWS は検証環境での E2E とエビデンスの置き場所、近い将来は仕様のカタログ（GitHub から同期）に使う。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a26m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a26a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a26w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a26g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a26c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">3 つのチームと人の関門 — チーム間はファイルとタグで渡す（会話では渡さない）</text>
  <rect x="20" y="44" width="190" height="196" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">顧客との接点</text>
  <text x="32" y="84" font-size="10.5" fill="var(--muted)">議事録</text>
  <text x="32" y="100" font-size="10.5" fill="var(--muted)">チケット</text>
  <text x="32" y="116" font-size="10.5" fill="var(--muted)">（Backlog・GitHub Issues）</text>
  <text x="32" y="132" font-size="10.5" fill="var(--muted)">チャット</text>
  <text x="32" y="148" font-size="10.5" fill="var(--muted)">既存資料</text>
  <text x="32" y="164" font-size="10.5" fill="var(--muted)">過去案件の知識（K9）</text>
  <rect x="250" y="44" width="240" height="196" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="262" y="65" font-size="13" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="262" y="84" font-size="10.5" fill="var(--muted)">リード: PM（Skill req-team）</text>
  <text x="262" y="100" font-size="10.5" fill="var(--muted)">要望の抽出・スコープ・WBS</text>
  <text x="262" y="116" font-size="10.5" fill="var(--muted)">機能・非機能・構成と利用技術</text>
  <text x="262" y="132" font-size="10.5" fill="var(--muted)">PJ 計画・課題とリスク・見積もり</text>
  <text x="262" y="148" font-size="10.5" fill="var(--muted)">レビュー 3 観点</text>
  <text x="262" y="164" font-size="10.5" fill="var(--muted)">出す: docs/01-requirements/</text>
  <text x="478" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">手元・Agent Teams</text>
  <rect x="580" y="44" width="240" height="196" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="592" y="65" font-size="13" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="592" y="84" font-size="10.5" fill="var(--muted)">リード: 設計の担当（design-team）</text>
  <text x="592" y="100" font-size="10.5" fill="var(--muted)">機能・画面・IF・API・データ</text>
  <text x="592" y="116" font-size="10.5" fill="var(--muted)">アーキテクチャ・諸元・モジュール</text>
  <text x="592" y="132" font-size="10.5" fill="var(--muted)">AI 用の設計書（Gherkin・YAML）</text>
  <text x="592" y="148" font-size="10.5" fill="var(--muted)">攻めるレビュー・3 観点</text>
  <text x="592" y="164" font-size="10.5" fill="var(--muted)">出す: docs/02-design/・specs/</text>
  <text x="808" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">手元・Agent Teams</text>
  <rect x="910" y="44" width="250" height="196" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="922" y="65" font-size="13" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="922" y="84" font-size="10.5" fill="var(--muted)">オーケストレーター（build-loop）</text>
  <text x="922" y="100" font-size="10.5" fill="var(--muted)">テストの観点・テストを先に書く</text>
  <text x="922" y="116" font-size="10.5" fill="var(--muted)">実装（仕様書と期待値は直せない）</text>
  <text x="922" y="132" font-size="10.5" fill="var(--muted)">観点別のレビュー・リリース</text>
  <text x="922" y="148" font-size="10.5" fill="var(--muted)">エビデンス・運用の調査</text>
  <text x="922" y="164" font-size="10.5" fill="var(--muted)">出す: src/・tests/・infra/</text>
  <text x="1148" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">Actions・Subagent</text>
  <path d="M210,142 L246,142" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <path d="M490,142 L576,142" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <path d="M820,142 L906,142" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <rect x="500" y="104" width="70" height="76" rx="35.0" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="535.0" y="131.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">要件の</text>
  <text x="535.0" y="146.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="535.0" y="161.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">req/vN</text>
  <rect x="830" y="104" width="70" height="76" rx="35.0" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="865.0" y="131.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">設計の</text>
  <text x="865.0" y="146.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="865.0" y="161.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">spec/vN</text>
  <path d="M1035,240 L1035,260" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <rect x="930" y="264" width="210" height="46" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1035.0" y="283.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">受入: 人がエビデンスを確かめる</text>
  <text x="1035.0" y="298.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">PR を承認（CODEOWNERS）→ リリース</text>
  <rect x="20" y="330" width="1140" height="62" rx="9" fill="color-mix(in srgb,var(--accent2) 7%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="32" y="352" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">ハーネス — 共通の Plugin を版で配り、案件の設定と合わせて 3 チームを囲む</text>
  <text x="32" y="374" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">CLAUDE.md（200 行未満）・ルール（対象パスつき）・Skill・Subagent・hooks H1〜H12（設定か Plugin に置く）・settings.json（権限）・.mcp.json（版を固定）</text>
  <rect x="20" y="410" width="190" height="96" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="431" font-size="13" font-weight="700" fill="var(--text)">GitHub（正本）</text>
  <text x="32" y="450" font-size="10.5" fill="var(--muted)">案件リポジトリ</text>
  <text x="32" y="466" font-size="10.5" fill="var(--muted)">版はタグ</text>
  <text x="32" y="482" font-size="10.5" fill="var(--muted)">承認は CODEOWNERS</text>
  <rect x="250" y="410" width="240" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="262" y="431" font-size="13" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="262" y="450" font-size="10.5" fill="var(--muted)">要件定義書一式（YAML が原本）</text>
  <text x="262" y="466" font-size="10.5" fill="var(--muted)">タグ req/vN（要件の承認）</text>
  <rect x="580" y="410" width="240" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="592" y="431" font-size="13" font-weight="700" fill="var(--text)">docs/02-design/・specs/</text>
  <text x="592" y="450" font-size="10.5" fill="var(--muted)">設計書・Gherkin・詳細の YAML</text>
  <text x="592" y="466" font-size="10.5" fill="var(--muted)">タグ spec/vN（仕様書の凍結）</text>
  <rect x="910" y="410" width="250" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="922" y="431" font-size="13" font-weight="700" fill="var(--text)">src/・tests/・infra/</text>
  <text x="922" y="450" font-size="10.5" fill="var(--muted)">PR と Actions（build-loop・e2e）</text>
  <text x="922" y="466" font-size="10.5" fill="var(--muted)">タグ vX.Y.Z（リリース）</text>
  <path d="M490,458 L576,458" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <text x="533" y="450" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">読む</text>
  <path d="M820,458 L906,458" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <text x="863" y="450" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">読む</text>
  <rect x="20" y="524" width="190" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="32" y="545" font-size="13" font-weight="700" fill="var(--text)">AWS</text>
  <text x="32" y="564" font-size="10.5" fill="var(--muted)">直近と近い将来</text>
  <text x="370" y="566" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">（要件定義では使わない）</text>
  <rect x="580" y="524" width="240" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="592" y="545" font-size="13" font-weight="700" fill="var(--text)">仕様のカタログ（近い将来）</text>
  <text x="592" y="564" font-size="10.5" fill="var(--muted)">S3・Glue の業務文脈・AWS Context</text>
  <text x="592" y="580" font-size="10.5" fill="var(--muted)">GitHub から同期（N44）</text>
  <rect x="910" y="524" width="250" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="922" y="545" font-size="13" font-weight="700" fill="var(--text)">検証環境とエビデンス</text>
  <text x="922" y="564" font-size="10.5" fill="var(--muted)">IaC で作った環境で E2E（OIDC）</text>
  <text x="922" y="580" font-size="10.5" fill="var(--muted)">エビデンスは S3（いまは artifact）</text>
  <path d="M700,506 L700,520" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a26c)"/>
  <path d="M1035,506 L1035,520" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a26c)"/>
  <text x="590" y="628" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。Agent Teams は実験的な機能で、対話のセッションでしか作れない（2026-12-18 に公式ドキュメントで確認）。そのため実装は Actions で Subagent として回す</text>
</svg>

<!-- /diagram:a-26 -->

| | 要件定義チーム | 設計チーム | 実装チーム |
|---|---|---|---|
| 入力 | 顧客との議事録・チケット（Backlog・GitHub Issues）・チャット・既存資料、過去案件の知識（K9） | 承認済みの要件定義書、知識（K1〜K9）、過去案件の設計 | 凍結した仕様書（Gherkin・AI 用の設計書）、基本設計書、知識 |
| 出すもの | 要件定義書一式（§4.3） | 基本設計書一式と AI 用の設計書（§5.3） | コード・テスト・IaC・エビデンス（「BDD のループ」） |
| 動かす場所 | 手元の対話のセッション（Agent Teams） | 手元の対話のセッション（Agent Teams） | GitHub Actions（ヘッドレス。Subagent） |
| 人の関門 | **要件の承認**（PM が顧客と合意。金額は人が決める） | **設計の承認**（仕様書を凍結する。タグを打つ） | **受入**（E2E のエビデンスを人が確かめる） |
| AI が止めて人を呼ぶとき | 顧客の言葉が割れている・決める人がいない | 要件と矛盾する・区分（ゴールデン／個別）の確定 | やり直しの上限・仕様の誤りの疑い・検査を弱めたい（インプリメント設計「BDD のループ」 §4.3） |

**チーム間の受け渡しはファイルとタグで行い、会話では渡さない。** 前のチームの出したものを承認した版（Git のタグ）を、次のチームが読む。チャットの中に仕様を残さないことが、BDD を採る理由でもある（[インプリメント設計「BDD のループ」](09-bdd-loop.md) §2）。

---

## 3. チームの動かし方 — Agent Teams と Subagent の使い分け

2026-12-18 に Claude Code の公式ドキュメント（Agent Teams・Subagent・hooks・ヘッドレス）を curl で取得して確かめたこと:

| 事実 | 設計への効き方 |
|---|---|
| Agent Teams は**実験的**で既定では無効。`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` で有効にする | リポジトリの共有の設定には入れず、要件定義・設計を行う人の手元の設定で有効にする（案） |
| チームメイトを作れるのは**対話のセッションだけ**。`-p` と Agent SDK では作らず、名前を付けた Subagent は普通の Subagent として動く | 無人で回す実装のループ（Actions）は Subagent で組む |
| 1 セッションに 1 チーム。**チームの入れ子は不可**。リードは固定 | 3 チームを 1 セッションにまとめない。チームごとにセッションを分ける |
| チームメイトは共有のタスク一覧で仕事を取り、直接メッセージを送り合う。トークンは Subagent より多く使う | 観点の違う意見をぶつける場面（要件の抜け、設計の矛盾）に使う。順番に進む作業は Subagent で足りる |
| Subagent の定義をチームメイトに使える。ただしチームメイトに効くのは定義の一部で、`skills` は効かない。`disallowedTools` は in-process 表示（全員が 1 つの端末の中で動く既定の表示）のチームメイトだけに効き、`mcpServers` は in-process では無視される | **同じ Subagent の定義を、手元ではチームメイト、Actions では Subagent として使い回す。** 要件定義・設計のチームは **in-process 表示で動かす**。Skill と MCP は定義ではなく案件リポジトリの設定から読ませる（§7.5） |
| チームメイトの数に上限は無いが、トークンは人数に比例し、調整の手間も増える。**まず 3〜5 人から始める**よう勧めている | §4・§5 のメンバーは役割の定義（Subagent）で、**一度に立てるのは段階ごとに 3〜5 人**にする（§4.4・§5.5） |
| `TeammateIdle`・`TaskCreated`・`TaskCompleted` の hooks で、終了コード 2 を返すと完了を止めて差し戻せる | 「成果物が無いのに完了」を止める品質ゲートにする（§7.6） |

| チーム | 動かし方（案） | 理由 |
|---|---|---|
| 要件定義 | 手元。PM が話すセッションをリードにし、§4.2 のメンバーをチームメイトにする | 顧客の言葉の解釈に人の判断が要る。観点の違う担当が互いの抜けを指摘し合う場面が多い |
| 設計 | 手元。設計の担当が話すセッションをリードにし、§5.2 のメンバーをチームメイトにする | IF・データ・画面が互いに食い違いやすく、担当どうしの突き合わせが要る |
| 実装 | G1 は手元のセッションで試し、G2 から GitHub Actions（claude-code-action・ヘッドレス）。オーケストレーターの Skill が Subagent を順に呼ぶ（インプリメント設計「BDD のループ」 §8） | 無人で何周も回す。ヘッドレスでは Agent Teams が作れない。並列は G3 で複数のランナーに分ける |

Agent Teams を使わなくても、**同じ Subagent の定義を Subagent として呼べば同じ形で動く**（Agent Teams は実験的なので、使えないときの逃げ道として残す）。

---

## 4. 要件定義チーム

<!-- diagram:a-30 -->

<svg viewBox="0 0 1180 530" role="img" aria-label="要件定義チームの構成（案）。入力は議事録（伏せ字で）・チケット・チャット・既存資料・過去案件の型。リードは PM のセッションと Skill req-team。メンバーは PMBOK 第 8 版の領域から引いた 6 つ: req-elicitor（要望を出典つきで抜き出す、スコープ）、stakeholder-analyst（ステークホルダー）、scope-analyst（スコープと WBS・未決）、pm-planner（PJ 計画書・日程、ガバナンス・スケジュール・資源）、risk-manager（課題とリスク）、estimator（工数・金額の見積もりの案、ファイナンス）。SIer の要件定義に固有の 3 つ: fr-analyst（機能要件）、nfr-analyst（非機能要件、非機能要求グレード）、system-architect（構成と利用技術）。req-reviewer が 3 観点で採点する。出すものは要件定義書一式 11 種で、人（PM と顧客）が承認してタグ req/vN を打ち、設計チームへ渡す。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a30m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a30a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a30w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a30g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a30c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">要件定義チーム — PMBOK 第 8 版の 7 つのパフォーマンス領域と、SIer の要件定義に固有の担当</text>
  <rect x="20" y="112" width="180" height="198" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="133" font-size="13" font-weight="700" fill="var(--text)">入力</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">議事録（伏せ字で）</text>
  <text x="32" y="168" font-size="10.5" fill="var(--muted)">チケット</text>
  <text x="32" y="184" font-size="10.5" fill="var(--muted)">（Backlog・GitHub）</text>
  <text x="32" y="200" font-size="10.5" fill="var(--muted)">チャット</text>
  <text x="32" y="216" font-size="10.5" fill="var(--muted)">既存資料</text>
  <text x="32" y="232" font-size="10.5" fill="var(--muted)">過去案件の型（K9）</text>
  <rect x="240" y="44" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="252" y="65" font-size="13" font-weight="700" fill="var(--text)">リード: PM のセッション + Skill req-team</text>
  <text x="252" y="84" font-size="10.5" fill="var(--muted)">計画・割り振り・突き合わせ。顧客に聞くことをまとめる</text>
  <rect x="240" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">req-elicitor</text>
  <text x="252" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">要望を抜き出す</text>
  <text x="252" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">出典つきの要望一覧（RQ）</text>
  <text x="252" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: スコープ（引き出し）</text>
  <rect x="445" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">stakeholder-analyst</text>
  <text x="457" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">ステークホルダー</text>
  <text x="457" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">決める人・関心・会議体</text>
  <text x="457" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ステークホルダー</text>
  <rect x="650" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">scope-analyst</text>
  <text x="662" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">スコープと WBS</text>
  <text x="662" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">対象・対象外・未決（Q）</text>
  <text x="662" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: スコープ（定義・構造）</text>
  <rect x="240" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">pm-planner</text>
  <text x="252" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">PJ 計画書・日程</text>
  <text x="252" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">体制・会議体・変更管理</text>
  <text x="252" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ガバナンス・日程・資源</text>
  <rect x="445" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">risk-manager</text>
  <text x="457" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">課題とリスク</text>
  <text x="457" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">影響・対応・期限・持ち主</text>
  <text x="457" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: リスク</text>
  <rect x="650" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">estimator</text>
  <text x="662" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">見積もり（案）</text>
  <text x="662" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">工数・金額。過去案件が根拠</text>
  <text x="662" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ファイナンス</text>
  <rect x="240" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="240" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="252" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">fr-analyst</text>
  <text x="252" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">機能要件</text>
  <text x="252" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">業務フロー・機能・ルール・帳票</text>
  <text x="252" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有</text>
  <rect x="445" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="445" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="457" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">nfr-analyst</text>
  <text x="457" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">非機能要件</text>
  <text x="457" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">非機能要求グレードの大項目</text>
  <text x="457" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有（IPA）</text>
  <rect x="650" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="650" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="662" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="662" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">構成と利用技術</text>
  <text x="662" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">ハード・OS・ミドル・ソフト</text>
  <text x="662" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有</text>
  <path d="M200,196 L236,196" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <path d="M540,98 L540,108" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <rect x="240" y="410" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="252" y="431" font-size="13" font-weight="700" fill="var(--text)">req-reviewer ×3（新しい文脈で採点）</text>
  <text x="252" y="450" font-size="10.5" fill="var(--muted)">網羅・整合・顧客の言葉との対応。0.85 未満なら 1 回だけ直す</text>
  <path d="M540,394 L540,406" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <rect x="880" y="44" width="280" height="250" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="892" y="65" font-size="13" font-weight="700" fill="var(--text)">出すもの（docs/01-requirements/）</text>
  <text x="892" y="84" font-size="10.5" fill="var(--muted)">要望一覧（RQ）</text>
  <text x="892" y="100" font-size="10.5" fill="var(--muted)">スコープ定義</text>
  <text x="892" y="116" font-size="10.5" fill="var(--muted)">未決の一覧（Q）</text>
  <text x="892" y="132" font-size="10.5" fill="var(--muted)">ステークホルダー一覧・会議体</text>
  <text x="892" y="148" font-size="10.5" fill="var(--muted)">WBS・スケジュール</text>
  <text x="892" y="164" font-size="10.5" fill="var(--muted)">課題・リスク管理表（IS・RK）</text>
  <text x="892" y="180" font-size="10.5" fill="var(--muted)">PJ 計画書</text>
  <text x="892" y="196" font-size="10.5" fill="var(--muted)">機能要件（BP・FN）</text>
  <text x="892" y="212" font-size="10.5" fill="var(--muted)">非機能要件（NF）</text>
  <text x="892" y="228" font-size="10.5" fill="var(--muted)">構成の全体イメージ・利用技術</text>
  <text x="892" y="244" font-size="10.5" fill="var(--muted)">見積もり（工数・金額）</text>
  <path d="M840,250 L876,250" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <path d="M1020,294 L1020,308" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a30w)"/>
  <rect x="880" y="312" width="280" height="70" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1020.0" y="336.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">要件の承認（人）</text>
  <text x="1020.0" y="351.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">PM が顧客と読み合わせて合意</text>
  <text x="1020.0" y="366.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">金額は人が決める → タグ req/vN</text>
  <path d="M1020,382 L1020,420" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a30w)"/>
  <text x="1020" y="438" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">設計チームへ（req/vN を読む）</text>
  <text x="20" y="494" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">青 = PMBOK ガイド第 8 版（2025）の 7 つのパフォーマンス領域（ガバナンス・スコープ・スケジュール・ファイナンス・ステークホルダー・資源・リスク）から引いた担当。緑 = PMBOK に無く、SIer の要件定義に固有の担当</text>
  <text x="20" y="514" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）。領域とプロセスの名前は二次情報で確認し、PMI の原文では確かめていない。全体が案</text>
</svg>

<!-- /diagram:a-30 -->

### 4.1 PMBOK 第 8 版から引いた構成

PMBOK ガイド第 8 版（2025）は、**6 つの原則と 7 つのパフォーマンス領域**（ガバナンス・スコープ・スケジュール・ファイナンス・ステークホルダー・資源・リスク）を持ち、**40 のプロセス**を領域の中に置いた（第 7 版で外した具体のプロセスを戻した）。**領域の名前と 40 のプロセスは二次情報**（PMI の公式ページは自動取得を拒んだ。§12）で、PMI の原文では確かめていない（確認事項一覧の AI-08-1）。

| パフォーマンス領域（第 8 版） | 要件定義で効くプロセス（二次情報の名前） | 受け持つメンバー（§4.2） |
|---|---|---|
| ガバナンス | 立ち上げ（Initiate Project or Phase）・計画の統合（Integrate and Align Project Plans）・調達の方針（Plan Sourcing Strategy） | `pm-planner` |
| スコープ | 要求の引き出しと分析（Elicit and Analyze Requirements）・スコープの定義・スコープの構造（WBS の後継） | `req-elicitor`・`scope-analyst` |
| スケジュール | スケジュールの作成（作業の定義・順序・期間の見積もりを 1 つに統合） | `pm-planner` |
| ファイナンス | コストの見積もり・予算の作成 | `estimator` |
| ステークホルダー | ステークホルダーの特定・関与の計画・コミュニケーションの管理 | `stakeholder-analyst` |
| 資源 | 体制・要員（チームと物的資源） | `pm-planner` |
| リスク | リスクの特定・分析（定性と定量を 1 つに）・対応の計画 | `risk-manager` |

**PMBOK に無い、SIer の要件定義に固有のもの**（機能要件・非機能要件・システム構成の全体像・利用技術）は、`fr-analyst`・`nfr-analyst`・`system-architect` が受け持つ。非機能要件は IPA の非機能要求グレードの大項目（可用性・性能拡張性・運用保守性・移行性・セキュリティ・システム環境とエコロジー）で漏れを見る案だ（確認事項一覧の AI-08-2）。

### 4.2 メンバー

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（PM のセッション + Skill `req-team`） | 計画を立て、チームメイトに割り振り、出したものを突き合わせる。顧客に聞くことをまとめる | `/company` の秘書が近い |
| `req-elicitor` | 議事録・チケット・チャットから要望を抜き出し、**出典（どの議事録の何行目・どのチケット）**を付けて要望一覧にする。言い方の割れと、決まっていないことを分ける | 無し |
| `stakeholder-analyst` | ステークホルダー一覧（誰が何を決め、何に関心があるか）・会議体・コミュニケーション計画 | 無し |
| `scope-analyst` | 要望を対象・対象外・**プレースホルダ（決まっていないこと）**に分ける。WBS（スコープの構造） | `project-manager` の一部 |
| `fr-analyst` | 機能要件: 業務フロー（現状と将来）・機能一覧・業務ルール・帳票・外部 IF の候補 | 無し |
| `nfr-analyst` | 非機能要件: 可用性・性能・運用・移行・セキュリティ・環境の要求と目標値 | 無し |
| `system-architect` | システム構成の全体イメージ・利用技術（ハード・OS・ミドルウェア・ソフトウェア）と選んだ理由 | あり（`.claude/agents/`） |
| `pm-planner` | PJ 計画書（目的・体制・日程・会議体・成果物・変更管理）・スケジュール | `project-manager` を直して使う |
| `risk-manager` | 課題・リスク管理表（影響・確からしさ・対応・期限・持ち主） | 無し |
| `estimator` | 工数・金額の見積もり。**過去案件の型（K9）を項目で引いて根拠にする**（使ってよい範囲は N31 で未決。似た文の検索はしない。[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.3）。金額は案で、決めるのは人 | 無し |
| `req-reviewer`（観点ごとに 3 つ） | 新しい文脈で採点する。観点は「網羅（要望が要件のどこに入ったか）」「整合（文書どうしの食い違い）」「顧客の言葉との対応（言い換えで意味が変わっていないか）」 | `/company-erp` の L2 と同じ形 |

### 4.3 出すもの（要件定義書一式）

置き場所は案件リポジトリの `docs/01-requirements/`（§8.2）。**1 件ずつ ID を付け、次のチームが ID で引けるようにする。**

| 出すもの | 中身 | ID の付け方（案） | 書くメンバー |
|---|---|---|---|
| 要望一覧 | 要望・出典・要望を出した人・扱い（要件にした／対象外／未決） | `RQ-001` | `req-elicitor` |
| スコープ定義 | 対象・対象外・前提・制約 | — | `scope-analyst` |
| 未決の一覧（プレースホルダ） | 決まっていないこと・決める人・期限・止まるもの | `Q-NN`（本案件の未決事項台帳と同じ形） | `scope-analyst` |
| ステークホルダー一覧・会議体 | 決める人・関心・連絡の頻度 | — | `stakeholder-analyst` |
| WBS・スケジュール | 作業の分解と日程 | WBS 番号（本リポジトリの WBS の拡張スキーマと同じ形） | `scope-analyst`・`pm-planner` |
| 課題・リスク管理表 | 課題とリスク・影響・対応・期限 | `IS-NN`・`RK-NN` | `risk-manager` |
| PJ 計画書 | 目的・体制・日程・会議体・成果物・変更管理 | — | `pm-planner` |
| 機能要件 | 業務フロー（BPMN）・機能一覧・業務ルール・帳票・外部 IF の候補 | 業務 `BP-NN`・機能 `FN-NNN` | `fr-analyst` |
| 非機能要件 | 大項目ごとの要求と目標値 | `NF-NN` | `nfr-analyst` |
| システム構成の全体イメージ・利用技術 | 構成図・ハード・OS・ミドル・ソフトと理由 | — | `system-architect` |
| 見積もり | 工数（WBS ごと）・金額・前提・根拠にした過去案件 | — | `estimator` |

**業務 ID・機能 ID は設計チームがそのまま使う**（§5.4 の設計書のつながりの根）。

### 4.4 流れ

1. PM が Issue（案件の入力。K7）を立て、Skill `req-team` を起動する
2. `req-elicitor` が入力を読み、要望一覧を作る。**顧客名・個人の名前は伏せて取り込む**（§10 の N45）
3. リードが段階ごとにチームメイトを 3〜5 人立てる（案）: 段 1 は `req-elicitor`・`stakeholder-analyst`・`scope-analyst`（何を作るか）、段 2 は `fr-analyst`・`nfr-analyst`・`system-architect`（要件と構成）、段 3 は `pm-planner`・`risk-manager`・`estimator`（計画・リスク・見積もり）。メンバーは互いの出したものを読み、食い違いをメッセージで指摘する
4. `req-reviewer` が 3 観点で採点する。0.85 未満なら 1 回だけ直す（本リポジトリの L2 と同じ決まり）
5. PM が顧客と読み合わせ、承認したら要件のタグ（`req/v1` など）を打つ。**承認していない版を設計チームは読まない**

---

## 5. 設計チーム

<!-- diagram:a-31 -->

<svg viewBox="0 0 1180 530" role="img" aria-label="設計チームの構成（案）。入力は承認済みの要件（req/vN）・知識・過去案件の設計・プロダクトの標準。リードは設計の担当と Skill design-team。先に system-architect が C4 のコンテナ図・配置・ADR・諸元を出す。並行して data-architect（エンティティ・ER・CRUD・DDL 案）、module-designer（モジュール構成と主要なクラス）、function-designer（機能一覧・機能設計書・バッチ）、ux-designer（画面一覧・遷移図・画面設計書・帳票）、interface-designer（外部 IF・API・データフロー）が書く。そのあと spec-writer が Gherkin のシナリオと詳細の YAML を書き、spec-challenger が攻める。Skill trace-check が要件から機能・画面・API・データへの ID のつながりを検査する。担当は特許庁の設計書関連図、C4 モデル、arc42 と、BDD の記事（Cucumber・O'Reilly Radar）から引いた。design-reviewer が 3 観点で採点し、人が承認して仕様書を凍結（タグ spec/vN）し、実装チームへ渡す。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a31m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a31a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a31w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a31g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a31c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">設計チーム — 特許庁の設計書関連図・C4 モデル・arc42、BDD の記事から引いた担当</text>
  <rect x="20" y="112" width="180" height="198" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="133" font-size="13" font-weight="700" fill="var(--text)">入力</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">承認済みの要件</text>
  <text x="32" y="168" font-size="10.5" fill="var(--muted)">（タグ req/vN）</text>
  <text x="32" y="184" font-size="10.5" fill="var(--muted)">知識（K1〜K9）</text>
  <text x="32" y="200" font-size="10.5" fill="var(--muted)">過去案件の設計</text>
  <text x="32" y="216" font-size="10.5" fill="var(--muted)">プロダクトの標準</text>
  <rect x="240" y="44" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="252" y="65" font-size="13" font-weight="700" fill="var(--text)">リード: 設計の担当 + Skill design-team</text>
  <text x="252" y="84" font-size="10.5" fill="var(--muted)">要件の版を固定して読む。割り振り、ID のつながりを検査する</text>
  <rect x="240" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="252" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">アーキテクチャと諸元</text>
  <text x="252" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">C4 のコンテナ図・配置・ADR</text>
  <text x="252" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">C4・arc42（横断の概念）</text>
  <circle cx="416" cy="127" r="9" fill="var(--accent2)"/><text x="416" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">1</text>
  <rect x="445" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">data-architect</text>
  <text x="457" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">データ設計</text>
  <text x="457" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">エンティティ・ER・CRUD・DDL 案</text>
  <text x="457" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">特許庁: エンティティ一覧・定義</text>
  <circle cx="621" cy="127" r="9" fill="var(--accent2)"/><text x="621" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="650" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">module-designer</text>
  <text x="662" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">モジュール構成とクラス</text>
  <text x="662" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">層・依存の向き・主要なクラス</text>
  <text x="662" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">arc42: ビルディングブロック</text>
  <circle cx="826" cy="127" r="9" fill="var(--accent2)"/><text x="826" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="240" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="240" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="252" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">function-designer</text>
  <text x="252" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">機能とバッチ</text>
  <text x="252" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能一覧・機能設計書・バッチ</text>
  <text x="252" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 機能一覧・バッチ一覧</text>
  <circle cx="416" cy="221" r="9" fill="var(--text)"/><text x="416" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="445" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="445" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="457" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">ux-designer</text>
  <text x="457" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">画面と帳票（UI/UX）</text>
  <text x="457" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">画面一覧・遷移図・画面設計書</text>
  <text x="457" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 画面一覧・遷移図</text>
  <circle cx="621" cy="221" r="9" fill="var(--text)"/><text x="621" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="650" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="650" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="662" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">interface-designer</text>
  <text x="662" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">IF と API・入出力</text>
  <text x="662" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">外部 IF・API・データフロー</text>
  <text x="662" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 外部 IF・サービス IF</text>
  <circle cx="826" cy="221" r="9" fill="var(--text)"/><text x="826" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="240" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="240" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="252" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">spec-writer</text>
  <text x="252" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">AI 用の設計書</text>
  <text x="252" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">Gherkin のシナリオと詳細 YAML</text>
  <text x="252" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">BDD（発見・定式化・自動化）</text>
  <circle cx="416" cy="315" r="9" fill="var(--accent)"/><text x="416" y="318.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="445" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="445" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="457" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">spec-challenger</text>
  <text x="457" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">仕様を攻める</text>
  <text x="457" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">抜け・矛盾・テストできない書き方</text>
  <text x="457" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">O'Reilly: 下書き → 攻める → 人</text>
  <circle cx="621" cy="315" r="9" fill="var(--accent)"/><text x="621" y="318.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="650" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--muted) 6%,var(--bg2))" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4"/>
  <rect x="650" y="308" width="3.5" height="68" rx="1.5" fill="var(--muted)"/>
  <text x="662" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">trace-check（Skill）</text>
  <text x="662" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">ID のつながりの検査</text>
  <text x="662" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">要件 → 機能 → 画面・API → データ</text>
  <text x="662" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--muted)">特許庁: ID と外部キー</text>
  <path d="M200,196 L236,196" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <path d="M540,98 L540,108" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <rect x="240" y="410" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="252" y="431" font-size="13" font-weight="700" fill="var(--text)">design-reviewer ×3（新しい文脈で採点）</text>
  <text x="252" y="450" font-size="10.5" fill="var(--muted)">データ・セキュリティ・テストのしやすさの観点。0.85 未満なら 1 回だけ直す</text>
  <path d="M540,394 L540,406" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <rect x="880" y="44" width="280" height="250" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="892" y="65" font-size="13" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="892" y="84" font-size="10.5" fill="var(--muted)">docs/02-design/（人が読む・YAML が原本）</text>
  <text x="892" y="100" font-size="10.5" fill="var(--muted)">  機能一覧・機能設計書（FN）・バッチ（BT）</text>
  <text x="892" y="116" font-size="10.5" fill="var(--muted)">  画面一覧・遷移図・画面設計書（SC）・帳票</text>
  <text x="892" y="132" font-size="10.5" fill="var(--muted)">  外部 IF（IF）・API（API）・データフロー</text>
  <text x="892" y="148" font-size="10.5" fill="var(--muted)">  エンティティ・ER・CRUD マトリックス</text>
  <text x="892" y="164" font-size="10.5" fill="var(--muted)">  アーキテクチャ・ADR・諸元</text>
  <text x="892" y="180" font-size="10.5" fill="var(--muted)">  モジュール構成・クラス（MD）</text>
  <text x="892" y="196" font-size="10.5" fill="var(--muted)">specs/（AI 用の設計書）</text>
  <text x="892" y="212" font-size="10.5" fill="var(--muted)">  features/ … Gherkin（要件 ID のタグ）</text>
  <text x="892" y="228" font-size="10.5" fill="var(--muted)">  design/ … 画面・API・データ・ルール</text>
  <path d="M840,250 L876,250" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <path d="M1020,294 L1020,308" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a31w)"/>
  <rect x="880" y="312" width="280" height="70" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1020.0" y="336.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">設計の承認（人）</text>
  <text x="1020.0" y="351.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">設計の担当・PM・業務の担当</text>
  <text x="1020.0" y="366.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">仕様書を凍結 → タグ spec/vN</text>
  <path d="M1020,382 L1020,420" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a31w)"/>
  <text x="1020" y="438" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">実装チームへ（spec/vN を読む）</text>
  <text x="20" y="494" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">番号は書く順: 1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあとで書く。青 = 構造とデータ、無彩色 = 機能・画面・IF、緑 = AI 用の設計書。点線 = Skill（メンバーではない）</text>
  <text x="20" y="514" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">クラス設計は、モジュールの境界・依存の向き・業務の言葉と対応する主要なクラスまでを設計で決め、細かいクラス図はコードから生成して検査に使う（案）</text>
</svg>

<!-- /diagram:a-31 -->

### 5.1 設計書の種類を何から引いたか

| 出典 | 引いたもの |
|---|---|
| 特許庁「システム構築の各工程における成果物」の設計書関連図（様式案 1） | 業務フロー図 → 機能一覧 → 機能設計書、画面一覧 → 画面遷移図 → 画面設計書、外部インタフェース一覧、サービスインタフェース一覧、バッチ一覧、CRUD マトリックス、エンティティ一覧 → エンティティ定義書、概念 ER 図。**設計書どうしを ID（主キー・外部キー）でつなぐ**考え方 |
| C4 モデル（Simon Brown） | ソフトウェアシステム → コンテナ → コンポーネント → コードの 4 段の抽象と、それぞれの図（システムコンテキスト・コンテナ・コンポーネント・コード）、配置図 |
| arc42（12 章） | 導入と目標・制約・コンテキスト・解決の方針・**ビルディングブロック（ソースコードの構造とモジュール分割）**・実行時の動き・配置・横断的な概念・決定（ADR）・品質の要求・リスク・用語 |

様式案は特許庁自身が「様式や関連性を規定するものではない」と断っている。**本書は ID でつなぐ考え方を借り、項目は GrowthNow の台帳（K3）に合わせる。**

### 5.2 メンバー

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（設計の担当のセッション + Skill `design-team`） | 要件の版を固定して読み、割り振り、設計書のつながり（§5.4）を検査する | 無し |
| `function-designer` | 機能一覧・機能設計書（入力・処理・出力）・バッチ一覧 | 無し |
| `ux-designer` | 画面一覧・画面遷移図・画面設計書（レイアウト・項目・動き）・帳票・UI の標準（[インプリメント設計「プロダクトの標準」](05-product-standards.md)） | `frontend-developer` の一部 |
| `interface-designer` | 外部 IF 一覧・IF 定義（方向・方式・頻度・項目）・API 一覧（サービス IF）・**データの入出力**（データフロー） | 無し |
| `data-architect` | データ設計: エンティティ一覧・定義・ER 図・CRUD マトリックス・DDL 案。台帳の差分として出す（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の `model-gen`） | あり |
| `system-architect` | アーキテクチャ: C4 のコンテキスト・コンテナ図、配置、横断的な概念（認証・ログ・テナント）、ADR、**諸元**（件数・データ量・性能の目標とサイジング） | あり |
| `module-designer` | **モジュール構成**（C4 のコンポーネント・arc42 のビルディングブロック。層・パッケージ・依存の向き）と**クラス設計**（集約・エンティティ・値オブジェクトなど主要なドメインのクラス） | 無し |
| `spec-writer` | AI 用の設計書: Gherkin のシナリオと詳細の YAML（BDD の担当。出典は Cucumber と O'Reilly Radar。[インプリメント設計「BDD のループ」](09-bdd-loop.md) §3） | 無し |
| `spec-challenger` | 仕様の案を別の役割で攻める: 抜け・矛盾・テストできない書き方・要件 ID との対応漏れ | 無し |
| `design-reviewer`（観点ごとに 3 つ） | データ・セキュリティ・テストのしやすさの観点で採点する | `/company-erp` の L2 と同じ形 |

**クラス設計の扱い（案）**: 細かいクラス図を設計書として先に書くと、AI がコードを書いた時点で食い違う。**設計で決めるのはモジュールの境界・依存の向き・主要なドメインのクラス（業務の言葉と対応するもの）まで**とし、細かいクラス図はコードから生成して、決まりに合っているかの検査に使う。

`spec-writer` と `spec-challenger` を分けたのは、O'Reilly Radar の記事が「AI が下書きし、別の AI が攻めてレビューし、人が承認した仕様」を勧めているためだ（§12）。

### 5.3 出すもの（基本設計書一式と AI 用の設計書）

置き場所は `docs/02-design/`（人が読む設計書）と `specs/`（AI 用の設計書）。**人が読む設計書も YAML を原本にし、Markdown・HTML・Excel はそこから書き出す**（[インプリメント設計「ドキュメント生成」](06-docs-generation.md)）。

| 出すもの | 中身 | ID | 書くメンバー |
|---|---|---|---|
| 機能一覧・機能設計書 | 機能・入力・処理・出力・業務ルール | `FN-NNN`（要件から引き継ぐ） | `function-designer` |
| バッチ一覧 | 起動・周期・入出力 | `BT-NN` | `function-designer` |
| 画面一覧・画面遷移図・画面設計書 | 画面・遷移・レイアウト・項目・入力チェック | `SC-NNN` | `ux-designer` |
| 帳票一覧・帳票設計書 | 帳票・項目・出力の契機 | `RP-NN` | `ux-designer` |
| 外部 IF 一覧・IF 定義 | 相手・方向・方式・頻度・項目 | `IF-NN` | `interface-designer` |
| API 一覧・API 定義 | エンドポイント・入出力・エラー（OpenAPI） | `API-NNN` | `interface-designer` |
| データフロー（データの入出力） | どこから入り、どこへ出るか | — | `interface-designer` |
| エンティティ一覧・定義・ER 図・CRUD マトリックス | 台帳の差分・属性・型・制約・機能との CRUD | エンティティ ID（台帳 K3） | `data-architect` |
| アーキテクチャ | C4 のコンテキスト・コンテナ図、配置、横断的な概念、ADR | `ADR-NNN` | `system-architect` |
| 諸元 | 件数・データ量・同時接続・応答時間の目標とサイジング | — | `system-architect` |
| モジュール構成・クラス設計 | 層・パッケージ・依存の向き・主要なドメインのクラス | `MD-NN` | `module-designer` |
| **AI 用の設計書** | Gherkin のシナリオ（`specs/features/`）と詳細の YAML（`specs/design/`） | シナリオに要件 ID のタグ | `spec-writer` |

### 5.4 設計書のつながりを ID で検査する

<!-- diagram:a-29 -->

<svg viewBox="0 0 1180 496" role="img" aria-label="設計書のつながり（案）。要望一覧（RQ）と業務フロー（BP）から機能一覧（FN）がつながり、機能 ID を画面一覧・画面設計書（SC）、API 一覧・定義、バッチ一覧（BT）、外部 IF 一覧（IF）が外部キーで持つ。CRUD マトリックスが機能とエンティティ（台帳 K3）をつなぎ、画面の項目と IF の項目はエンティティの属性を指す。シナリオ（*.feature）は要件 ID のタグで要望と機能を指し、テストと結果はシナリオを指す。trace-check の検査は、要望が機能につながらない・機能に画面や API が無い・項目が属性に無い・要件にシナリオが無いを見つける。特許庁の設計書関連図（様式案 1）の考え方を借りた。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a29m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a29a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a29w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a29g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a29c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">設計書のつながり — 一覧は 1 行を ID で特定し、ほかの設計書はその ID を外部キーで持つ</text>
  <rect x="20" y="60" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="20" y="60" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent) 18%,var(--bg2))"/>
  <text x="30" y="77" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">要望一覧（要件定義）</text>
  <text x="30" y="100" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">RQ-001 要望・出典</text>
  <text x="30" y="116" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">扱い（要件にした／対象外）</text>
  <rect x="20" y="190" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="20" y="190" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent) 18%,var(--bg2))"/>
  <text x="30" y="207" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">業務フロー（BPMN）</text>
  <text x="30" y="230" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">BP-NN 業務</text>
  <text x="30" y="246" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">要望 ID（FK）</text>
  <rect x="270" y="120" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="270" y="120" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="280" y="137" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">機能一覧</text>
  <text x="280" y="160" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">FN-NNN 機能</text>
  <text x="280" y="176" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">業務 ID（FK）・要望 ID（FK）</text>
  <rect x="520" y="48" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="48" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="65" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">画面一覧・画面設計書</text>
  <text x="530" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">SC-NNN 画面</text>
  <text x="530" y="104" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・画面の項目</text>
  <rect x="520" y="140" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="140" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="157" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">API 一覧・API 定義</text>
  <text x="530" y="180" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">API-NNN エンドポイント</text>
  <text x="530" y="196" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・入出力の項目</text>
  <rect x="520" y="232" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="232" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="249" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">バッチ一覧</text>
  <text x="530" y="272" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">BT-NN バッチ</text>
  <text x="530" y="288" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・入出力</text>
  <rect x="770" y="140" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.5"/>
  <rect x="770" y="140" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--ok) 18%,var(--bg2))"/>
  <text x="780" y="157" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">CRUD マトリックス</text>
  <text x="780" y="180" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">機能 ID × エンティティ ID</text>
  <text x="780" y="196" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">C / R / U / D</text>
  <rect x="770" y="262" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="770" y="262" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="780" y="279" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">外部 IF 一覧・IF 定義</text>
  <text x="780" y="302" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">IF-NN 相手・方向・方式</text>
  <text x="780" y="318" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・項目の行き先</text>
  <rect x="970" y="60" width="190" height="60" rx="7" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.5"/>
  <rect x="970" y="60" width="190" height="24" rx="7" fill="color-mix(in srgb,var(--ok) 18%,var(--bg2))"/>
  <text x="980" y="77" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">エンティティ一覧・定義</text>
  <text x="980" y="100" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">エンティティ ID（台帳 K3）</text>
  <text x="980" y="116" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">属性・型・制約</text>
  <rect x="270" y="350" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.5"/>
  <rect x="270" y="350" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/>
  <text x="280" y="367" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">シナリオ（*.feature）</text>
  <text x="280" y="390" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Scenario（要件 ID のタグ）</text>
  <text x="280" y="406" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">@RQ・@FN（FK）</text>
  <rect x="520" y="350" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.5"/>
  <rect x="520" y="350" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/>
  <text x="530" y="367" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">テストと結果</text>
  <text x="530" y="390" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">テスト（tests/）</text>
  <text x="530" y="406" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">シナリオ（FK）・結果</text>
  <path d="M120,190 L120,124" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M270,160 L224,100" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M270,175 L224,225" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,80 L474,150" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,170 L474,170" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,260 L474,190" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M770,172 L724,172" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M970,172 L970,124" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <path d="M970,124 H974" stroke="none"/>
  <path d="M870,140 L966,100" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <path d="M870,262 L870,212" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <text x="878" y="242" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">項目の行き先</text>
  <path d="M720,64 L966,76" fill="none" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a29g)"/>
  <text x="845" y="60" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">画面の項目 = 属性</text>
  <path d="M370,350 L370,172" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <path d="M270,392 L240,392 L240,84 L224,84" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <path d="M520,380 L474,380" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <rect x="770" y="340" width="390" height="112" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="782" y="361" font-size="13" font-weight="700" fill="var(--text)">検査（trace-check の案）</text>
  <text x="782" y="380" font-size="10.5" fill="var(--muted)">要件にした要望が、どの機能にもつながっていない</text>
  <text x="782" y="396" font-size="10.5" fill="var(--muted)">機能に画面・API・バッチのどれもつながっていない</text>
  <text x="782" y="412" font-size="10.5" fill="var(--muted)">画面・API の項目がエンティティの属性に無い</text>
  <text x="782" y="428" font-size="10.5" fill="var(--muted)">要件に受け入れのシナリオが 1 本も無い</text>
  <text x="590" y="480" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">矢印 = 外部キー（矢印の元が、先の ID を持つ）。特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）</text>
</svg>

<!-- /diagram:a-29 -->

特許庁の様式案と同じく、**一覧の設計書は 1 行を ID で特定し、ほかの設計書はその ID を外部キーとして持つ**。YAML にしておけば、つながりを機械で検査できる（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の検査 V1〜V8 に足す案）。

| 検査（案） | 落ちるとき |
|---|---|
| 要件 → 機能 | 要望一覧で「要件にした」の行が、どの機能にもつながっていない |
| 機能 → 画面・バッチ・API | 機能に、画面・バッチ・API のどれもつながっていない |
| 機能 → エンティティ（CRUD） | 機能が使うエンティティが CRUD マトリックスに無い。誰も作らない（C の無い）エンティティがある |
| 画面・API → エンティティ | 画面の項目・API の項目が、エンティティの属性に無い |
| 外部 IF → エンティティ | IF の項目の行き先が無い |
| 要件 → シナリオ | 機能要件・非機能要件に、受け入れのシナリオ（要件 ID のタグ）が 1 本も無い |

### 5.5 流れ

1. 設計の担当が要件のタグを指定して Skill `design-team` を起動する
2. `system-architect` が先に C4 のコンテナ図と横断的な概念を出す（ほかのメンバーの前提になる）
3. 残りのメンバーが並行して書く。一度に立てるのは 3〜5 人（案）: 段 1 は `data-architect`・`module-designer`・`interface-designer`（データと構造）、段 2 は `function-designer`・`ux-designer`（機能と画面）。食い違いはメッセージで指摘し合う（Agent Teams を使う理由）
4. リードが §5.4 の検査を回し、`spec-writer` が AI 用の設計書を書き、`spec-challenger` が攻める
5. `design-reviewer` が採点する。人（設計の担当・PM・業務の担当）が承認し、**設計のタグ（`spec/v1` など）を打って仕様書を凍結する**

---

## 6. 実装チーム

実装チームは、凍結した仕様書を読んで BDD のループを回す。ループの中身（順番・止める条件・エビデンス）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

<!-- diagram:a-27 -->

<svg viewBox="0 0 1180 516" role="img" aria-label="BDD のループ（案）。実装チームが GitHub Actions で回す。1 読む: Issue のラベル loop:run で起動し、凍結した仕様書（spec/vN）・設計の YAML・知識を読む。2 test-designer がテストの観点（同値・境界値・状態遷移・デシジョンテーブル・組み合わせ）と層を選ぶ。3 test-writer がステップ定義と単体テストを先に書き、落ちることを確かめる。4 implementer が実装する（仕様書と期待値は直せない）。5 単体・API・E2E の順に回し、落ちたら記録して 3・4 へ戻る（上限 5 周の案）。6 観点を分けた AI のレビュー。7 E2E とエビデンス（結果・スクリーンショット・動画・trace・ログ・版・費用・対応表）。8 人の受入（エビデンスを確かめて PR を承認）。上限・仕様の誤りの疑い・検査を弱めたい・費用の上限のときは人を呼んで止める。hooks・CODEOWNERS・ルールセットがループの外から合格の条件を守る。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a27m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a27a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a27w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a27g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a27c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">BDD のループ（実装チーム） — 凍結した仕様書を読み、E2E まで通してから人を呼ぶ</text>
  <rect x="20" y="70" width="270" height="104" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="91" font-size="13" font-weight="700" fill="var(--text)">1 読む</text>
  <text x="32" y="110" font-size="10.5" fill="var(--muted)">Issue に loop:run → Actions が起動</text>
  <text x="32" y="126" font-size="10.5" fill="var(--muted)">仕様書（spec/vN）・設計の YAML</text>
  <text x="32" y="142" font-size="10.5" fill="var(--muted)">知識（版を指定）を読む</text>
  <text x="278" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--muted)">Skill build-loop</text>
  <rect x="310" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322" y="91" font-size="13" font-weight="700" fill="var(--text)">2 テストの観点を選ぶ</text>
  <text x="322" y="110" font-size="10.5" fill="var(--muted)">同値・境界値・状態遷移</text>
  <text x="322" y="126" font-size="10.5" fill="var(--muted)">デシジョンテーブル・組み合わせ</text>
  <text x="322" y="142" font-size="10.5" fill="var(--muted)">層（単体・API・E2E）→ tests/plan/</text>
  <text x="568" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">test-designer</text>
  <rect x="600" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="91" font-size="13" font-weight="700" fill="var(--text)">3 テストを先に書く</text>
  <text x="612" y="110" font-size="10.5" fill="var(--muted)">ステップ定義と単体テスト</text>
  <text x="612" y="126" font-size="10.5" fill="var(--muted)">落ちることを確かめる（赤）</text>
  <text x="612" y="142" font-size="10.5" fill="var(--muted)">期待値はここで確定</text>
  <text x="858" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">test-writer</text>
  <rect x="890" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="902" y="91" font-size="13" font-weight="700" fill="var(--text)">4 実装する</text>
  <text x="902" y="110" font-size="10.5" fill="var(--muted)">API・画面・移行のコード</text>
  <text x="902" y="126" font-size="10.5" fill="var(--muted)">仕様書と期待値は直せない</text>
  <text x="902" y="142" font-size="10.5" fill="var(--muted)">（hooks H3 が止める）</text>
  <text x="1148" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">implementer</text>
  <rect x="890" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="902" y="257" font-size="13" font-weight="700" fill="var(--text)">5 回す</text>
  <text x="902" y="276" font-size="10.5" fill="var(--muted)">単体 → API → E2E の順</text>
  <text x="902" y="292" font-size="10.5" fill="var(--muted)">E2E はプレビューの環境</text>
  <text x="902" y="308" font-size="10.5" fill="var(--muted)">落ちたら記録して戻る</text>
  <text x="1148" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">Actions（ci・e2e）</text>
  <rect x="600" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="257" font-size="13" font-weight="700" fill="var(--text)">6 AI がレビューする</text>
  <text x="612" y="276" font-size="10.5" fill="var(--muted)">仕様との一致・セキュリティ</text>
  <text x="612" y="292" font-size="10.5" fill="var(--muted)">保守性と規約</text>
  <text x="612" y="308" font-size="10.5" fill="var(--muted)">指摘があれば 4 へ戻る</text>
  <text x="858" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">review ×3</text>
  <rect x="310" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322" y="257" font-size="13" font-weight="700" fill="var(--text)">7 E2E とエビデンス</text>
  <text x="322" y="276" font-size="10.5" fill="var(--muted)">結果・スクリーンショット・動画</text>
  <text x="322" y="292" font-size="10.5" fill="var(--muted)">trace・ログ・版・費用</text>
  <text x="322" y="308" font-size="10.5" fill="var(--muted)">要件とシナリオの対応表</text>
  <text x="568" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">evidence-reporter</text>
  <rect x="20" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--warn) 12%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="32" y="257" font-size="13" font-weight="700" fill="var(--text)">8 人の受入</text>
  <text x="32" y="276" font-size="10.5" fill="var(--muted)">エビデンスを確かめる</text>
  <text x="32" y="292" font-size="10.5" fill="var(--muted)">PR を承認（CODEOWNERS）</text>
  <text x="32" y="308" font-size="10.5" fill="var(--muted)">→ マージとリリース</text>
  <text x="278" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <path d="M290,122 L306,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M580,122 L596,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M870,122 L886,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M1025,174 L1025,232" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M890,288 L854,288" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M600,288 L564,288" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M310,288 L274,288" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a27w)"/>
  <path d="M1160,288 H1172 V48 H735 V66" fill="none" stroke="var(--ng)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a27w)"/>
  <text x="950" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）</text>
  <rect x="20" y="370" width="370" height="104" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="32" y="391" font-size="13" font-weight="700" fill="var(--text)">人を呼んで止める（loop:blocked）</text>
  <text x="32" y="410" font-size="10.5" fill="var(--muted)">やり直しの上限に達した</text>
  <text x="32" y="426" font-size="10.5" fill="var(--muted)">仕様の誤りの疑い（シナリオが矛盾する）</text>
  <text x="32" y="442" font-size="10.5" fill="var(--muted)">検査やテストを弱めたい</text>
  <text x="32" y="458" font-size="10.5" fill="var(--muted)">費用の上限に達した</text>
  <rect x="410" y="370" width="370" height="104" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="422" y="391" font-size="13" font-weight="700" fill="var(--text)">ループの外で守る（AI が変えられない）</text>
  <text x="422" y="410" font-size="10.5" fill="var(--muted)">hooks H3: 仕様書（features・design）と期待値の書き換えを止める</text>
  <text x="422" y="426" font-size="10.5" fill="var(--muted)">hooks H6: 速い検査が通るまで終わらせない</text>
  <text x="422" y="442" font-size="10.5" fill="var(--muted)">CODEOWNERS: specs/ は PM と業務の担当</text>
  <text x="422" y="458" font-size="10.5" fill="var(--muted)">ルールセット: main は PR と検査の合格が必須</text>
  <rect x="800" y="370" width="360" height="104" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="812" y="391" font-size="13" font-weight="700" fill="var(--text)">残すもの</text>
  <text x="812" y="410" font-size="10.5" fill="var(--muted)">エビデンス: Actions の成果物 → S3（AWS ができたら）</text>
  <text x="812" y="426" font-size="10.5" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="812" y="442" font-size="10.5" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="812" y="458" font-size="10.5" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
  <text x="590" y="500" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。上限の周回の数・費用の上限・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く</text>
</svg>

<!-- /diagram:a-27 -->

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| オーケストレーター（Skill `build-loop`） | 1 周を回す。状態を読み、次の Subagent を呼び、止める条件を判定する | 無し |
| `test-designer` | シナリオごとにテストの観点を選ぶ（同値分割・境界値・状態遷移・デシジョンテーブル・組み合わせ）。どの層（単体・API・E2E）で確かめるかを決める | `qa-lead` を直して使う |
| `test-writer` | ステップ定義と単体テストを**先に**書き、失敗することを確かめる | `test-engineer` を直して使う |
| `implementer` | API・画面・移行のコードを書く。**仕様書とテストの期待値は直せない**（§7.6 の hooks） | `backend-developer`・`frontend-developer` |
| `review-spec` / `review-security` / `review-quality` | 観点を分けたコードレビュー（仕様との一致・セキュリティ・保守性と規約） | `lead-developer` の一部 |
| `release-engineer` | IaC・Actions・段階反映（[インプリメント設計「クラウド」](04-cloud.md)） | `ci-cd-engineer`・`cloud-engineer` |
| `evidence-reporter` | E2E の結果からエビデンスの要約・要件とシナリオの対応表を作り、PR に書く | 無し |
| `ops-analyst` | 運用: AWS Ops Agent の調査の結果と CloudWatch を読み、改善を Issue にする（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.11） | `sre-engineer` |

---

## 7. 用意する部品（ハーネス）

<!-- diagram:a-32 -->

<svg viewBox="0 0 1180 498" role="img" aria-label="ハーネスの部品と hooks（案）。置き場所は 3 つ: ハーネスの Plugin（Skill: req-team・design-team・build-loop など 15、Subagent 約 25、hooks のスクリプト、検査とテンプレート）、案件リポジトリ（CLAUDE.md 200 行未満、対象パスつきのルール、settings.json と .mcp.json）、各人の手元（Agent Teams を有効にする設定）。hooks はセッションの流れの各時点で効く: SessionStart で状態を読む、UserPromptSubmit で顧客名を警告、PreToolUse で仕様書と期待値の書き換え・force push と本番の操作・書いてよい場所の外への書き込みを止める、PostToolUse で整形・lint、SubagentStop で出力の形、TaskCompleted と TeammateIdle で成果物と検査、Stop で速い検査が通るまで続けさせる、PreCompact で途中の状態、SessionEnd で実行の記録。Subagent の定義に書いた hooks は、プロジェクトの Subagent では -p で動かず、Plugin の Subagent では無視されるため、設定か Plugin に置く。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a32m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a32a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a32w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a32g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a32c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">ハーネスの部品 — どこに置き、hooks がセッションのどの時点で効くか</text>
  <rect x="20" y="44" width="360" height="150" rx="9" fill="color-mix(in srgb,var(--accent2) 5%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">ハーネスの Plugin（共通・版で配る）</text>
  <text x="32" y="84" font-size="10.5" fill="var(--muted)">Skill: req-team・design-team・build-loop</text>
  <text x="32" y="100" font-size="10.5" fill="var(--muted)">  req-extract・estimate・design-docs</text>
  <text x="32" y="116" font-size="10.5" fill="var(--muted)">  trace-check・spec-gen・test-plan</text>
  <text x="32" y="132" font-size="10.5" fill="var(--muted)">  e2e-evidence・review・status</text>
  <text x="32" y="148" font-size="10.5" fill="var(--muted)">Subagent: 3 チームのメンバー約 25</text>
  <text x="32" y="164" font-size="10.5" fill="var(--muted)">hooks のスクリプト（H1〜H12）</text>
  <text x="32" y="180" font-size="10.5" fill="var(--muted)">検査のスクリプト・テンプレート</text>
  <rect x="410" y="44" width="360" height="150" rx="9" fill="color-mix(in srgb,var(--text) 5%,var(--bg2))" stroke="var(--text)" stroke-width="1.8"/>
  <text x="422" y="65" font-size="13" font-weight="700" fill="var(--text)">案件リポジトリ（案件ごと）</text>
  <text x="422" y="84" font-size="10.5" fill="var(--muted)">CLAUDE.md（200 行未満）</text>
  <text x="422" y="100" font-size="10.5" fill="var(--muted)">  チームと触ってよい場所・人の関門</text>
  <text x="422" y="116" font-size="10.5" fill="var(--muted)">  やってはいけないこと・完了の言い方</text>
  <text x="422" y="132" font-size="10.5" fill="var(--muted)">.claude/rules/（対象パスつき）</text>
  <text x="422" y="148" font-size="10.5" fill="var(--muted)">  requirements・design・spec-writing</text>
  <text x="422" y="164" font-size="10.5" fill="var(--muted)">  testing・coding・infra・security</text>
  <text x="422" y="180" font-size="10.5" fill="var(--muted)">.claude/settings.json・.mcp.json（版を固定）</text>
  <rect x="800" y="44" width="360" height="150" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="812" y="65" font-size="13" font-weight="700" fill="var(--text)">各人の手元（~/.claude/）</text>
  <text x="812" y="84" font-size="10.5" fill="var(--muted)">Agent Teams を有効にする設定</text>
  <text x="812" y="100" font-size="10.5" fill="var(--muted)">  （実験的。要件定義と設計の人だけ）</text>
  <text x="812" y="116" font-size="10.5" fill="var(--muted)">表示の好み</text>
  <text x="812" y="132" font-size="10.5" fill="var(--muted)"></text>
  <text x="812" y="148" font-size="10.5" fill="var(--muted)">※ 定義に書いた hooks は、プロジェクトの</text>
  <text x="812" y="164" font-size="10.5" fill="var(--muted)">  Subagent では -p で動かず、Plugin の</text>
  <text x="812" y="180" font-size="10.5" fill="var(--muted)">  Subagent では無視される → 設定か Plugin へ</text>
  <text x="20" y="230" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">hooks が効く時点（1 セッションの流れ）</text>
  <line x1="40" y1="262" x2="1150" y2="262" stroke="var(--border2)" stroke-width="3"/>
  <circle cx="70" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="70" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SessionStart</text>
  <text x="70" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H1 状態を読む</text>
  <circle cx="190" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="190" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">UserPromptSubmit</text>
  <text x="190" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H2 顧客名を警告</text>
  <circle cx="330" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="330" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PreToolUse</text>
  <text x="330" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H3 仕様書の書き換え</text>
  <text x="330" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="330" y="330" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H4 force push・本番</text>
  <text x="330" y="345" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="330" y="374" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H12 書いてよい場所</text>
  <text x="330" y="389" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <circle cx="480" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="480" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PostToolUse</text>
  <text x="480" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H5 整形・lint・構文</text>
  <circle cx="630" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="630" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SubagentStop</text>
  <text x="630" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H7 出力の形・証拠</text>
  <text x="630" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">続けさせる</text>
  <circle cx="770" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="770" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TaskCompleted</text>
  <text x="770" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H8 成果物と検査</text>
  <text x="770" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="770" y="328" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TeammateIdle</text>
  <text x="770" y="344" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H9 未提出なら続ける</text>
  <circle cx="920" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="920" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Stop</text>
  <text x="920" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H6 速い検査</text>
  <text x="920" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">続けさせる</text>
  <circle cx="1020" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="1020" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PreCompact</text>
  <text x="1020" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H10 途中の状態</text>
  <circle cx="1110" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="1110" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SessionEnd</text>
  <text x="1110" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H11 実行の記録</text>
  <rect x="20" y="380" width="560" height="76" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="32" y="401" font-size="13" font-weight="700" fill="var(--text)">H3 が要の理由</text>
  <text x="32" y="420" font-size="10.5" fill="var(--muted)">AI は、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る近道を取ることがある</text>
  <text x="32" y="436" font-size="10.5" fill="var(--muted)">合格の条件（仕様書と期待値）を、ループの中の AI が変えられない場所に置く（agent_type で判定）</text>
  <rect x="600" y="380" width="560" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="401" font-size="13" font-weight="700" fill="var(--text)">公式の決まり（2026-12-18 に確認）</text>
  <text x="612" y="420" font-size="10.5" fill="var(--muted)">Stop で続けさせるのは連続 8 回で打ち切り（環境変数で変更可）</text>
  <text x="612" y="436" font-size="10.5" fill="var(--muted)">TaskCompleted・TeammateIdle は終了コード 2 で完了を止めて差し戻す（Agent Teams）</text>
  <text x="590" y="482" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。H2 の伏せ字の範囲は N45、Skill と Subagent の数は試しに 1 機能を通してから見直す</text>
</svg>

<!-- /diagram:a-32 -->

### 7.1 どこに置くか

| 置き場所 | 置くもの | 理由 |
|---|---|---|
| **ハーネスのリポジトリ（Plugin）** | 3 チームの Skill・Subagent・hooks のスクリプト・ルールのひな形・検査のスクリプト・Issue と PR のテンプレート | 案件をまたいで同じものを使い、版で配る（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) の Plugin 配布）。**Plugin の hooks は Subagent の中でも動く**。ただし Plugin の Subagent の定義に書いた hooks・MCP・権限のモードは無視される（§7.5） |
| 案件リポジトリ | CLAUDE.md・`.claude/rules/`（案件の固有）・`.claude/settings.json`・`.mcp.json`・案件固有の Skill | 案件の言葉・決まり・権限 |
| 各人の手元（`~/.claude/`） | Agent Teams を有効にする設定・表示の好み | チームを作るのは手元の対話のセッションだけ |

**本リポジトリ（cc-sier）は Skill の原本を `plugins/` に置き、手でコピーして同期している。手の同期は守られていない**（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) §2.3）。ハーネスは最初から Plugin として配り、二重に置かない。

### 7.2 CLAUDE.md（案件リポジトリのルート）

公式ドキュメントは CLAUDE.md を **1 ファイル 200 行未満**にし、一部のファイルにだけ効く指示は `.claude/rules/` の対象パスつきのルールへ移すよう勧めている。

| 章（案） | 中身 |
|---|---|
| この案件 | 目的・顧客の業務（伏せた名前で）・用語集へのリンク |
| 3 つのチームと触ってよい場所 | 要件定義 → `docs/01-requirements/`、設計 → `docs/02-design/`・`specs/`、実装 → `src/`・`tests/`・`infra/` |
| 人の関門 | 要件の承認・設計の承認（仕様書の凍結）・受入。**関門を越えずに次へ進まない** |
| やってはいけないこと | 仕様書とテストの期待値を実装で直す・検査を弱める・本番の操作・秘密情報の読み出し・force push |
| 完了の言い方 | 主張ではなく証拠（コマンドと出力、エビデンスの場所）を書く |
| 詳細 | `.claude/rules/` の一覧 |

### 7.3 ルール（`.claude/rules/`。対象パスつき）

| ファイル（案） | 効く場所 | 中身 |
|---|---|---|
| `requirements.md` | `docs/01-requirements/**` | ID の付け方・出典の書き方・未決の書き方（疑問形で、決める人と期限） |
| `design.md` | `docs/02-design/**` | 設計書の ID と外部キー・YAML の形・書き出しの決まり |
| `spec-writing.md` | `specs/**` | Gherkin の書き方（宣言的に・業務の言葉で・1 シナリオ 1 振る舞い・要件 ID のタグ）。インプリメント設計「BDD のループ」 §3.2 |
| `testing.md` | `tests/**` | テストの層・名前・テストデータ・不安定なテストの扱い |
| `coding.md` | `src/**` | 規約・モジュールの依存の向き（設計のモジュール構成）・ログ |
| `infra.md` | `infra/**` | IaC の決まり（何で書くかは N41 で未決）・本番に触れる変更は人の承認 |
| `security.md` | 全体 | 秘密情報・個人情報・顧客名の扱い |

### 7.4 Skill の一覧

| Skill（案） | チーム | 起動 | やること |
|---|---|---|---|
| `req-team` | 要件定義 | 人（PM） | 要件定義チームを編成し、§4.4 の流れを回す |
| `req-extract` | 要件定義 | `req-elicitor` が使う | 議事録・チケット・チャットの取り込みと伏せ字 |
| `req-docs` | 要件定義 | メンバーが使う | §4.3 の各文書のひな形と書き方 |
| `estimate` | 要件定義 | `estimator` が使う | 過去案件の型を項目で引き、工数と金額の案を出す |
| `design-team` | 設計 | 人（設計の担当） | 設計チームを編成し、§5.5 の流れを回す |
| `model-gen`・`arch-gen` | 設計 | メンバーが使う | データモデル・アプリ構成（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md)） |
| `design-docs` | 設計 | メンバーが使う | §5.3 の各設計書の YAML の形と書き出し |
| `trace-check` | 設計 | リードが使う | §5.4 の ID のつながりの検査 |
| `spec-gen` | 設計 | `spec-writer` が使う | Gherkin と詳細の YAML を書く（インプリメント設計「BDD のループ」 §3） |
| `build-loop` | 実装 | Issue のラベル `loop:run`（Actions） | BDD のループの 1 周を回す（インプリメント設計「BDD のループ」 §4） |
| `test-plan` | 実装 | `test-designer` が使う | テストの観点の選び方（インプリメント設計「BDD のループ」 §5） |
| `e2e-evidence` | 実装 | `evidence-reporter` が使う | E2E の実行とエビデンスのまとめ（インプリメント設計「BDD のループ」 §6） |
| `review` | 共通 | PR | 観点を分けたレビュー（L2 の形） |
| `status` | 共通 | 人 | 案件の状態（関門・未決・ループの回数・費用）を答える |

**Skill の長さは本文 2,000 語以内に収め、ひな形は `references/` に出す**（本リポジトリの Skill の決まりと同じ）。

### 7.5 Subagent の一覧

§4.2・§5.2・§6 のメンバーをまとめたもの。**定義の項目は公式ドキュメントで確かめた**（`tools`・`disallowedTools`・`model`・`permissionMode`・`maxTurns`・`skills`・`isolation` など）。

| Subagent | チーム | 使える道具（案） | 許さないこと（hooks H3・H4・H12 と設定の deny） | モデル（案） |
|---|---|---|---|---|
| `req-elicitor`・`stakeholder-analyst`・`scope-analyst`・`fr-analyst`・`nfr-analyst`・`risk-manager`・`pm-planner`・`estimator` | 要件定義 | 読む・書く（`docs/01-requirements/` だけ）・MCP（チケット・チャットは読み取り） | コードと仕様書を書く | 既定のモデル |
| `function-designer`・`ux-designer`・`interface-designer`・`module-designer`・`spec-writer`・`spec-challenger` | 設計 | 読む・書く（`docs/02-design/`・`specs/`） | コードを書く | 既定のモデル |
| `data-architect`・`system-architect` | 要件定義・設計 | 読む・書く・Bash（検査のスクリプト） | 本番の操作 | 上位のモデル |
| `test-designer`・`test-writer` | 実装 | 読む・書く（`tests/`）・Bash（テストの実行） | 仕様書を書く | 既定のモデル |
| `implementer` | 実装 | 読む・書く（`src/`・`infra/`）・Bash | **仕様書とテストの期待値を書く**・force push・本番の操作 | 既定のモデル |
| `review-*`・`req-reviewer`・`design-reviewer` | 共通 | 読むだけ | 書く | 上位のモデル |
| `release-engineer` | 実装 | 読む・書く（`infra/`・`.github/workflows/`） | 本番への反映（Actions だけが行う） | 既定のモデル |
| `evidence-reporter`・`ops-analyst` | 実装 | 読む・Bash（読み取りのコマンド） | 書く（PR のコメントだけ可） | 既定のモデル |

モデルの使い分けは案で、費用を測ってから決める（X-10）。

**定義のどの項目が効くかは、置き場所と動かし方で変わる**（公式ドキュメント）。そのため、書き込みの範囲と外部接続は定義ではなく、案件リポジトリの設定と hooks で絞る。

| 動かし方 | 効かない項目 | 本書での扱い |
|---|---|---|
| Plugin で配った Subagent | `hooks`・`mcpServers`・`permissionMode` は無視される | hooks は Plugin の hooks か `settings.json` に置く（§7.6）。MCP は `.mcp.json`、権限は `settings.json` の permissions で絞る（§7.7） |
| チームメイト（Agent Teams） | `skills` は効かない。`disallowedTools` は in-process 表示のときだけ効き、`mcpServers` は in-process では無視される | Skill と MCP は案件リポジトリから読ませる。表の「使える道具」は `tools` で絞り、書いてよいパスは hooks H12 で止める |
| Actions の Subagent（`-p`） | プロジェクトの Subagent の定義に書いた hooks は動かない | 同上（hooks は設定か Plugin） |

### 7.6 hooks の一覧

**hooks はリポジトリの `settings.json` か Plugin の hooks に置く。** 公式ドキュメントでは、Subagent の定義（フロントマター）に書いた hooks は、そのフォルダの信頼を受け入れたあとにしか動かず、**`-p` のセッションは受け入れたことにならない**。そのため、プロジェクトの Subagent の定義に書いた hooks は Actions で回す実装のループ（`-p`）では動かず、Plugin の Subagent では定義の hooks がそもそも無視される。どの Subagent で起きたかは、hooks の入力の `agent_type` で見分けられる。

| # | 契機（イベント） | 対象 | やること | 止めるか |
|---|---|---|---|---|
| H1 | `SessionStart` | — | 状態を読む: ブランチ・Issue・関門の状態・ループの回数・未決の一覧を要約して渡す | — |
| H2 | `UserPromptSubmit` | — | 顧客名・個人の名前・メールアドレスらしき文字列を見つけたら警告する（要件定義の入力。伏せる範囲は N45） | 警告 |
| H3 | `PreToolUse` | `Edit`・`Write` | **合格の条件を守る**: `specs/features/**`・`specs/design/**` と、確定したテストの期待値（`tests/steps/`・`tests/unit/` のうち、PR の本文の状態の表で「確定」とした版）を、`agent_type` が `implementer`・`review-*`・`release-engineer` のときに書き換えたら止める。`test-writer` はループの段 3 では書けるが、確定のあとは止める（インプリメント設計「BDD のループ」 §4.4） | 止める |
| H12 | `PreToolUse` | `Edit`・`Write` | **書いてよい場所を絞る**: `agent_type` ごとに書いてよいパス（§7.5 の表）以外への書き込みを止める | 止める |
| H4 | `PreToolUse` | `Bash` | force push・本番の AWS への書き込み・秘密情報の読み出しを止める。H3・H12 で守るパス（`specs/`・確定したテスト）へ Bash で書き込むコマンド（`sed -i`・リダイレクトなど）も止める。コマンドの文字列で見分けるため漏れは残り、最後は CODEOWNERS と `spec-check` がマージの段で止める | 止める |
| H5 | `PostToolUse` | `Edit`・`Write` | 整形・lint・Gherkin の構文の検査（非同期） | 警告 |
| H6 | `Stop` | — | 速い検査（型・lint・単体テスト）を走らせ、落ちていれば終わらせずに続けさせる。**公式の決まりで、連続 8 回続けさせると打ち切られる**（環境変数で上限を変えられる） | 続けさせる |
| H7 | `SubagentStop` | レビュアー | 出力が決めた JSON の形か、エビデンスのファイルがあるか | 続けさせる |
| H8 | `TaskCompleted` | Agent Teams | 担当の成果物のファイルがあり、ID のつながりの検査（§5.4）が通ったときだけ完了にする | 止める |
| H9 | `TeammateIdle` | Agent Teams | 担当の成果物が未提出なら続けさせる | 続けさせる |
| H10 | `PreCompact` | — | 途中の状態（ループの回数・残りのシナリオ）を書き出す | — |
| H11 | `SessionEnd` | — | 実行の記録（使った知識の版・回数・費用・人の介入）を残す（X-09） | — |

H3 を置く理由: AI のエージェントは、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る、という近道を取ることが報告されている（§12 の aq.dev の記事）。**ループの合格の条件を、ループの中の AI が変えられないようにする。**

### 7.7 設定（`settings.json`）と外部接続（`.mcp.json`）

| 設定 | 中身（案） |
|---|---|
| `permissions.deny` | `Bash(git push --force*)`・本番の AWS への書き込みのコマンド・`.env` などの読み出し |
| `permissions.allow` | テストの実行・lint・`gh` の読み取り |
| 環境変数（Actions） | `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`（本リポジトリの決まり: ヘッドレスで Subagent の完了を待たずに終わるのを防ぐ） |
| 環境変数（手元） | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`（要件定義・設計の人の手元だけ） |

| 外部接続（MCP） | 使うチーム | 権限（案） | 確かめたこと |
|---|---|---|---|
| GitHub | 全チーム | `gh` コマンドで足りるなら MCP を使わない | — |
| Backlog | 要件定義 | 読み取り | 公式の MCP サーバーがあるかは未確認（確認事項一覧の AI-08-7） |
| チャット（Slack・Teams） | 要件定義 | 読み取り。チャンネルを限る | 未確認（確認事項一覧の AI-08-7） |
| Playwright | 実装（E2E の調査） | 検証環境だけ | — |
| AWS（IaC の MCP・AWS MCP Server） | 設計・実装 | 読み取り（AWS MCP Server は read-only mode がある） | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.10 |

**MCP サーバーは版を固定する**（固定していなかったため再現できなくなった実例がある）。

---

## 8. GitHub のリポジトリの扱い

<!-- diagram:a-28 -->

<svg viewBox="0 0 1180 498" role="img" aria-label="GitHub のリポジトリと AWS の置き場所（案）。リポジトリは 3 種類: ハーネス（Plugin。3 チームの Skill・Subagent・hooks・ルールのひな形、版はタグ）、知識（K1〜K10、置き場所は未決）、案件（仕様・コード・テストを同じ Git に）。案件リポジトリには docs/01-requirements（タグ req/vN、承認は PM）、docs/02-design、specs/features（Gherkin、タグ spec/vN、承認は PM と業務の担当）、specs/design、src と tests、infra、.claude を置き、workflows は spec-check・ci・review・build-loop・e2e・release・sync-catalog。AWS は直近に検証環境（ECS・Aurora、OIDC で反映、E2E の実行先）とエビデンスの置き場所（S3）、近い将来に仕様のカタログ（S3・Glue Data Catalog の業務文脈・AWS Context か Bedrock のナレッジベース、GitHub から同期）、G3 でループを回すランナーに使う。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a28m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a28a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a28w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a28g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a28c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">GitHub のリポジトリと AWS の置き場所 — 正本と承認は GitHub、AWS は実行先と同期先</text>
  <rect x="20" y="48" width="250" height="120" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="69" font-size="13" font-weight="700" fill="var(--text)">ハーネス（Plugin）</text>
  <text x="32" y="88" font-size="10.5" fill="var(--muted)">3 チームの Skill・Subagent</text>
  <text x="32" y="104" font-size="10.5" fill="var(--muted)">hooks のスクリプト・検査</text>
  <text x="32" y="120" font-size="10.5" fill="var(--muted)">ルールと CLAUDE.md のひな形</text>
  <text x="32" y="136" font-size="10.5" fill="var(--muted)">版はタグ（Plugin の版）</text>
  <rect x="20" y="200" width="250" height="120" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="221" font-size="13" font-weight="700" fill="var(--text)">知識</text>
  <text x="32" y="240" font-size="10.5" fill="var(--muted)">K1〜K10（業務・データの型・台帳</text>
  <text x="32" y="256" font-size="10.5" fill="var(--muted)">判定・アーキ・決定・過去案件）</text>
  <text x="32" y="272" font-size="10.5" fill="var(--muted)">持ち主ごとに CODEOWNERS</text>
  <text x="32" y="288" font-size="10.5" fill="var(--muted)">置き場所は未決（N11）</text>
  <rect x="320" y="48" width="440" height="388" rx="10" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="334" y="70" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">案件リポジトリ（仕様・コード・テストを同じ Git に）</text>
  <text x="334" y="94" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">置き場所</text>
  <text x="480" y="94" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">中身</text>
  <text x="616" y="94" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">タグ</text>
  <text x="670" y="94" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">承認</text>
  <line x1="330" y1="100" x2="750" y2="100" stroke="var(--border)"/>
  <text x="334" y="116" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="480" y="116" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">要件定義書一式</text>
  <text x="616" y="116" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">req/vN</text>
  <text x="670" y="116" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM</text>
  <line x1="330" y1="130" x2="750" y2="130" stroke="var(--border)"/>
  <text x="334" y="146" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">docs/02-design/</text>
  <text x="480" y="146" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">基本設計書一式</text>
  <text x="616" y="146" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">—</text>
  <text x="670" y="146" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">設計の担当</text>
  <line x1="330" y1="160" x2="750" y2="160" stroke="var(--border)"/>
  <text x="334" y="176" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">specs/features/</text>
  <text x="480" y="176" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">Gherkin（受け入れの条件）</text>
  <text x="616" y="176" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">spec/vN</text>
  <text x="670" y="176" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <line x1="330" y1="190" x2="750" y2="190" stroke="var(--border)"/>
  <text x="334" y="206" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">specs/design/</text>
  <text x="480" y="206" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">AI 用の詳細の YAML</text>
  <text x="616" y="206" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">spec/vN</text>
  <text x="670" y="206" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <line x1="330" y1="220" x2="750" y2="220" stroke="var(--border)"/>
  <text x="334" y="236" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">src/・tests/</text>
  <text x="480" y="236" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">コードとテスト</text>
  <text x="616" y="236" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">vX.Y.Z</text>
  <text x="670" y="236" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">開発の担当</text>
  <line x1="330" y1="250" x2="750" y2="250" stroke="var(--border)"/>
  <text x="334" y="266" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">infra/</text>
  <text x="480" y="266" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">IaC</text>
  <text x="616" y="266" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">vX.Y.Z</text>
  <text x="670" y="266" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">インフラの担当</text>
  <line x1="330" y1="280" x2="750" y2="280" stroke="var(--border)"/>
  <text x="334" y="296" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">.claude/・CLAUDE.md</text>
  <text x="480" y="296" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">案件の設定・ルール・hooks</text>
  <text x="616" y="296" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">—</text>
  <text x="670" y="296" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">ハーネスの担当</text>
  <rect x="334" y="326" width="412" height="98" rx="8" fill="color-mix(in srgb,var(--ok) 7%,var(--bg2))" stroke="var(--ok)" stroke-width="1.4"/>
  <text x="346" y="346" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">.github/workflows/</text>
  <text x="346" y="364" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">spec-check（Gherkin・ID のつながり）・ci・review</text>
  <text x="346" y="380" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">build-loop（ラベル loop:run）・e2e（エビデンス）</text>
  <text x="346" y="396" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">release（OIDC）・sync-catalog（近い将来）</text>
  <text x="346" y="414" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">ルールセット: PR 必須・検査の合格・CODEOWNERS の承認・force push 禁止</text>
  <path d="M270,108 L316,108" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#a28a)"/>
  <text x="293" y="100" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">導入</text>
  <path d="M270,260 L316,260" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#a28a)"/>
  <text x="293" y="252" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">読む</text>
  <text x="145" y="346" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">版を指定して読む</text>
  <text x="145" y="362" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">（どの版の知識で作ったかを残す）</text>
  <rect x="810" y="48" width="350" height="388" rx="10" fill="color-mix(in srgb,var(--accent) 5%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="824" y="70" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">AWS</text>
  <rect x="826" y="84" width="318" height="92" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="838" y="105" font-size="13" font-weight="700" fill="var(--text)">直近: 検証環境（ECS・Aurora）</text>
  <text x="838" y="124" font-size="10.5" fill="var(--muted)">IaC で作り、release が OIDC で反映</text>
  <text x="838" y="140" font-size="10.5" fill="var(--muted)">E2E の実行先（いまは Vercel のプレビュー）</text>
  <text x="838" y="156" font-size="10.5" fill="var(--muted)">AI に書き込みの鍵は渡さない</text>
  <rect x="826" y="188" width="318" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="838" y="209" font-size="13" font-weight="700" fill="var(--text)">直近: エビデンスの置き場所（S3）</text>
  <text x="838" y="228" font-size="10.5" fill="var(--muted)">いまは Actions の成果物（保存の期間は未確認）</text>
  <text x="838" y="244" font-size="10.5" fill="var(--muted)">保存の期間は契約と監査で決める</text>
  <rect x="826" y="276" width="318" height="92" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="838" y="297" font-size="13" font-weight="700" fill="var(--text)">近い将来: 仕様のカタログ</text>
  <text x="838" y="316" font-size="10.5" fill="var(--muted)">ファイル: S3（GitHub から同期）</text>
  <text x="838" y="332" font-size="10.5" fill="var(--muted)">項目の対応: Glue Data Catalog の業務文脈</text>
  <text x="838" y="348" font-size="10.5" fill="var(--muted)">AI へ: AWS Context か Bedrock KB</text>
  <rect x="826" y="380" width="318" height="48" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="838" y="401" font-size="13" font-weight="700" fill="var(--text)">G3: ループを回すランナー（ECS など）</text>
  <path d="M746,360 L774,360 L774,130 L822,130" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a28c)"/>
  <path d="M746,380 L786,380 L786,226 L822,226" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a28c)"/>
  <path d="M746,400 L798,400 L798,322 L822,322" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a28c)"/>
  <text x="590" y="466" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。仕様書の正本は GitHub に残し、AWS のカタログへは同期だけ（正本を移すかは N44）。Glue Data Catalog は文書の置き場所ではなく、項目の対応だけを載せる</text>
  <text x="590" y="484" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AWS Context は東京で提供されていない。検証環境はまだ無い（D-12）</text>
</svg>

<!-- /diagram:a-28 -->

### 8.1 リポジトリの分け方

| 種類 | 中身 | 版の付け方 | 誰が直すか |
|---|---|---|---|
| **ハーネス（Plugin）** | 3 チームの Skill・Subagent・hooks・ルールのひな形・検査のスクリプト・テンプレート | Plugin の版（タグ） | ハーネスの担当。外側のループ（振り返り）の改善案を人がチェックして取り込む |
| **知識** | K1〜K10（業務・データの型・台帳・判定・アーキ・決定・過去案件・開発の仕方） | 知識のタグ | 持ち主ごと（CODEOWNERS）。製品のリポジトリに入れるか、知識専用にするかは N11 で未決 |
| **案件** | 要件定義書・設計書・**仕様書**・コード・テスト・IaC | 要件のタグ・設計（仕様）のタグ・リリースのタグ | 3 チームと人 |

**仕様書を案件リポジトリに置く理由**: 仕様・実装・テストを同じ Git で版管理し、仕様の変更とコードの変更を同じ PR で見られるようにする（BDD の記事の主張と同じ。インプリメント設計「BDD のループ」 §2）。仕様だけ別のリポジトリにすると、どの版の仕様でどのコードが通ったかが追えなくなる。

### 8.2 案件リポジトリの構成（案）

```
{案件}/
├── CLAUDE.md
├── .claude/
│   ├── settings.json       権限・hooks（H1〜H12）
│   ├── rules/              §7.3
│   └── skills/ agents/     案件固有のものだけ（共通はハーネスの Plugin）
├── .mcp.json               版を固定
├── docs/
│   ├── 00-sources/         取り込んだ議事録・チケット・チャット（伏せ字済み。置くかは N45）
│   ├── 01-requirements/    要件定義書一式（YAML が原本、MD は書き出し）
│   └── 02-design/          基本設計書一式（同上）
├── specs/
│   ├── features/{業務}/    Gherkin（*.feature）
│   └── design/{業務}/      AI 用の詳細の YAML（画面・API・データ・ルール）
├── src/
├── tests/
│   ├── plan/               テストの観点（test-designer の出力）
│   ├── steps/              ステップ定義
│   ├── unit/
│   └── e2e/
├── infra/                  IaC
└── .github/
    ├── CODEOWNERS
    ├── ISSUE_TEMPLATE/     案件の入力・要望・仕様の問い返し
    └── workflows/          §8.4
```

`docs/00-sources/`（取り込んだ議事録・チケット・チャット）をリポジトリに置くかは N45 で決める。置かない場合、要望一覧の出典は元の場所へのリンクだけにする。

### 8.3 Issue・ラベル・ブランチ

| もの | 決まり（案） |
|---|---|
| ラベル | `team:req` / `team:design` / `team:build`、`gate:req-approval` / `gate:spec-freeze` / `gate:acceptance`、`loop:run`（ループの起動）、`loop:blocked`（人を呼んだ） |
| Issue | 要件定義・設計は案件の Issue 1 本にチェックリスト。実装は**シナリオのまとまり（feature）ごとに 1 本** |
| ブランチ | `{type}/{日付}-{概要}`（インプリメント設計「GitHub」 §2 の形）に揃え、`{type}` にチームを入れる: `req/{日付}-{概要}`・`design/{日付}-{概要}`・`build/{日付}-{feature}`。ループは 1 feature 1 ブランチ。チームを `{type}` にするのは、ブランチ名からどのチームの作業か（どの CODEOWNERS とどの hooks が効くか）を読めるようにするため |
| Projects | 案件ボード。列は関門に合わせる（要件 → 要件の承認待ち → 設計 → 設計の承認待ち → 実装のループ → 受入待ち → 完了） |
| タグ | `req/vN`（要件の承認）・`spec/vN`（設計の承認と仕様書の凍結）・`vX.Y.Z`（リリース） |

### 8.4 守る設定と Actions

| 設定 | 中身（案） |
|---|---|
| CODEOWNERS | `docs/01-requirements/` → PM、`docs/02-design/` → 設計の担当、**`specs/features/`・`specs/design/` → PM と業務の担当（受け入れの条件と、その期待値の細部だから）**、`tests/steps/` → 開発の担当、`infra/` → インフラの担当 |
| ルールセット（main の保護） | PR 必須・検査の合格が必須・CODEOWNERS の承認が必須・force push の禁止 |
| `spec-check` | PR ごと。Gherkin の構文・タグ（要件 ID が実在するか）・§5.4 の ID のつながり。凍結した版から `specs/features/`・`specs/design/` が変わっていたら人の承認を要求する |
| `build-loop` | ラベル `loop:run` で起動。claude-code-action でループを回す（インプリメント設計「BDD のループ」 §4） |
| `ci` | 型・lint・単体テスト・API のテスト |
| `e2e` | プレビューの環境に出して E2E を回し、エビデンスを成果物として残す（インプリメント設計「BDD のループ」 §6） |
| `review` | 観点を分けた AI のレビュー（本リポジトリの `claude-code-review.yml` と同じ形） |
| `release` | IaC とアプリを反映する（GitHub OIDC。[インプリメント設計「クラウド」](04-cloud.md)） |
| `sync-catalog`（近い将来） | 承認した仕様書と設計の項目を AWS のカタログへ同期する（§9.2） |

**本リポジトリは CODEOWNERS もルールセットも使っていない**（[インプリメント設計「GitHub」](03-github.md) §3）。案件リポジトリでは最初から入れる。

---

## 9. AWS の扱い

### 9.1 直近（検証環境ができてから）

| 使うところ | 中身（案） | いま |
|---|---|---|
| E2E の実行先 | PoC 段階は Vercel のプレビュー（D-12）。AWS の検証環境ができたら、IaC で作った検証環境（ECS・Aurora）に出して E2E を回す | 検証環境は無い（D-12） |
| エビデンスの置き場 | Actions の成果物（artifact）。検証環境ができたら S3 に移す | — |
| 認証 | GitHub OIDC。長期の鍵を置かず、AI に書き込みの鍵を渡さない | 本リポジトリでは使っていない |
| 環境のデータ・運用 | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.10・§9.11 のとおり（IaC・AWS Ops Agent は読み取りから） | — |

### 9.2 近い将来 — 仕様書を AWS のカタログで管理する

仕様書を AWS のカタログで管理したい意向があり、直近は GitHub に置く案だ。[データの置き場所と管理](../architecture/05-data-future.md) と同じく、**版と承認は GitHub に残し、Actions が AWS へ同期する**形を案にする。

| 置くもの | AWS の置き場所（案） | 理由・未確認 |
|---|---|---|
| 仕様書のファイル（Gherkin・YAML・設計書の書き出し） | S3 | 文書の置き場所 |
| 仕様の項目（要件・機能・シナリオ・エンティティの対応） | Glue Data Catalog の業務文脈 | Glue Data Catalog はデータのメタデータの置き場所で、**文書そのものを置く所ではない**。項目の対応だけを載せる案。東京で使えるかは未確認（[データの置き場所と管理](../architecture/05-data-future.md) §9.1、確認事項一覧の AI-08-9） |
| エージェントへの渡し方 | AWS Context（MCP）か、Bedrock のナレッジベース | AWS Context は東京で提供されていない（[データの置き場所と管理](../architecture/05-data-future.md)） |
| エビデンス | S3（保存の期間は契約と監査で決める） | — |

**正本を AWS へ移すかは決めていない**（§10 の N44）。移すなら、承認（CODEOWNERS）と版（タグ）を AWS 側でどう持つかを先に決める必要がある。

### 9.3 ループを回す場所

GitHub が用意する使い捨ての Ubuntu から始め、回数が増えたら AWS 上の自前のランナー（ECS など）に移す案だ（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.7。N32 の候補: オーケストレーターの置き場所）。実行の時間の上限と費用は未確認（確認事項一覧の AI-08-10）。

---

## 10. 決めること

| # | 決めること | 選択肢（案） | 本書の推し |
|---|---|---|---|
| N43 | BDD の実行の道具（Gherkin をどう動かすか） | playwright-bdd（Playwright のランナーで動かす） / Cucumber.js と Playwright | playwright-bdd（インプリメント設計「BDD のループ」 §6.1） |
| N44 | 仕様書（Gherkin・AI 用の設計書）の正本をいつ AWS のカタログへ移すか | GitHub のまま同期だけ / 正本ごと移す | GitHub を正本にし、同期だけ（§9.2） |
| N45 | 要件定義チームに顧客の議事録・チャットを読ませてよい範囲（伏せ字・置き場所・契約） | リポジトリに伏せ字で置く / 置かずに都度読む / 読ませない | 契約を確かめてから。伏せ字で置く案 |
| N31（既存） | 過去の受託・SES の知識をどこまで Claude Code に読ませてよいか | 決まるまで `estimator` は過去案件の型（K9）を引けない | 未決のまま |
| N11（既存） | 知識をどのリポジトリに置くか | 製品のリポジトリの中 / 知識専用 | 未決のまま |
| N32 の候補（既存） | オーケストレーターの置き場所 | GitHub Actions / AWS 上のワークフロー | G1〜G2 は Actions |

N43〜N45 は[未決事項台帳](../open-questions.md)の起票前の候補に足した。**作る順（G1 で 1 機能を通す）はインプリメント設計「BDD のループ」 §8 に置く。**

---

## 11. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| 3 チームを 1 つのチームにまとめる | 1 セッションに 1 チームで入れ子にできず、チームメイトは 3〜5 人が勧められている。要件・設計・実装は承認の関門で区切られ、同時には動かない（§2・§3） |
| Agent Teams を使わず、全部 Subagent で回す | 要件の抜けや設計の食い違いは、観点の違う担当が互いに指摘し合う場面で見つかる。Subagent は結果を親に返すだけで、担当どうしが話さない。ただし Agent Teams は実験的なので、同じ定義を Subagent として呼ぶ逃げ道は残す（§3） |
| 実装も Agent Teams で回す | ヘッドレス（Actions）ではチームメイトを作れない。無人で何周も回すには向かない（§3） |
| 仕様書だけを別のリポジトリに置く | どの版の仕様でどのコードが通ったかが追えなくなる（§8.1） |
| Subagent の定義に hooks・MCP・権限を書く | Plugin で配ると無視され、`-p` では hooks が動かない（§7.5） |
| 仕様書の正本を最初から AWS のカタログに置く | 承認（CODEOWNERS）と版（タグ）を AWS 側で持つ方法が決まっていない（§9.2。N44） |

---

## 12. 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| Claude Code 公式ドキュメント（agent-teams・sub-agents・hooks・skills・memory・headless・github-actions） | curl で Markdown を取得（2026-12-18） | §3・§7 |
| [Project Management Body of Knowledge（Wikipedia）](https://en.wikipedia.org/wiki/Project_Management_Body_of_Knowledge) | curl（15,782 字） | 第 8 版（2025）が 6 つの原則と 7 つのパフォーマンス領域を持つこと |
| [PMBOK Guide 7th vs 8th Edition（BrainBOK）](https://www.brainbok.com/blog/pmp/pmbok-guide-7th-vs-8th-edition-what-has-changed) | curl（28,839 字）。**二次情報** | 7 つの領域の名前・40 のプロセスと旧プロセスとの対応 |
| PMI の公式ページ（`pmi.org/standards/pmbok`） | curl を拒まれた（エラーのページだけ） | — |
| [特許庁 設計書関連図（様式案 1）](https://www.jpo.go.jp/system/laws/sesaku/gyomu/document/system_kouchiku_17/yosiki_1.pdf) | curl で PDF を取得して読んだ（1 ページ・252,319 バイト。User-Agent を付けないと 403 を返す） | §5.1・§5.4 |
| [C4 モデル](https://c4model.com/) | curl（733 字。トップページの概要だけ） | §5.1 |
| [arc42 の 12 章](https://arc42.org/overview) | curl（2,144 字） | §5.1 |
| [Why AI Coding Agents Still Need Clear Specs（O'Reilly Radar）](https://oreillyradar.substack.com/p/why-ai-coding-agents-still-need-clear) | curl（14,386 字） | §5.2（下書き・攻めるレビュー・人の承認） |
| [Executable Specs as Guardrails for AI Coding Agents（aq.dev。ベンダーの記事）](https://aq.dev/guides/executable-specs-for-ai-coding-agents/) | curl（14,174 字） | §7.6 の H3 の理由 |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インプリメント設計「BDD のループ」](09-bdd-loop.md) — 実装チームのループ・仕様書の形・エビデンス
- [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) — Subagent・Skill の作り方の決まり
- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) — `model-gen`・`arch-gen`・検査 V1〜V8
- [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md)
- [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — ソフトウェアファクトリー（§9）
