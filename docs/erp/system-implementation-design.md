# システムインプリメント設計（AI 駆動開発の標準化）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 方式設計（親・v0.2 素案）。詳細は [サブ設計 7 本](implementation/index.html) |
| 文書 ID | **AI-00** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3・E-5 |
| 更新日 | 2026-12-15（ツール・内容ごとのサブ設計に分割） |
| 対象 | AI 駆動開発で案件を実装するための仕組み一式 |
| 前提 | Claude Code × GitHub（`gh` 操作） / AWS または Vercel |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [未決事項台帳](open-questions.md) |

---

## 0. このドキュメントの方針

**既存の仕組みを正解と置かずに書きます。** 現在手元にある Skill 群は組織運営（日次配信・ダッシュボード・レポート）に寄っており、**案件を実装する工程はほとんど埋まっていません**。

そこで、

1. AI 駆動開発に**必要な仕組みを先に並べ**（§2）
2. 現状を**実測で突き合わせ**（§3）
3. 足りないものを**作る順に並べる**（§6）

という順で進めます。既存資産の整理は結果であって目的ではありません。

**本書は親です。** 必要な仕組みの一覧・現状・作る順・完了判定だけを持ち、ツール（Claude Code・GitHub・AWS）や内容（製品の標準・文書の書き出し・改修受付）ごとの設計は [サブ設計](implementation/index.html)に分けました（§4）。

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
  <path d="M126,278 H346 A8,8 0 0 1 354,286 V379 C287.9,397 184.1,365 118,379 V286 A8,8 0 0 1 126,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M119,304 H353" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="236.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-01 PJ 運営ガイド</text>
  <text x="236.0" y="324" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">どう進めるか</text>
  <text x="236.0" y="345" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">体制・ゲート・完了判定</text>
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AR アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AR-00〜06 製品の構造</text>
  <path d="M404,338 H624 A8,8 0 0 1 632,346 V384 C565.9,393 462.1,375 396,384 V346 A8,8 0 0 1 404,338 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M397,364 H631" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AI インプリメント設計</text>
  <text x="514.0" y="378" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AI-00 親 + AI-01〜07 開発の仕組み</text>
  <rect x="572" y="327" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="342" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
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
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 39・確認中 1 / 決定 15</text>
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
本書は中央の「どう作るか」にあたります。必要な図の一覧は[図の棚卸し](diagram-inventory.md)を参照してください。

---

## 1. 前提とする構成

<!-- diagram:e-04 -->

<svg viewBox="0 0 900 610" role="img" aria-label="前提とする構成。手元のローカル端末でオーナーが決め Claude Code が作り、クラウドの GitHub で回し、AWS または Vercel の実行環境に載せる。" style="width:100%;height:auto;min-width:min(100%,738px);max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shS" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlS" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="20" y="26" width="860" height="196" rx="18" fill="url(#gAS)" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="7 5"/>
  <circle cx="52" cy="52" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.88" stroke-linejoin="round"><rect x="45.452799999999996" y="45.452799999999996" width="13.0944" height="9.1264" rx="1.3888"/><path d="M42.873599999999996,57.1584 H61.126400000000004 l-1.5872,2.5792 H44.4608 Z"/></g>
  <text x="76" y="51" font-size="12.5" font-weight="700" fill="var(--text)">手元（ローカル端末）</text>
  <text x="76" y="67" font-size="10.5" fill="var(--muted)">オーナーの PC。ここで対話し、ここで AI が動く</text>
  <rect x="44" y="90" width="230" height="112" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shS)"/>
  <circle cx="78" cy="128" r="19" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.59" stroke-linecap="round"><circle cx="78" cy="123.0524" r="4.0052"/><path d="M70.6964,136.4816 a7.303599999999999,6.832399999999999 0 0 1 14.607199999999999,0"/></g>
  <text x="108" y="123" font-size="14.5" font-weight="700" fill="var(--text)">オーナー</text>
  <text x="108" y="143" font-size="11" fill="var(--muted)">人 — 決める・確かめる</text>
  <text x="68" y="174" font-size="10.5" fill="var(--muted)">範囲 / 優先順位 / 受入判定</text>
  <line x1="282" y1="146" x2="316" y2="146" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arAS)"/>
  <text x="299" y="136" text-anchor="middle" font-size="9.5" fill="var(--muted)">依頼</text>
  <rect x="324" y="90" width="532" height="112" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shS)"/>
  <circle cx="358" cy="128" r="19" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.12" stroke-linecap="round"><circle cx="358" cy="128" r="7.303599999999999"/><path d="M350.6964,128 h14.607199999999999"/><path d="M358,120.6964 v14.607199999999999"/><circle cx="358" cy="128" r="2.1203999999999996" fill="var(--accent)" stroke="none"/></g>
  <text x="388" y="123" font-size="14.5" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="388" y="143" font-size="11" fill="var(--muted)">AI — 作る（調査・設計・実装・文書・図）</text>
  <rect x="348" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linejoin="round"><path d="M359.28,157.2 h7.48 l3.96,3.96 v13.64 h-11.440000000000001 Z"/><path d="M361.92,166.44 h6.16"/><path d="M361.92,169.96 h6.16"/></g>
  <text x="404" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Skill</text>
  <rect x="450" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="2.42" stroke-linecap="round"><circle cx="467" cy="161.38" r="3.74"/><path d="M460.18,173.92 a6.82,6.38 0 0 1 13.64,0"/></g>
  <text x="506" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Subagent</text>
  <rect x="552" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linejoin="round"><path d="M569,157.2 l6.82,2.8600000000000003 v5.5 a9.9,9.9 0 0 1 -6.82,9.24 a9.9,9.9 0 0 1 -6.82,-9.24 v-5.5 Z"/></g>
  <text x="608" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Rules</text>
  <rect x="654" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98"><ellipse cx="671" cy="160.5" rx="7.260000000000001" ry="2.8600000000000003"/><path d="M663.74,160.5 v11.0 a7.260000000000001,2.8600000000000003 0 0 0 14.520000000000001,0 v-11.0"/><path d="M663.74,166 a7.260000000000001,2.8600000000000003 0 0 0 14.520000000000001,0"/></g>
  <text x="710" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Memory</text>
  <rect x="756" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linecap="round"><path d="M767.5,158.3 v5.5 a5.5,5.5 0 0 0 11.0,0 v-5.5"/><path d="M770.58,156.76 v3.3"/><path d="M775.42,156.76 v3.3"/><path d="M773,169.3 v5.5"/></g>
  <text x="812" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">MCP</text>
  <line x1="450" y1="222" x2="450" y2="254" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arS)"/>
  <text x="462" y="244" font-size="10.5" fill="var(--muted)">gh コマンドで送る</text>
  <path d="M20,52 a16,16 0 0,1 2,-31 a22,22 0 0,1 41,-6 a17,17 0 0,1 20,17 a15,15 0 0,1 -3,20 Z" transform="translate(-13.6,245.5) scale(9.0909,3.1250)" fill="color-mix(in srgb,var(--ok) 8%,var(--bg2))" stroke="var(--ok)" stroke-width="2" vector-effect="non-scaling-stroke" filter="url(#shlS)"/>
  <circle cx="300" cy="318" r="21" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="2.47" stroke-linecap="round"><circle cx="293.49" cy="310.839" r="2.9946"/><circle cx="293.49" cy="326.0724" r="2.9946"/><circle cx="307.5516" cy="310.839" r="2.9946"/><path d="M293.49,313.8336 V323.0778"/><path d="M307.5516,313.8336 v4.1664 a5.859,5.859 0 0 1 -5.859,5.859 h-2.3436"/></g>
  <text x="334" y="312" font-size="15" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="334" y="331" font-size="10.5" fill="var(--muted)">クラウド / ソース管理・自動実行</text>
  <rect x="480" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="513" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">Issue</text>
  <rect x="554" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="587" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">PR</text>
  <rect x="628" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="661" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">Actions</text>
  <text x="480" y="350" font-size="10" fill="var(--muted)">画面操作に依存しない。AI も同じ経路で触れる</text>
  <line x1="450" y1="404" x2="450" y2="436" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arS)"/>
  <text x="462" y="426" font-size="10.5" fill="var(--muted)">デプロイ</text>
  <path d="M20,52 a16,16 0 0,1 2,-31 a22,22 0 0,1 41,-6 a17,17 0 0,1 20,17 a15,15 0 0,1 -3,20 Z" transform="translate(-13.6,427.5) scale(9.0909,3.1250)" fill="color-mix(in srgb,var(--info) 8%,var(--bg2))" stroke="var(--info)" stroke-width="2" vector-effect="non-scaling-stroke" filter="url(#shlS)"/>
  <text x="450" y="478" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">実行環境（クラウド）</text>
  <rect x="224" y="492" width="180" height="62" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" filter="url(#shS)"/>
  <circle cx="256" cy="523" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.79"><rect x="247.7788" y="514.3572" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="516.5706" r="0.7378" fill="var(--info)" stroke="none"/><rect x="247.7788" y="520.6812000000001" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="522.8946000000001" r="0.7378" fill="var(--info)" stroke="none"/><rect x="247.7788" y="527.0052000000001" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="529.2186" r="0.7378" fill="var(--info)" stroke="none"/></g>
  <text x="282" y="517" font-size="13.5" font-weight="700" fill="var(--text)">AWS</text>
  <text x="282" y="535" font-size="9.5" fill="var(--muted)">基幹データ・長時間処理</text>
  <rect x="496" y="492" width="180" height="62" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" filter="url(#shS)"/>
  <circle cx="528" cy="523" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90" stroke-linecap="round"><path d="M522.73,515.622 v5.27 a5.27,5.27 0 0 0 10.54,0 v-5.27"/><path d="M525.6812,514.1464 v3.1619999999999995"/><path d="M530.3188,514.1464 v3.1619999999999995"/><path d="M528,526.162 v5.27"/></g>
  <text x="554" y="517" font-size="13.5" font-weight="700" fill="var(--text)">Vercel</text>
  <text x="554" y="535" font-size="9.5" fill="var(--muted)">画面・素早い提供</text>
  <text x="450" y="528" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--muted)">または</text>
  <text x="450" y="574" text-anchor="middle" font-size="10.5" fill="var(--warn)">本番は AWS、PoC 段階は Vercel（D-12）。Vercel を扱う標準は現状 0 件</text>
</svg>

<!-- /diagram:e-04 -->



---

## 2. AI 駆動開発に必要な仕組み（網羅）

工程順に、**何が必要か**を先に列挙します。

### 2.1 工程の仕組み

| # | 仕組み | 何をするもの |
|---|---|---|
| L-01 | リポジトリ立ち上げ | 初期構成、規約、エージェント、接続設定の一括配置 |
| L-02 | 要求ヒアリング | 人から要求を引き出し、構造化する |
| L-03 | 要件定義 | 要求 → 要件化、スコープと対象外の確定 |
| L-04 | 見積もり | 規模・工数・コストの算定 |
| L-05 | 基本設計 | アーキ方針、データモデル、方式 |
| L-06 | 詳細設計 | 画面・IF・テーブル・処理 |
| L-07 | 設計レビュー | 多観点（アーキ / データ / セキュリティ） |
| L-08 | 実装 | コード生成、規約準拠 |
| L-09 | テスト設計・実装 | 単体 / 結合 / E2E |
| L-10 | **受入判定** | **受入条件に対する合否を証拠で判定** |
| L-11 | コードレビュー | 機械 / 構造 / 内容の多層 |
| L-12 | CI/CD | ビルド・テスト・デプロイ |
| L-13 | IaC | インフラのコード化 |
| L-14 | リリース・ロールバック | 手順と実行 |
| L-15 | 監視・障害対応 | 検知、切り分け、ポストモーテム |
| L-16 | ドキュメント生成 | HTML / Word / Excel / PowerPoint |
| L-17 | 図の生成 | 構成図、業務フロー、ER 図 |
| L-18 | **顧客からの改修受付** | 顧客操作を起点に安全に変更を起こす |
| **L-19** | **マスタ統合（データハブ）** | 共通マスタの採番・承認・配信 |
| **L-20** | **イベント連携基盤** | 確定した業務イベントを配り、取りこぼさない |
| **L-21** | **既存アプリの統合／連携** | 動いている販売・生産をどう組み込むか |

### 2.2 横断の仕組み

| # | 仕組み | 何をするもの |
|---|---|---|
| X-01 | Subagent カタログ | 役割の標準定義。命名・責務・権限 |
| X-02 | Skill カタログ | 工程手順の標準定義 |
| X-03 | ルール体系 | 守らせる制約。AI が読む |
| X-04 | Memory 運用 | 案件を越えて持ち越す事実 |
| X-05 | Plugin 配布 | 他メンバー・他案件への展開 |
| X-06 | 秘密情報管理 | トークン・鍵の扱い |
| X-07 | 権限設計 | AI に何を許すか／許さないか |
| X-08 | 完了判定の規律 | 主張ではなく証拠（[運営ガイド §7](pj-operation-guide.md)） |
| X-09 | 記録と学習 | 実行記録の蓄積と再利用 |
| X-10 | コスト管理 | AI 実行コストの制御 |
| **X-11** | **共通データ構造の標準** | 共通マスタ・共通トランザクションのスキーマと採番 |
| **X-12** | **イベント定義の版管理** | イベント名・項目・互換性の決まり |

---

## 3. 現状との突き合わせ（実測 2026-12-07）

### 3.1 手元の資産

| | cc-sier-organization | decision-cockpit |
|---|---|---|
| Skill | 18 | 8 |
| Subagent | 20 | 11 |
| ルール | 9 | 11 |
| 性格 | **組織運営**（配信・レポート・ダッシュボード） | **開発工程**（基本設計→詳細設計→レビュー→受入検証） |
| **共通 Subagent** | **0 件** | |

**同じ人が同じツールで回している 2 リポジトリで、31 エージェント中の共通はゼロです。** 命名も `-developer` と `-engineer` で割れています。

> ただし **decision-cockpit 側の Skill 構成（`basic-design` / `detailed-design` / `design-review` / `verify-acceptance` / `add-migration`）は、本書が必要とする工程の形に近い**です。標準の出発点はこちらに置くほうが近道と考えます。

### 3.2 必要な仕組みの充足状況

| # | 仕組み | 状況 | 根拠（実測） |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | 🔶 一部 | `/company-spawn` はあるが初期構成の標準が未定義 |
| L-02 | 要求ヒアリング | 🔶 一部 | `/company-sheet` の前半が壁打ち型。汎用化されていない |
| L-03 | 要件定義 | ❌ **無し** | 要件定義を通す Skill が無い |
| L-04 | 見積もり | ❌ **無し** | AWS コスト概算のみ |
| L-05 | 基本設計 | ❌ 本リポジトリに無し | decision-cockpit に `basic-design` あり |
| L-06 | 詳細設計 | ❌ 本リポジトリに無し | decision-cockpit に `detailed-design` あり |
| L-07 | 設計レビュー | ❌ 本リポジトリに無し | decision-cockpit に多観点レビュアー 3 種あり |
| L-08 | 実装 | ❌ 標準無し | 役割エージェントはあるが工程手順が無い |
| L-09 | テスト | ❌ 標準無し | — |
| L-10 | **受入判定** | ❌ **無し** | 「受入 / acceptance」を含む Skill **0 件** |
| L-11 | コードレビュー | 🔶 一部 | 3 層レビューは**成果物（図・文書）向け**。コード向けでない |
| L-12 | CI/CD | 🔶 一部 | Actions は 8 本あるが運営自動化。案件用テンプレ無し |
| L-13 | IaC | 🔶 一部 | AWS 用 MCP はあるが標準手順が無い |
| L-14 | リリース | ❌ **無し** | 「デプロイ」Skill **0 件**、Vercel 関連 **0 件** |
| L-15 | 監視・障害 | ❌ 無し | 役割エージェントのみ |
| L-16 | ドキュメント生成 | 🔶 **Excel のみ** | `/company-sheet`（xlsx）。**Word / PowerPoint 無し**、実績も xlsx 1 本 |
| L-17 | 図の生成 | ✅ あり | `/company-diagram` 他 3 種 |
| L-18 | 顧客改修受付 | 🔶 参照実装あり | decision-cockpit の card-review（[07](implementation/07-change-intake.md)） |
| X-01 | Subagent カタログ | ❌ 不整合 | **共通 0 件**、命名規則なし |
| X-02 | Skill カタログ | 🔶 一部 | 台帳はあるが **3 件が真ソース未同期** |
| X-03 | ルール体系 | ✅ あり | 9 本。ただし変更に人のレビューが無い |
| X-04 | Memory 運用 | 🔶 一部 | 8 件。運用基準が未定義 |
| X-05 | Plugin 配布 | 🔶 一部 | 構造はあるが版管理・配布手順が未確立 |
| X-06 | 秘密情報管理 | 🔶 一部 | 個別対応。標準なし |
| X-07 | 権限設計 | ❌ 無し | AI に許す操作の定義が無い |
| X-08 | 完了判定 | ❌ **機能していない** | `completed` 237 件中 **92.4%** が未検証事項を書いていない |
| X-09 | 記録と学習 | ✅ あり | タスク記録 + 学習蓄積の仕組みあり |
| X-10 | コスト管理 | 🔶 一部 | 方針設定のみ |
| L-19 | マスタ統合 | ❌ **無し** | 方式案は [アーキテクチャ システム構成](architecture/02-system.md)。標準は未着手 |
| L-20 | イベント連携 | ❌ **無し** | 基盤の選定も未（Q-34） |
| L-21 | 既存アプリ統合 | ❌ **無し** | 既存の中身が未確認（Q-29 / Q-30） |
| X-11 | 共通データ構造 | ❌ **無し** | [05](implementation/05-product-standards.md) で扱う |
| X-12 | イベント定義 | ❌ **無し** | [05](implementation/05-product-standards.md) で扱う |

**集計: ✅ 3 / 🔶 13 / ❌ 17（計 33 項目）。** 案件実装の中核（要件定義・設計・受入・リリース）に加え、
**2026-12-09 に追加したプロダクト側の 5 項目（L-19〜L-21 / X-11・X-12）も全て未着手**です。

---

## 4. サブ設計の構成

<!-- diagram:o-09 -->

<svg viewBox="0 0 1000 436" role="img" aria-label="インプリメント設計の構成。親のシステムインプリメント設計（必要な仕組み 33 項目・現状・作る順・完了判定）の下に、3 つのまとまりでサブ設計 7 本を置く。AI 駆動開発: 01 環境（Claude Code）、02 知識からの生成。ソリューション: 03 GitHub、04 クラウド（AWS / Vercel）。プロダクトと周辺: 05 プロダクトの標準、06 ドキュメント生成、07 顧客改修受付。各箱に扱う仕組みの ID を添えている。" style="width:100%;height:auto;min-width:min(100%,820px);max-width:1000px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arO090" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arO091" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shO09" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="22.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">親は「何が要るか・いまどうか・作る順・完了判定」、サブはツールと内容ごとの設計</text>
  <rect x="270" y="38" width="460" height="72" rx="7.2" fill="var(--bg3)" stroke="var(--text)" stroke-width="2" filter="url(#shO09)"/><text x="500" y="62.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">システムインプリメント設計（親）</text><text x="500" y="78.3" text-anchor="middle" font-size="11.2" fill="var(--muted)">必要な仕組み 33 項目（L-01〜L-21・X-01〜X-12）</text><text x="500" y="94.6" text-anchor="middle" font-size="11.2" fill="var(--muted)">現状の突き合わせ・作る順・完了判定（L-10・X-08）</text>
  <rect x="20" y="156" width="300" height="236" rx="9.44" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="34" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">AI 駆動開発</text>
  <text x="34" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">Claude Code に何を置き、何を読ませて作らせるか</text>
  <rect x="350" y="156" width="300" height="236" rx="9.44" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="364" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--ok)">ソリューション</text>
  <text x="364" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">置く・つなぐ・守る場所（A-10 の下段）</text>
  <rect x="680" y="156" width="300" height="236" rx="9.44" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="694" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">プロダクトと周辺</text>
  <text x="694" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">製品の決まりと、成果物・顧客との接点</text>
  <rect x="36" y="206" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="236.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">01 環境（Claude Code）</text><text x="170" y="251.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CLAUDE.md・Skill・Subagent・ルール・Memory・Plugin</text><text x="170" y="265.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-01 / X-01〜X-07 / X-10</text>
  <rect x="36" y="298" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="328.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">02 知識からの生成</text><text x="170" y="343.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">台帳・検査 V1〜V8・再現テスト（06 の実装）</text><text x="170" y="357.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-05 / L-07</text>
  <rect x="366" y="206" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shO09)"/><text x="500" y="236.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">03 GitHub</text><text x="500" y="251.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue・PR・Actions・CODEOWNERS・ルールセット</text><text x="500" y="265.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-11 / L-12</text>
  <rect x="366" y="298" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shO09)"/><text x="500" y="328.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">04 クラウド（AWS / Vercel）</text><text x="500" y="343.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">選び方・G3 で AWS を使うところ</text><text x="500" y="357.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-13 / L-14</text>
  <rect x="696" y="206" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="221.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">05 プロダクトの標準</text><text x="830" y="237.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">共通マスタ・API・イベント・テナント・監査</text><text x="830" y="252.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">X-11 / X-12 / L-19〜L-21</text>
  <rect x="696" y="266" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="281.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">06 ドキュメント生成</text><text x="830" y="297.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">MD 原本 → HTML・Word・PowerPoint</text><text x="830" y="312.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">L-16</text>
  <rect x="696" y="326" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="341.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">07 顧客からの改修受付</text><text x="830" y="357.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">画面 → CI → AI → 記録</text><text x="830" y="372.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">L-18</text>
  <text x="20" y="418.6" text-anchor="start" font-size="10" fill="var(--muted)">紫の矢印 = 02 が使う設定・基盤（承認と検査は 03、G3 の AWS は 04）　サブ設計がまだ無い仕組み: L-02〜L-04・L-06・L-08・L-09・L-15・L-17・X-09（親 §4.2）</text>
  <path d="M400,110 L400,133 L170,133 L170,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M500,110 L500,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M600,110 L600,133 L830,133 L830,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M304,322 L335,322 L335,247 L366,247" fill="none" stroke="var(--accent2)" stroke-width="1.5" marker-end="url(#arO090)"/>
  <path d="M304,356 L366,356" fill="none" stroke="var(--accent2)" stroke-width="1.5" marker-end="url(#arO090)"/>
</svg>

<!-- /diagram:o-09 -->

**AI 駆動開発の仕組みを、ツールと内容で 7 本に分けました。** 親（本書）は「何が要るか・いまどうか・どの順で作るか・どう完了を判定するか」だけを持ちます。

| # | サブ設計 | 扱う仕組み |
|---|---|---|
| 01 | [AI 駆動開発の環境（Claude Code）](implementation/01-claude-code.md) | L-01 / X-01〜X-07 / X-10 |
| 02 | [知識からデータモデル・アプリ構成を作る](implementation/02-knowledge-generation.md) | L-05 / L-07（X-11 を適用する側） |
| 03 | [GitHub](implementation/03-github.md) | L-11 / L-12 |
| 04 | [クラウド（AWS / Vercel）](implementation/04-cloud.md) | L-13 / L-14 |
| 05 | [プロダクトの標準](implementation/05-product-standards.md) | X-11 / X-12 / L-19〜L-21 |
| 06 | [ドキュメント生成](implementation/06-docs-generation.md) | L-16 |
| 07 | [顧客からの改修受付](implementation/07-change-intake.md) | L-18 |

### 4.1 分け方

| まとまり | サブ設計 | 分けた理由 |
|---|---|---|
| **AI 駆動開発** | 01 環境 / 02 知識からの生成 | Claude Code に何を置き、何を読ませて何を作らせるか。[06 AI 駆動開発の将来像](architecture/06-ai-driven-future.md)の実装に当たる |
| **ソリューション** | 03 GitHub / 04 クラウド | 置く・つなぐ・守る場所。06 のブループリント（A-10）の「ソリューション」の行と同じ切り方 |
| **プロダクトと周辺** | 05 プロダクトの標準 / 06 ドキュメント生成 / 07 顧客改修受付 | 製品そのものの決まりと、成果物・顧客との接点 |

採らなかった分け方:

| 案 | 採らなかった理由 |
|---|---|
| 1 本のまま | 900 行を超え、GitHub だけ・AWS だけを読みたい人が探せない。06 の実装を足すとさらに伸びる |
| 工程（L-NN）ごとに 1 本 | 33 本になり、多くは中身が無い（§3.2 で ❌ が 17 件）。同じツールの設定が工程ごとに散らばる |

**サブ設計どうしの参照は番号で書きます**（例: 02 の承認の設定は 03 §3）。アーキテクチャ文書の 02・04・05 と紛れる箇所では「アーキ 05」「インプリメント 02」と書き分けます。親の §2 の ID（L-NN / X-NN）は全サブで共通です。

### 4.2 まだサブ設計が無い仕組み

L-02 要求ヒアリング・L-03 要件定義・L-04 見積もり・L-06 詳細設計・L-08 実装・L-09 テスト・L-15 監視・障害対応・L-17 図の生成・X-09 記録と学習には、まだサブ設計がありません。
L-10 受入判定と X-08 完了判定は §5 に置いています。**§6 の第 1 段階にある L-03 要件定義は、作るときにサブ設計を足す**想定です。

---

## 5. 検証と完了判定（X-08）

[運営ガイド §7](pj-operation-guide.md) の規律を、仕組みとして埋め込みます。

| 仕組み | 内容 |
|---|---|
| 受入条件 | 設計時に書く。実装後に書かない |
| 受入判定 | 条件ごとに合否と**証拠**を出す（L-10。**現状 0 件**） |
| 完了報告 | 未検証事項の記載を必須にする |
| 記録 | 記載が無い完了を検出できるようにする |

---

## 6. 作る順

❌ 12 件すべては一度に作れません。**GrowthNow の 1 月締切に効く順**に並べます。

| 段階 | 作るもの | 理由 |
|---|---|---|
| **第 1** | L-03 要件定義 / L-16 Word・PowerPoint 書き出し | **1 月の成果物に直結** |
| **第 2** | X-01 Subagent カタログ / X-02 Skill カタログ整理 | 以降すべての土台 |
| **第 3** | L-05 基本設計 / L-07 設計レビュー | 概要設計に直結 |
| **第 4** | L-10 受入判定 / X-08 完了判定 | **緑なのに使えない**を止める |
| **第 5** | L-01 リポジトリ立ち上げ / X-05 Plugin 配布 | 横展開 |
| **第 6** | L-12 CI/CD / L-13 IaC / L-14 リリース | 実装フェーズまでに |
| **第 7** | L-18 顧客改修受付 | 製品機能。要件が固まってから |

> **第 1 と第 2 を 12 月中に終えないと 1 月が回りません。** 第 3 以降は 1 月以降でも間に合います。

---

## 7. このドキュメントで確認していないこと

1. **実際に動かして検証していない**。§6 の順序は見積もりであって実績ではない
2. **社内に既存の開発標準があるかを確認していない**（Q-24）。あれば本書と衝突する
3. §3.2 の充足判定は**キーワード検索と目視**によるもので、取りこぼしの可能性がある
4. 必要な仕組み（L-01〜L-21 / X-01〜X-12）の**粒度が適切かは未検証**。実際に使うと割り直しが要るはず
5. 工数を**見積もっていない**。§6 の各段階が何日かは不明
6. サブ設計への分割（2026-12-15）は章の移動で、中身は書き換えていない。旧 §11 の「Word / PowerPoint の変換」「card-review の動作」「AWS / Vercel の選択基準」は、それぞれ 06・07・04 の末尾に移した
7. ツール 3 本・内容 3 本・生成 1 本という分け方が、案件が進んで仕組みが増えたときにも保てるかは確かめていない

---

## 関連

- [サブ設計（7 本）](implementation/index.html) — 01 環境 / 02 知識からの生成 / 03 GitHub / 04 クラウド / 05 プロダクトの標準 / 06 ドキュメント生成 / 07 顧客改修受付
- [PJ 運営ガイド](pj-operation-guide.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
- [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) — 何を作りたいか。実装は[サブ設計 02](implementation/02-knowledge-generation.md)
