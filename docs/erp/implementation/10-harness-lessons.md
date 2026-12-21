# インプリメント設計 10 ハーネスの知見集（汎用版と試しの案件で分かったこと）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-21 |
| ドキュメント種別 | 知見集（随時更新） |
| 文書 ID | **AI-10** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | 2026-12-19〜12-21 に汎用版のハーネス（`SAS-Sasao/growthnow-harness` 0.2.0〜0.4.0、作業中の 0.4.1）を作り、架空の案件で要件定義チームを回して分かったこと。GrowthNow の実案件で使うときと、本リポジトリの Skill（`/company-erp` など）に効くことを足した |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) / [インプリメント設計「ドキュメント生成」](06-docs-generation.md) / [汎用版の知見集（GitHub Pages）](https://sas-sasao.github.io/growthnow-harness/lessons.html) |

---

### 文書の立ち位置

<!-- diagram:o-01 -->

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><filter id="shD" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>
  <text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent)">この文書: インプリメント設計 10 ハーネスの知見集<tspan font-weight="400" fill="var(--muted)">（下の太枠のシリーズの 1 本）</tspan></text>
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

---

## 0. 先に結論

1. **知見の本体は汎用版の知見集に置き、本書は GrowthNow の実案件と本リポジトリの Skill に効くことだけを書く。** 汎用版の知見集は 44 項目（ハーネスの作り 9・要件定義 8・基本設計と詳細設計 7・人が読む文書 10・エージェントの運営 7・オーナーとのやり取り 3）。本書の §2 はそのうち GrowthNow と本リポジトリに効く項目の抜粋、§3〜§5 が本書だけの視点である
2. **実案件で先に決めること・確かめることが 4 つある。** リポジトリと Pages の公開範囲（N55）、取り込んだ原文を Git に残すこと（D-17 との関係）、文書の様式（N53）、客先とのやり取りの場（D-18 と同じ向き）（§3.1〜§3.4）
3. **本リポジトリの文書と台帳のうち、汎用版の今の形と食い違う所が 3 つある。** 未決事項台帳の D-17、[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.8 の仮の様式、[インプリメント設計「ドキュメント生成」](06-docs-generation.md) §2 の形式ごとの現状である。直す案を §5 の案 3〜5 に置き、本書では直さない
4. **エージェントの運営の知見（止まりの見つけ方・報告の確かめ方・統合での突き合わせ）は、本リポジトリの夜間の作業にもそのまま効く**（§4）
5. 本リポジトリの CLAUDE.md・`.claude/rules/`・台帳の決定済みの欄に足すものは案だけを §5 に書いた。公開範囲の問いは N55 として起票前の候補に足した。足すかはオーナーが決める

---

## 1. 読み方と元にしたもの

本書は、汎用版の [知見集](https://sas-sasao.github.io/growthnow-harness/lessons.html) の要約と、それを GrowthNow の実案件・本リポジトリに当てはめた所からなる。根拠の書き方は汎用版と同じで、指摘の番号（オーナーの指摘の通し番号）・PR・コミット・版を書き、数を測ったものは「実測」と書く。

| 元にしたもの | 置き場所 |
|---|---|
| 汎用版の改版履歴・オーナーに判断してほしいこと・後でやること | [汎用版の GitHub Pages](https://sas-sasao.github.io/growthnow-harness/) |
| 夜間の担当の判断の記録（判断ごとに 1 節） | 作業場所の一時のファイル（Git に入っていない。読み手は辿れないので、本書ではこれだけに依る根拠をそう書く） |
| 試しの案件（架空の医療機器の卸の販売管理。BtoB・フルスクラッチ）のコミット（数値は PR #2 の本文でなく、コミット `e273099` とレビュアーの出力による。インプリメント設計「エージェントチームとハーネス」 §8.9） | `SAS-Sasao/growthnow-trial-app`（公開。マージしない PR #2） |
| ハーネスの設計と試しの結果 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.8・§8.9 |
| 統合の担当の運営の記録 | Git に入っていない手元の記録。本書ではこれだけに依る根拠をそう書く |

確かめていないことは、[確認事項一覧](../verification-items.md)の AI-10-1〜AI-10-8 に置いた。

---

## 2. 汎用版の知見の要約

汎用版の知見集 44 項目のうち、GrowthNow の実案件か本リポジトリの Skill の作り方に効くものを抜き出し、近い項目はまとめた（汎用版の中だけで閉じる道具の直し方などは外した）。右の列は汎用版の知見集の項目の番号である。詳しい根拠は汎用版の知見集にある。

| 分類 | 知見（要約） | 汎用版の番号 |
|---|---|---|
| ハーネスの作り | 担当に検査を回させ、自分のエラーを 0 にしてから返させる | 1-1 |
| ハーネスの作り | 複数の担当が作る ID は候補を書かせ、道具で番号を振る（問合せの番号の二重・参照の両向きのずれ 308 件が起きた） | 1-2 |
| ハーネスの作り | 検査の記号は並列に出す前に割り振る（0.4.1 の作業中に D10・D11 を 2 つの担当が別の意味で使っていた） | 1-3 |
| ハーネスの作り | 直した崩れは同じ PR で検査に足す（0.2.3 で足した致命の検査が、0.3.0 の退行を同期の段で拾った） | 1-5 |
| ハーネスの作り | 自動で直す道具は、入りきらないときに黙って伸ばさず止める（前後関係の直しで日程が 2028 年まで伸びた） | 1-7 |
| 要件定義 | 業務からだけ画面と機能を起こすと共通の画面と機能が抜けるので、点検表を回す | 2-1 |
| 要件定義 | 要件の承認の前に、人の作業（問合せの回答・用語の確定）を日程に置く（承認の検査のエラー 105 件はすべて人の作業待ちだった） | 2-4 |
| 要件定義 | 「設計できる粒度」は 1 回目のレビューで落ちる前提で組む（0.49 → 0.80 → 0.86） | 2-7 |
| 基本設計・詳細設計 | 基本設計は業務の単位、1 件 1 ファイルは詳細設計（指摘 91）。データは概念・論理・物理の 3 段（指摘 92）。移行は設計・ツール・テストまでつなぐ（指摘 105） | 3-1〜3-3 |
| 基本設計・詳細設計 | データ設計の標準・テストの抜けの点検・方式の既定（作業中・未マージ） | 3-5〜3-7 |
| 人が読む文書 | 図で見せる層と詳細で決める層を対にし、内部の名前（YAML の項目・ID・様式の名前）を人に見せない | 4-1・4-2 |
| 人が読む文書 | 図の見た目のために文書どうしの線を黙って落とさない。落とすかはオーナーが決める | 4-6 |
| 人が読む文書 | スライドの改行を文節で固定すると 1 つの文が複数の run に分かれ、run の単位の置き換えが漏れる。置き換えは段落の単位で考える | 4-7 |
| 人が読む文書 | 最後の見た目の確かめは本物の Office でやる | 4-8 |
| エージェントの運営 | 知らせを待たず出力を読みに行く・報告を信じず「N passed」を読む・行き違いは「最終」の 1 通・止めた担当は他の担当の言葉で再開しない | 5-1〜5-4 |
| オーナーとのやり取り | 原文を残す・仮で決めて影響を添えて並べる・言葉の案より 1 枚の見本 | 6-1〜6-3 |

設計チームは試しの案件でまだ回していない。基本設計・詳細設計の知見は、オーナーの指摘と生成物から得たもので、設計チームの動きの実測ではない。

---

## 3. GrowthNow の実案件で使うときに効くこと

### 3.1 リポジトリと Pages の公開範囲を最初に決める

- **知見**: 汎用版は、社内向けの文書（社内用の見積内訳・PJ 運営ガイドライン）も Pages に載せる方向にした。前提は「実案件の Pages は社内向け」である。
- **根拠**: 汎用版の後でやることの指摘 121（オーナー、2026-12-20「pagesはじつあんけんでは内部向けに使用したい」）。試しの案件のリポジトリと Pages は公開なので、載せる前に中身を確かめる注記を付けた。
- **どう使う**: GrowthNow の案件のリポジトリを `/new-project` で作るとき、非公開を推す（案）。公開か非公開かは作るときに聞く形で（D-20）、GrowthNow でどちらにするかは N55 で未決である。Pages の閲覧を社内に限れるかは、使う前に確かめる（確認事項一覧の AI-10-1）。

### 3.2 取り込んだ原文を Git に残す決めと、未決事項台帳の D-17 を突き合わせる

- **知見**: 汎用版 0.4.0 は、取り込んだ議事録・回答の入った問合せ一覧・客先のレビュー指摘の台帳を、原文のまま `deliverables/_incoming/done/` に移して Git に残す。未決事項台帳の D-17 は「原文はリポジトリに置かない」である。
- **根拠**: 汎用版の取り込みの Skill（`payload/.claude/skills/doc-import/SKILL.md`）と道具（`payload/tools/doc_import.py`）に「取り込んだ原文は done/ に Git で残る（客先の文書が入るので、リポジトリの公開範囲に注意）」とある（Git で辿れる）。オーナーが 2026-12-20 にこれを D-17 の例外として確かめた旨は、汎用版の取り込みの Skill の同じ節に「D-17 の例外。オーナー確認済み 12-20」とあり（Git で辿れる）、経緯は汎用版の担当の判断の記録「114-1 追記」にある（Git に入っていない）。未決事項台帳の D-17 の「残り」には、この例外がまだ書かれていない（2026-12-21 に読んで確かめた）。
- **どう使う**: 台帳の D-17 にこの例外を記録するかをオーナーに確かめる（§5 の案 3）。実案件で使えるかは、リポジトリの公開範囲（N55）が決まってからになる。汎用版の Skill と道具の注記は、原文を Git に残すならリポジトリの公開範囲に注意するとしている。

### 3.3 文書の様式は、汎用版の今の形から始める

- **知見**: [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.8 は、社内の標準が無い間は仮に公的な様式（デジタル庁の Word の様式など）を使うとした。汎用版はその後、自前の様式を PowerPoint にし、デジタル庁の様式を補足資料に下げ、様式の名前を人に見せない形にした。
- **根拠**: 汎用版 0.2.2（PR #3）で自前の様式の文書を Word から PowerPoint にした。0.4.0（PR #8）でデジタル庁の様式の文書を `deliverables/99-補足資料/` に出し、成果物一覧と関連の図から外した（指摘 99）。人に見せる名前から様式の名前を外した（オーナー「客先はどんな様式なのかは興味ない」）。
- **どう使う**: 実案件では、顧客の指定の様式があればそれを本体にし、無ければ汎用版の自前の様式を使う（案。社内の標準の様式を作るかは N53 で未決）。インプリメント設計「エージェントチームとハーネス」 §8.8 の表を直す案は §5 の案 4。

### 3.4 客先とのやり取りは共有の場と Excel の台帳、GitHub は内部の管理

- **知見**: 汎用版は、課題・リスク・レビュー指摘のやり取りを客先とは Excel の台帳と共有の場（SharePoint など）で行い、GitHub の Issue と Projects は開発側の内部の管理にした。
- **根拠**: 指摘 98（Issue・Projects は内部管理、顧客とのやり取りは Excel の台帳）・指摘 111（客先のレビュー指摘表は共有の場で回し、リポジトリには雛形と取り込んだ台帳）。未決事項台帳の D-18（問合せ一覧は既定 Excel）と同じ向きである。
- **どう使う**: [PJ 運営ガイド（AI 駆動開発前提）](../pj-operation-guide.md) の文書管理・コミュニケーションの章を書くとき、この分け方を前提にする。共有の場の名前と場所は、汎用版の PJ 計画書の文書管理の節（`management.documents.place`）に書く。

### 3.5 PJ 運営ガイドの章立ては、汎用版の PJ 運営ガイドラインの骨子になる

- **知見**: 汎用版は、案件ごとの PJ 運営ガイドラインを作る機能の骨子に、本リポジトリの [PJ 運営ガイド（AI 駆動開発前提）](../pj-operation-guide.md) の章立てを使うと決めた。ERP 案件の固有の中身は持ち込まない。
- **根拠**: 汎用版の後でやることの指摘 121（オーナー、2026-12-20「骨子としてはERPにあるPJ運営ガイドラインでよい」）。状態は未着手。
- **どう使う**: PJ 運営ガイドの章を足したり名前を変えたりしたら、汎用版の後でやることの 121 に知らせる。中身を書くときは、ERP 案件に固有の文と、どの案件にも効く決まりを分けて書く。

### 3.6 2 月の要件定義の日程に、人の作業と再採点を置く

- **知見**: 要件定義チームが出し切っても、承認は人の作業（問合せの回答・用語の確定）が終わるまで通らない。設計できる粒度は 1 回目のレビューで落ちた。
- **根拠**: 試しの案件の要件定義の実測（[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.9 の試しの結果の表からの引用。汎用版の知見集の 2-4・2-7・2-8 も同じ値）で、承認の検査のエラー 105 件（未回答の問合せ 78・候補のままの用語 27）、レビューの設計できる粒度 0.49 → 0.80 → 0.86。要件定義チームの 1 回目の実行は上限 50 分で段 4 の途中で止まり、再開して約 17 分で終えた。
- **どう使う**: [事前整理の計画](../pre-project-plan.md) から 2 月の要件定義へ渡すとき、日程に「問合せの回答待ち」「用語の確定」「レビューの後の直し 2 回」を置く。試しの規模（RFP の項目 80）と GrowthNow の規模の違いで、時間がどう変わるかは分からない（確認事項一覧の AI-10-4）。

### 3.7 設計チームは、試しの案件で回してから実案件に使う

- **知見**: 設計チームは汎用版にあるが、試しの案件でまだ回していない。汎用版の後でやること（113・116〜121・86）は「設計チームを試しの案件で回した後」に順番を決める。
- **根拠**: 汎用版の後でやることの 2 章「設計チームを回して出た指摘」は空である（2026-12-21 時点）。試しの案件の設計の原本は受注を中心にした架空の一部で、道具で作った。
- **どう使う**: 実案件の基本設計に入る前に、試しの案件で設計チームを 1 回回し、出た指摘を汎用版に返す。

---

## 4. 本リポジトリの夜間の運営に効くこと

この 3 日間、汎用版と本リポジトリの作業を、統合の担当と多数の担当で並列に進めた。汎用版 0.4.0（PR #8）だけで、担当ごとの作業のブランチ 15 本以上を統合した（マージのコミット 26。汎用版のリポジトリで `git log 690a975..874d154` を数えた実測）。

| # | 知見 | 根拠 | どう使う |
|---|---|---|---|
| 4-1 | 並列の担当は、知らせを待って止まる。終わっても報告しないことがある | インフラの担当が終わった後に約 10 時間報告を出さなかった（2026-12-20。統合の担当の記録で、Git に入っていない。汎用版の知見集 5-1） | 担当に出力のファイルを自分で読みに行かせる。リードは作業場所の最後の変更の時刻と未コミットの数を定点で見る |
| 4-2 | テストの結果は報告を信じない | 統合の担当の運営の記録（件数は記録していない） | 報告に、実行したコマンドと出力の「N passed」の行を貼らせる |
| 4-3 | 行き違いのメッセージは「最終」の 1 通で決め直す | 汎用版 0.4.0 の WBS の前後関係で、いったん実装した決めを取り消した（担当の判断の記録「110 再改の訂正」。Git に入っていない） | 前の指示の取り消しと新しい決めを 1 通にまとめる |
| 4-4 | 共有の名前（検査の記号・ID）は並列の担当の間でぶつかる | 汎用版 0.4.1 の作業中に spec_check の D10・D11 がぶつかっていた（汎用版の知見集 1-3 による。汎用版の担当が 2026-12-21 に作業場所を grep して確かめた。本書では確かめ直していない。統合で変わりうることは確認事項一覧の AI-10-6） | `/company-erp` の L0（`review-erp-docs.sh` の A〜K・M）に検査を足すときも、記号の一覧を先に見て、並列の担当には範囲を割り振る |
| 4-5 | 並列の担当は作業場所を分け、本体の作業ディレクトリで git を触らせない | 汎用版 0.4.0 の夜間の作業は、担当ごとに `git worktree` で作業場所を分けて進め、上のとおり統合した。本リポジトリでは観測データ（`.case-bank/` など）を hook が書き換え、PR #807 では 7 ファイル中 5 件が観測データだった（`/company-erp` の Skill の前処理の節に記録） | 並列の担当には `git worktree add` で作業場所を分けさせ、コミットは成果物のパスを明示する。作業ブランチでは観測データを add しない（観測データ自体は Git 管理対象で、main へ直接コミットする） |

---

## 5. 本リポジトリの決まりと文書に足す案

ここに挙げるものは**案だけ**で、本書では直していない。CLAUDE.md と `.claude/rules/` の変更、台帳の決定の追記はオーナーの判断が要る。

| # | 対象 | 足す・直す案 | 根拠 |
|---|---|---|---|
| 案 1 | CLAUDE.md の注意事項 | 「並列の担当の報告を信じず、テストの出力の『N passed』を自分で読む。待つときは知らせを待たず、作業場所の最後の変更の時刻と未コミットの数を見る」 | §4 の 4-1・4-2 |
| 案 2 | CLAUDE.md の注意事項 | 「Office の成果物（PowerPoint・Excel・Word）の最後の見た目の確かめは本物の Office でやる（WSL から PowerShell の COM で画像にできる）。LibreOffice では出ない崩れがある」 | 体制図の折れ線のコネクタの飛び出しをオーナーが PowerPoint で見つけた（2026-12-19） |
| 案 3 | 未決事項台帳の D-17 | 「残り」に、汎用版 0.4.0 で取り込んだ原文（議事録・問合せ一覧の回答・レビュー指摘の台帳）を Git に残す例外を、オーナーが 2026-12-20 に確かめた旨を書く | §3.2 |
| 案 4 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.8 | 仮の様式の表を、汎用版の今の形（自前の様式は PowerPoint、デジタル庁の様式は補足資料、様式の名前を人に見せない）に合わせる | §3.3 |
| 案 5 | [インプリメント設計「ドキュメント生成」](06-docs-generation.md) §2 | 形式ごとの現状の表（2026-12-07 実測で Word・PowerPoint は「無し」）に、汎用版で PowerPoint・Excel・HTML を YAML から生成し、手で直した文書を取り込む仕組みがあることを足す。本リポジトリの Skill から汎用版の生成器を使うかは決めていない | 汎用版 0.2.2・0.3.0 |
| 案 6 | `.claude/rules/review-pattern.md`（3 層レビューのパターン） | 「図の見た目のために文書どうしの関係（線）を黙って落とさない。描けないつながりは生成の出力に出し、落とすかはオーナーに聞く」 | 汎用版の知見集の 4-6 |

---

## 6. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| 知見を本リポジトリの CLAUDE.md と `.claude/rules/` に直接足す | 決まりを足すにはオーナーの判断が要る。本書では §5 に案として並べるだけにした |
| 汎用版の知見集の全文を本書に写す | 同じ知見を 2 か所で直すことになり、食い違う。本書は要約（§2）とリンクにし、本書だけの視点（§3〜§5）を書いた |
| [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.9 に追記する | 知見はハーネスの設計だけでなく、要件定義・基本設計・文書の様式・運営にまたがる。インプリメント設計「エージェントチームとハーネス」 §8.9 は試しの結果の記録として残し、知見は別の文書に分けた |

---

## 関連

- [汎用版の知見集（GitHub Pages）](https://sas-sasao.github.io/growthnow-harness/lessons.html) — 本書の §2 の元
- [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) — ハーネスの設計と試しの結果（§8.9）
- [インプリメント設計「ドキュメント生成」](06-docs-generation.md) — 形式ごとの現状と方式
- [PJ 運営ガイド（AI 駆動開発前提）](../pj-operation-guide.md) — 汎用版の PJ 運営ガイドラインの骨子
- [未決事項台帳](../open-questions.md) — D-17・D-18
