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

<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。縦軸は段階（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。現在開いているページを現在地として強調している。" style="width:100%;height:auto;max-width:944px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="792.0" y="320" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">文書 33 件 / 1 月必須 18</text>
  <path d="M682,338 H902 A8,8 0 0 1 910,346 V379 C843.9,397 740.1,365 674,379 V346 A8,8 0 0 1 682,338 Z" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M675,364 H909" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="792.0" y="356" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">図の棚卸し</text>
  <text x="792.0" y="380" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">図 27 件 / 1 月必須 18</text>
  <line x1="236.0" y1="394" x2="236.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="394" x2="514.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="792.0" y1="394" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="236.0" y1="408" x2="792.0" y2="408" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="514.0" y1="408" x2="514.0" y2="430" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ah)"/>
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--border2)" stroke-width="1" opacity="0.55"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 28 / 決定 6</text>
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

### 1.0 開発の全体図

**誰が・いつ・どこで・何を使って**作るのかを 1 枚にしたもの。
縦が担い手と場所、横が工程、各セルが使うツールです。

<!-- diagram:o-07 -->

<svg viewBox="0 0 1070 570" role="img" aria-label="開発の全体図。縦軸は担い手と場所（オーナー・Claude Code・GitHub・実行環境）、横軸は工程（決める・作る・検証する・公開する・動かす）、各セルに使うツールを示している。" style="width:100%;height:auto;max-width:1070px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><filter id="shL" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="198" y="34" width="856" height="34" rx="8" fill="var(--bg4)" stroke="var(--border2)"/>
  <text x="99.0" y="56" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="1">誰が / どこで ↓</text>
  <text x="198" y="26" font-size="11.5" font-weight="700" fill="var(--accent2)" letter-spacing="1">いつ →</text>
  <text x="278.0" y="56" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">決める</text>
  <text x="452.0" y="56" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">作る</text>
  <line x1="365.0" y1="38" x2="365.0" y2="64" stroke="var(--border2)"/>
  <text x="626.0" y="56" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">検証する</text>
  <line x1="539.0" y1="38" x2="539.0" y2="64" stroke="var(--border2)"/>
  <text x="800.0" y="56" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">公開する</text>
  <line x1="713.0" y1="38" x2="713.0" y2="64" stroke="var(--border2)"/>
  <text x="974.0" y="56" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">動かす</text>
  <line x1="887.0" y1="38" x2="887.0" y2="64" stroke="var(--border2)"/>
  <rect x="16" y="78" width="1038" height="94" rx="10" fill="var(--bg3)" stroke="var(--border2)" opacity=".55"/>
  <rect x="16" y="78" width="166" height="94" rx="10" fill="var(--bg4)" stroke="var(--accent2)" stroke-width="2" filter="url(#shL)"/>
  <rect x="16" y="78" width="6" height="94" rx="3" fill="var(--accent2)"/>
  <circle cx="48" cy="114" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.18" stroke-linecap="round"><circle cx="48" cy="109.8336" r="3.3728000000000002"/><path d="M41.8496,121.1424 a6.1504,5.7536 0 0 1 12.3008,0"/></g>
  <text x="72" y="111" font-size="13" font-weight="700" fill="var(--text)">オーナー</text>
  <text x="72" y="128" font-size="9" fill="var(--muted)">人 / 手元の端末</text>
  <rect x="16" y="184" width="1038" height="94" rx="10" fill="var(--bg3)" stroke="var(--border2)" opacity=".55"/>
  <rect x="16" y="184" width="166" height="94" rx="10" fill="var(--bg4)" stroke="var(--accent)" stroke-width="2" filter="url(#shL)"/>
  <rect x="16" y="184" width="6" height="94" rx="3" fill="var(--accent)"/>
  <circle cx="48" cy="220" r="16" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.79" stroke-linecap="round"><circle cx="48" cy="220" r="6.1504"/><path d="M41.8496,220 h12.3008"/><path d="M48,213.8496 v12.3008"/><circle cx="48" cy="220" r="1.7855999999999999" fill="var(--accent)" stroke="none"/></g>
  <text x="72" y="217" font-size="13" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="72" y="234" font-size="9" fill="var(--muted)">AI / 手元で実行</text>
  <rect x="16" y="290" width="1038" height="94" rx="10" fill="var(--bg3)" stroke="var(--border2)" opacity=".55"/>
  <rect x="16" y="290" width="166" height="94" rx="10" fill="var(--bg4)" stroke="var(--ok)" stroke-width="2" filter="url(#shL)"/>
  <rect x="16" y="290" width="6" height="94" rx="3" fill="var(--ok)"/>
  <circle cx="48" cy="326" r="16" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.88" stroke-linecap="round"><circle cx="43.04" cy="320.544" r="2.2816"/><circle cx="43.04" cy="332.1504" r="2.2816"/><circle cx="53.7536" cy="320.544" r="2.2816"/><path d="M43.04,322.8256 V329.8688"/><path d="M53.7536,322.8256 v3.1744 a4.464,4.464 0 0 1 -4.464,4.464 h-1.7855999999999999"/></g>
  <text x="72" y="323" font-size="13" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="72" y="340" font-size="9" fill="var(--muted)">クラウド / gh</text>
  <rect x="16" y="396" width="1038" height="94" rx="10" fill="var(--bg3)" stroke="var(--border2)" opacity=".55"/>
  <rect x="16" y="396" width="166" height="94" rx="10" fill="var(--bg4)" stroke="var(--info)" stroke-width="2" filter="url(#shL)"/>
  <rect x="16" y="396" width="6" height="94" rx="3" fill="var(--info)"/>
  <circle cx="48" cy="432" r="16" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.69"><rect x="40.2624" y="423.86560000000003" width="15.475200000000001" height="4.166399999999999" rx="1.0912"/><circle cx="42.8416" cy="425.9488" r="0.6944" fill="var(--info)" stroke="none"/><rect x="40.2624" y="429.8176" width="15.475200000000001" height="4.166399999999999" rx="1.0912"/><circle cx="42.8416" cy="431.9008" r="0.6944" fill="var(--info)" stroke="none"/><rect x="40.2624" y="435.7696" width="15.475200000000001" height="4.166399999999999" rx="1.0912"/><circle cx="42.8416" cy="437.8528" r="0.6944" fill="var(--info)" stroke="none"/></g>
  <text x="72" y="429" font-size="13" font-weight="700" fill="var(--text)">実行環境</text>
  <text x="72" y="446" font-size="9" fill="var(--muted)">AWS または Vercel</text>
  <rect x="198" y="92" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="278.0" y="119" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">範囲・優先順位を決める</text>
  <rect x="208" y="130" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="278.0" y="144" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">対話 / 未決事項台帳</text>
  <rect x="546" y="92" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="626.0" y="119" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">受入判定・目視確認</text>
  <rect x="556" y="130" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="626.0" y="144" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">スクリーンショットを見る</text>
  <rect x="720" y="92" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="800.0" y="119" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">マージを承認</text>
  <rect x="730" y="130" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="800.0" y="144" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">PR レビュー</text>
  <rect x="198" y="198" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="278.0" y="225" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">論点を構造化</text>
  <rect x="208" y="236" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="278.0" y="250" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">Skill（論点）</text>
  <rect x="372" y="198" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="452.0" y="220" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">調査・設計</text>
  <text x="452.0" y="236" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">実装・文書・図</text>
  <rect x="382" y="236" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="452.0" y="250" text-anchor="middle" font-size="9.0" font-weight="700" fill="var(--accent)">Skill / Subagent / Memory</text>
  <rect x="546" y="198" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="626.0" y="225" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">L0 → L1 → L2 を通す</text>
  <rect x="556" y="236" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="626.0" y="250" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent)">検査スクリプト / Playwright</text>
  <rect x="720" y="198" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="800.0" y="225" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ブランチ・PR を作る</text>
  <rect x="730" y="236" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="800.0" y="250" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">gh コマンド</text>
  <rect x="546" y="304" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="626.0" y="331" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">CI で再検証</text>
  <rect x="556" y="342" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)" stroke-width="1"/>
  <text x="626.0" y="356" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">Actions</text>
  <rect x="720" y="304" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="800.0" y="331" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">マージして配信</text>
  <rect x="730" y="342" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)" stroke-width="1"/>
  <text x="800.0" y="356" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">Actions / Pages</text>
  <rect x="894" y="304" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="974.0" y="331" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">課題と進捗を残す</text>
  <rect x="904" y="342" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)" stroke-width="1"/>
  <text x="974.0" y="356" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">Issue / Projects</text>
  <rect x="720" y="410" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="800.0" y="437" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">デプロイ</text>
  <rect x="730" y="448" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--info) 14%,transparent)" stroke="var(--info)" stroke-width="1"/>
  <text x="800.0" y="462" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--info)">IaC（未標準）</text>
  <rect x="894" y="410" width="160" height="66" rx="9" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" filter="url(#shL)"/>
  <text x="974.0" y="437" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">稼働・監視</text>
  <rect x="904" y="448" width="140" height="20" rx="10" fill="color-mix(in srgb,var(--info) 14%,transparent)" stroke="var(--info)" stroke-width="1"/>
  <text x="974.0" y="462" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--info)">未標準</text>
  <text x="198" y="516" font-size="10.5" fill="var(--muted)">決めるのは人、作るのは AI、回すのは仕組み。検証だけは人と AI の両方が入る</text>
  <rect x="198" y="534" width="14" height="14" rx="4" fill="var(--accent2)"/>
  <text x="220" y="546" font-size="11.5" fill="var(--muted)">人が担う</text>
  <rect x="398" y="534" width="14" height="14" rx="4" fill="var(--accent)"/>
  <text x="420" y="546" font-size="11.5" fill="var(--muted)">AI が担う</text>
  <rect x="598" y="534" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="620" y="546" font-size="11.5" fill="var(--muted)">仕組みが自動で担う</text>
  <rect x="798" y="534" width="14" height="14" rx="4" fill="var(--info)"/>
  <text x="820" y="546" font-size="11.5" fill="var(--muted)">標準が未整備</text>
  <text x="16" y="546" font-size="11.5" font-weight="700" fill="var(--text)">凡例</text>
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
