# 00 — アーキテクチャ全体像（ブループリント）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-00** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | B-1・E-1・E-8・G-3 |
| 対象 | GrowthNow の製品構造。何をどこに置き、どこが何の正本になるか |
| 経緯 | 2026-12-09 まで [PJ 運営ガイド](../pj-operation-guide.md) §1.5 に置いていた内容を移設。2026-12-16 に旧 08（GrowthNow 全体イメージ詳細）を §1.1・§1.3〜§1.5・§5.2 に統合（オーナー指示の文書再編） |
| 関連 | [ビジネスアーキテクチャ](01-business.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

---
## 0. この文書の立ち位置

**「どう作るか」のうち、製品の構造を扱う文書群です。** 開発の仕組み（AI 駆動開発の標準化）は
[システムインプリメント設計](../system-implementation-design.md)、進め方は
[PJ 運営ガイド](../pj-operation-guide.md)が扱います。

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
  <path d="M404,278 H624 A8,8 0 0 1 632,286 V324 C565.9,333 462.1,315 396,324 V286 A8,8 0 0 1 404,278 Z" fill="color-mix(in srgb,var(--accent) 12%,var(--bg2))" stroke="var(--accent)" stroke-width="3" filter="url(#shD)"/>
  <path d="M397,304 H631" stroke="var(--accent)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AR アーキテクチャ</text>
  <text x="514.0" y="318" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AR-00〜06 製品の構造</text>
  <rect x="572" y="267" width="60" height="21" rx="10.5" fill="var(--accent)"/>
  <text x="602" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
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

### このシリーズの構成

| # | 文書 | 答える問い | 状態 |
|---|---|---|---|
| 00 | **全体像**（本書） | 何をどこに置くか。いまどこまでできているか。ブループリントの配置のまま、事業・製品・開発・請負までを 1 枚にするとどうなるか（図 A-20） | 初版（§1.1 の A-20 は**素案**。読み取りにオーナー未確認の解釈を含む） |
| 01 | [ビジネスアーキテクチャ](01-business.md) | この仕組みで業務の何が減り、何が売上になるか | 初版（**削減額は未算出**） |
| 02 | [システム構成](02-system.md) | 正本・連携・データベース・レイヤーをどう切るか | 初版 |
| 03 | [インフラ構成](03-infrastructure.md) | どの技術とサービスを使い、データがどう流れるか | **仮案**（前提 7 件を仮置き。費用は未試算） |
| 04 | [データモデル — マスタと取引](04-data.md) | **何を持つか。** どのマスタを MDM のゴールデンマスタにし、どれを各アプリに残すか。複数のアプリにまたがる取引のうち何を共通にし、取引テーブルをどう汎化するか | **叩き台**（Q-40 の判断材料。既存アプリの中身は未確認） |
| 05 | [データの置き場所と管理](05-data-future.md) | **どこに置き・どう流すか。** リアルタイムの共通をサービス HUB、唯一の正式データをデータ HUB に置く構成と同期 API。意味（メタデータ）をどう管理し、人と AI が同じ定義で使うか（AWS / GitHub / Claude の候補） | §1 は**比較の素案**（方式は未決 N21）、§4 以降は**将来像**（どの製品も動かしていない） |
| 06 | [AI 駆動開発の将来像](06-ai-driven-future.md) | 業務とデータの知識を Claude Code に渡し、案件に合ったデータモデルとアプリ構成を作らせるには何が要るか。GitHub での作業の流れを含む | **将来像の素案**（どれも作っていない）。実装はインプリメント設計のサブ 02〜04 へ移した |

**07・08 は欠番です。** 2026-12-16 の再編（オーナー指示）で、旧 07（共通トランザクションと 2 つの HUB）は 04（取引）と 05（HUB）へ、旧 08（全体イメージ詳細）は本書 §1.1・§1.3〜§1.5・§5.2 へ移しました。旧ファイルには移設先の案内だけを残しています。図の ID と論点の番号（N1〜N30）は変えていません。

> **§1 の 2 枚（全体イメージ詳細 A-20・全体図 A-01）だけは [PJ 運営ガイド](../pj-operation-guide.md) §1 にも載せています。**
> 運営の話は「これを作る」前提で書かれているためです。図は生成器が同じものを両方へ
> 差し込むので、片方だけ古くなることはありません。**詳細は本シリーズだけに書きます。**

---
## 1. アーキテクチャ全体図

GrowthNow の全体像を 2 枚の図で示します。**§1.1 の A-20 が一番大きな概要**（ブループリントの配置のまま、事業・製品・開発・請負まで 1 枚）で、**§1.2 の A-01 が「何をどこに置き、どこが何の正本になるか」**の構成図です（オーナー指示 2026-12-16 で A-20 を加えた）。

全体図まわりの図と、載っている文書は次のとおりです（2026-12-16 まで旧 08 §0 にあった表）。

| 図 | 何を見る図か | 文書 |
|---|---|---|
| **A-20** | ブループリントの配置での全体像（一番大きな概要） | 本書 §1.1（原本）。[PJ 運営ガイド](../pj-operation-guide.md) §1.1・[事前整理の計画](../pre-project-plan.md) §2.2 にも同じ図を載せる |
| A-01 | A-20 の本体の段を拡大した、正本の所在と連携（入口・業務アプリ・2 つの HUB・分析） | 本書 §1.2。PJ 運営ガイド §1.2 にも載せる |
| A-19 | 層の関係（7 層 + 入口バー + 横断 3 帯） | [02](02-system.md) §4 |
| A-23・A-16・A-17 | サービス HUB とデータ HUB、サービス HUB の 2 案 | [05](05-data-future.md) §1 |

### 1.1 GrowthNow 全体イメージ詳細（素案・図 A-20）— 一番大きな概要

A-20 は **GrowthNow のブループリント（オーナー提供の PDF）の配置のまま**、AX 化・本体（入口・業務アプリ・サービス HUB・データ HUB と分析・横断）・データモデル・AI 駆動開発・開発 / インフラ環境・請負・受託・SES と、右列の数字（現状・目標・収益源）を 1 枚にした**素案**です。上から、ユーザー企業 → 共通の帯（ブループリントの標語）→ AX 化 → GrowthNow 本体 → データモデルと AI 駆動開発 → 開発 / インフラ環境 → 請負・受託・SES、の順です。右の列はブループリントの右側にある数字（現状・目標・収益源）です。ブループリントを見慣れた人が「どこに何が足されたか」を追えるよう、**ブループリントと同じ並び**にしています。

元にしたものは、ブループリントの原本（オーナー提供の PDF「GrowthNow 全体イメージ図」2026-08-21、画像 1 枚。2026-12-16 に画像を回転して読み直した）と、[プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1.1 の書き起こしです。読み直して分かったことは §1.3、段ごとの対応は §1.4、名前が揃っていない箇所は §1.5、確認していないことは §5.2 にあります（2026-12-16 まで旧 08 にあった内容）。

**図 A-20** GrowthNow 全体イメージ詳細（素案）

<!-- diagram:a-20 -->

<svg viewBox="0 0 1740 1616" role="img" aria-label="GrowthNow 全体イメージ詳細（素案）。ブループリントの並びで、上からユーザー企業（A〜E 社と AI、市場は法人 233 万社・企業 163 万社・労働者 7,000 万人）、標語の帯「すべてのユーザー企業における様々な成長を GrowthNow と AX 化にてフルサポート」、AX 化の段（AX コンサルティング、黄色の AI エージェント・AI フリー開発は Claude Code で実施し知識は AWS 側に持つ（06 では原本は GitHub）、製品内の AI エージェントも Claude Code・Claude に寄せる（D-11。経路は未決）、BI ツール不要・コンサル不要、キントーン化（顧客がアプリを改修できる仕組み）、ユーザー固有アドオン環境、公開 API、D365 と SAS の比較）、GrowthNow 本体（全業務アプリと全データを保有。本番は AWS（D-12）。入口は画面・企業 SSO・テナント方式・ツールと API ゲートウェイ。業務アプリは ERP の販売管理 Python・生産管理 Java（OpenJDK のアイコン）と仮置き・店舗・購買、会計、HCM・GW の人事労務・評価・給与・タレントマネジメント、勤怠・経費・明細。サービス HUB（SoE・リアルタイムの中継点。方式は N21）は同期 API・共通トランザクション・イベント・仕訳ゲートウェイで、アプリどうしは直接つながずここを通す。データ HUB（SoR・唯一の正式データ）は業務ロジックの結果だけを残し（D-15）、両方で持つデータは完全な正本（D-13）、取引の正本はアプリで結果を同期する（D-14。間隔は N27）。マスタも置くのは 05 §1.0 の解釈（登録の場所は N26）。ハブサービス（MDM）と Aurora PostgreSQL（置き場所は N27）。分析・活用（将来）は S3 データレイク、Redshift、組み込み BI、Glue Data Catalog、S3 Object Lock。横断 3 帯）、データモデル（縦 5 段 × 横 4 列。ゴールデンマスタと共通トランザクションに印）、AI 駆動開発（人 → Claude Code → GitHub → GitHub Actions → AWS（G3 で定義の同期先）と、行き来する札 8 種、還流。過去の受託・SES の業務知識を Claude Code が読む（オーナー 12/16。請負・受託・SES の段から紫の点線））、開発 / インフラ環境（AWS は本番（D-12）、OS・ミドルは Ubuntu（Linux）と仮置き、開発環境で Docker、GitHub、Claude Code、Vercel は PoC 段階、PostgreSQL、Python、Java（OpenJDK のアイコン））、請負・受託・SES（ERP カスタマイズ、AX マイグレーション、他新規開発、SES、AI 受託開発。将来の移行として GrowthNow 本体と AX コンサルティングへ緑の点線）。右の列は現状クラウドサービス 6 億（@400 円/月。年額かは未確認）・830 社・18 万 Lic（勤怠・経費・明細から矢印）、目標 120 億 / 5 年以内、収益源 4 つ。" style="width:100%;height:auto;min-width:min(100%,1426px);max-width:1740px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA200" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#c9a800"/></marker>
  <marker id="arA201" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9534f"/></marker>
  <marker id="arA202" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA203" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA204" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA205" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA206" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA20" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="21.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">A-20 GrowthNow 全体イメージ詳細（素案）— ブループリント（2026-08-21）の配置に、AR-00〜06 と AI-00 で整理した中身を書き込んだもの</text>
  <rect x="20" y="38" width="1432" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="28" y="46" width="124" height="76" rx="7.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.6"/><g transform="translate(79,53) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="90" y="99.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">ユーザー企業</text><text x="90" y="113.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">テナント</text>
  <rect x="176" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(225,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="236" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">A 社</text><text x="236" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="318" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(367,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="378" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">B 社</text><text x="378" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="460" y="50" width="120" height="66" rx="6.6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(509,57) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="520" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">AI</text><text x="520" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">企業の中の AI も利用者</text>
  <rect x="602" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(651,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="662" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">C 社</text><text x="662" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="744" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(793,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="804" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">D 社</text><text x="804" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="886" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(935,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="946" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">E 社</text><text x="946" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="1036" y="50" width="406" height="66" rx="6.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1043,71) scale(1,1) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="1074" y="73.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">市場</text><text x="1074" y="86.6" text-anchor="start" font-size="9.2" fill="var(--muted)">法人 233 万社・企業 163 万社</text><text x="1074" y="100.2" text-anchor="start" font-size="9.2" fill="var(--muted)">労働者 7,000 万人</text>
  <rect x="20" y="142" width="1432" height="34" rx="3.4" fill="color-mix(in srgb,#7d8a5a 16%,var(--bg2))" stroke="#8c9a66" stroke-width="1.6"/><text x="736" y="163.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">すべてのユーザー企業における様々な成長を【GrowthNow】&amp; AX 化にてフルサポート！</text>
  <rect x="20" y="190" width="1432" height="150" rx="4.5" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <rect x="28" y="198" width="124" height="134" rx="12" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.6"/><g transform="translate(79,205) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="90" y="295.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AX 化</text><text x="90" y="309.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">AI で業務を変える</text><text x="90" y="323.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">（★ = 黄色網掛け）</text>
  <rect x="760" y="204" width="150" height="60" rx="6" fill="color-mix(in srgb,var(--ok) 24%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shA20)"/><g transform="translate(767,224) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="794" y="223.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">AX 化</text><text x="794" y="238.0" text-anchor="start" font-size="10.2" fill="var(--muted)">製品の上で AI が</text><text x="794" y="252.9" text-anchor="start" font-size="10.2" fill="var(--muted)">業務を回す</text>
  <rect x="940" y="204" width="220" height="60" rx="6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(947,224) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="974" y="230.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">AX コンサルティング</text><text x="974" y="244.4" text-anchor="start" font-size="9.2" fill="var(--muted)">AX コンサルフィー（収益源）</text>
  <rect x="816" y="274" width="236" height="58" rx="5.8" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(823,293) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="850" y="286.2" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ AI エージェント・AI フリー開発</text><text x="850" y="299.8" text-anchor="start" font-size="9.2" fill="var(--muted)">Claude Code で実施（オーナー 12/16）</text><text x="850" y="313.4" text-anchor="start" font-size="9.2" fill="var(--muted)">知識は AWS 側（06 は原本 GitHub）</text><text x="850" y="327.0" text-anchor="start" font-size="9.2" fill="var(--muted)">製品内も Claude Code・Claude（D-11）</text>
  <rect x="1066" y="276" width="206" height="54" rx="5.4" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1073,293) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1100" y="299.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ BI ツール不要・コンサル不要</text><text x="1100" y="313.4" text-anchor="start" font-size="9.2" fill="var(--muted)">実体は組み込み BI（データ段）</text>
  <rect x="1286" y="276" width="156" height="54" rx="5.4" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1293,293) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="1320" y="293.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ キントーン化</text><text x="1320" y="306.6" text-anchor="start" font-size="9.2" fill="var(--muted)">顧客がアプリを改修できる</text><text x="1320" y="320.2" text-anchor="start" font-size="9.2" fill="var(--muted)">仕組み（D-02）</text>
  <rect x="176" y="204" width="330" height="70" rx="7" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,228) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="212" y="229.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ユーザー固有アドオン環境（サードパーティ化）</text><text x="212" y="242.6" text-anchor="start" font-size="9.2" fill="var(--muted)">顧客改修機構 Lambda・顧客の項目 ext スキーマ</text><text x="212" y="256.2" text-anchor="start" font-size="9.2" fill="var(--muted)">ノーコード設定。本体の外側に置く（02 L2・Q-01）</text>
  <rect x="176" y="282" width="330" height="50" rx="5" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,297) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="210" y="297.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">公開 API・Webhook</text><text x="210" y="310.6" text-anchor="start" font-size="9.2" fill="var(--muted)">サードパーティが作るための入口</text><text x="210" y="324.2" text-anchor="start" font-size="9.2" fill="var(--muted)">外部向けの入口は未整理</text>
  <rect x="526" y="204" width="230" height="80" rx="8" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(533,235) scale(0.75,0.75) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="558" y="228.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">比較（ブループリント）</text><text x="558" y="241.0" text-anchor="start" font-size="8.7" fill="var(--muted)">D365 BC @20,000 円/月</text><text x="558" y="253.9" text-anchor="start" font-size="8.7" fill="var(--muted)">SAS 導入時 初期 7,000 万円</text><text x="558" y="266.8" text-anchor="start" font-size="8.7" fill="var(--muted)">ランニング 1,000 万円（@16,000 円/月）</text>
  <rect x="20" y="354" width="1432" height="694" rx="12" fill="var(--bg2)" stroke="#5b6ea8" stroke-width="1.6"/>
  <rect x="176" y="362" width="1180" height="36" rx="3.6" fill="color-mix(in srgb,#5b6ea8 18%,var(--bg2))" stroke="#5b6ea8" stroke-width="2"/><text x="766" y="375.8" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">Growth Now</text><text x="766" y="393.5" text-anchor="middle" font-size="12.2" fill="var(--muted)">全業務アプリ ＋ 全データを保有（★）。本番は AWS（D-12）・テナント方式</text>
  <rect x="28" y="410" width="124" height="104" rx="10.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6"/><g transform="translate(79,417) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="90" y="477.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">入口</text><text x="90" y="491.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">テナント方式</text><text x="90" y="505.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ツール</text>
  <rect x="176" y="410" width="250" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,424) scale(0.833333,0.833333) translate(-0,-0)" fill="#3178c6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g><text x="210" y="424.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">画面</text><text x="210" y="437.6" text-anchor="start" font-size="9.2" fill="var(--muted)">TypeScript（枠組みは未決）</text><text x="210" y="451.2" text-anchor="start" font-size="9.2" fill="var(--muted)">S3 + CloudFront</text>
  <rect x="440" y="410" width="220" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(447,424) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="474" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">企業 SSO</text><text x="474" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Cognito（SAML / OIDC）</text>
  <rect x="674" y="410" width="250" height="48" rx="4.8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(681,424) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="708" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">テナント方式</text><text x="708" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">プール型・RLS で分離（Q-03 未決）</text>
  <rect x="938" y="410" width="268" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(945,424) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="972" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ツール</text><text x="972" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">中身は未確認（D365 の比較が指す箱）</text>
  <rect x="176" y="470" width="1180" height="34" rx="3.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2" filter="url(#shA20)"/><g transform="translate(183,477) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="212" y="491.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">API ゲートウェイ — 同期の単一入口（認証・テナント確定・監査・課金計測）</text>
  <rect x="28" y="522" width="124" height="144" rx="12" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(79,529) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="90" y="643.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">業務アプリ</text><text x="90" y="657.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Python / Java</text>
  <rect x="176" y="522" width="380" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="184" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">ERP（自社サービス＋請負で増加）</text>
  <rect x="568" y="522" width="150" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="576" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">会計（Q-39）</text>
  <rect x="730" y="522" width="300" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="738" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">HCM・GW（既存・ほぼ完成）</text>
  <rect x="1042" y="522" width="164" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1050" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">勤怠・経費・明細</text>
  <rect x="184" y="550" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(191,564) scale(0.833333,0.833333) translate(-0,-0)" fill="#3776ab"><path d="M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></g><text x="218" y="570.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">販売管理</text><text x="218" y="584.4" text-anchor="start" font-size="9.2" fill="var(--muted)">既存ベータ・Python</text>
  <rect x="370" y="550" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(377,564) scale(0.833333,0.833333) translate(-0,-0)" fill="#b07219"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z"/></g><text x="404" y="570.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">生産管理</text><text x="404" y="584.4" text-anchor="start" font-size="9.2" fill="var(--muted)">既存 PoC・Java と仮置き</text>
  <rect x="184" y="606" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(191,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="218" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">店舗管理</text><text x="218" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">未確認（Q-31）</text>
  <rect x="370" y="606" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(377,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="404" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">購買</text><text x="404" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">対象か未決（Q-31）</text>
  <rect x="576" y="550" width="134" height="104" rx="10.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(633,557) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="643" y="618.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">会計</text><text x="643" y="632.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">仕訳の確定</text><text x="643" y="646.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">書けるのは仕訳 GW だけ</text>
  <rect x="738" y="550" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(745,564) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="772" y="577.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">人事・労務</text>
  <rect x="882" y="550" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(889,564) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="916" y="577.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">評価制度</text>
  <rect x="738" y="606" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(745,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="772" y="633.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">給与計算</text>
  <rect x="882" y="606" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(889,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="916" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">タレント</text><text x="916" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">マネジメント</text>
  <rect x="1050" y="550" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,558) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="569.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">勤怠管理</text>
  <rect x="1050" y="588" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,596) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="607.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">経費管理</text>
  <rect x="1050" y="626" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,634) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="645.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">明細発行</text>
  <rect x="28" y="680" width="124" height="78" rx="7.8" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6"/><g transform="translate(79,687) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="90" y="721.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">サービス HUB</text><text x="90" y="735.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoE・リアルタイム</text><text x="90" y="749.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">方式は N21</text>
  <rect x="176" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="210" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">同期 API</text><text x="210" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">在庫の照会・引当・与信・採番</text><text x="210" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">REST + JSON（05 §1.6）</text>
  <rect x="438" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(445,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="472" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="472" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">在庫の移動・引当・ロット</text><text x="472" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">伝票の連結（04 §5.5）</text>
  <rect x="700" y="680" width="220" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(707,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="734" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">イベント</text><text x="734" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">Outbox → EventBridge・SQS</text><text x="734" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">（段階制）</text>
  <rect x="932" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(939,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="966" y="715.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="966" y="729.4" text-anchor="start" font-size="9.2" fill="var(--muted)">仕訳はここ 1 経路（規則 1）</text>
  <text x="1194" y="722.2" text-anchor="start" font-size="9" fill="var(--muted)">アプリどうしは直接つながず、ここを通す（オーナー 12/16）</text>
  <rect x="28" y="772" width="124" height="182" rx="12" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(79,779) scale(0.916667,0.916667) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="90" y="917.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">データ HUB</text><text x="90" y="931.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoR・唯一の</text><text x="90" y="945.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">正式データ</text>
  <rect x="176" y="772" width="540" height="182" rx="5.46" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="186" y="788.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">データ HUB — 業務ロジックの結果だけを残す（D-15）</text>
  <text x="186" y="806.2" text-anchor="start" font-size="9" fill="var(--muted)">「両方」のデータは完全な正本（D-13）。取引の正本はアプリで結果を同期（D-14。間隔 N27）。マスタは N26</text>
  <rect x="186" y="818" width="160" height="112" rx="11.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(256,825) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="266" y="881.2" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text><text x="266" y="894.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">ゴールデン 23</text><text x="266" y="908.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">共通コード 14</text><text x="266" y="922.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">採番・マスタ配信</text>
  <path d="M358,828 A174,12 0 0 1 706,828 V920 A174,12 0 0 1 358,920 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.8" filter="url(#shA20)"/><path d="M358,828 A174,12 0 0 0 706,828" fill="none" stroke="var(--info)" stroke-width="1.8"/><text x="532" y="844.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="532" y="857.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">1 クラスタ・RLS でテナント分離</text><text x="532" y="871.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">hub: ゴールデン・伝票の連結・確定取引の結果</text><text x="532" y="884.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">各アプリのスキーマも同じクラスタ（03 の仮置き）</text><text x="532" y="898.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">置き場所（同じ DB か別か）は N27</text>
  <text x="726" y="788.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--ok)">分析・活用（将来）</text>
  <rect x="726" y="798" width="170" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(733,815) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="760" y="821.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3 データレイク</text><text x="760" y="835.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Iceberg</text>
  <rect x="916" y="798" width="170" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(923,815) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="950" y="821.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Redshift Serverless</text><text x="950" y="835.4" text-anchor="start" font-size="9.2" fill="var(--muted)">DWH（Q-32 未決）</text>
  <rect x="1106" y="798" width="100" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><text x="1156" y="822.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">組み込み BI</text><text x="1156" y="834.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">★ BI ツール不要の実体</text>
  <rect x="726" y="872" width="300" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(733,891) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="760" y="897.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Glue Data Catalog — 意味の正本</text><text x="760" y="911.4" text-anchor="start" font-size="9.2" fill="var(--muted)">原本は GitHub（N7）・段階 2 から</text>
  <rect x="1040" y="872" width="166" height="58" rx="5.8" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1047,891) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="1074" y="897.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3 Object Lock</text><text x="1074" y="911.4" text-anchor="start" font-size="9.2" fill="var(--muted)">電帳法の保存</text>
  <rect x="28" y="968" width="124" height="62" rx="6.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.6"/><g transform="translate(79,975) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="90" y="1007.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">横断 3 帯</text><text x="90" y="1021.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">層ではない</text>
  <rect x="176" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(183,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="212" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text><text x="212" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">L1 で識別 → 入口で確定 → データ段で RLS（3 点）</text>
  <rect x="573.333" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(580.333,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="609.333" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">B 監査・記録・法令</text><text x="609.333" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">操作の記録・訂正削除の履歴・電帳法・インボイス</text>
  <rect x="970.667" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(977.667,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g><text x="1006.67" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">C 運用</text><text x="1006.67" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">ジョブ・監視 CloudWatch・課金計測・リリース Actions</text>
  <rect x="20" y="1062" width="600" height="292" rx="8.76" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="30" y="1080.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">データモデル（AR-04）— 縦 5 段 × 横 4 列 ＋ テナントの軸</text>
  <rect x="124" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">自社組織</text>
  <rect x="246" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">取引先</text>
  <rect x="368" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">品目</text>
  <rect x="490" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="549" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">横断</text>
  <rect x="30" y="1118" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1139.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">リファレンス</text>
  <rect x="124" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O1 役職・等級</text><text x="183" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="246" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="305" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P1 取引先の区分</text><text x="305" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="368" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="427" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I1 品目区分</text><text x="427" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="490" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X1 通貨・X4 税区分</text><text x="549" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">製品共通</text>
  <rect x="30" y="1158" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1179.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">リソース</text>
  <rect x="124" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O6 組織 ●</text><text x="183" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">O7 従業員 ●</text>
  <rect x="246" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P3 取引先 ●</text><text x="305" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">P4 取引先の拠点 ●</text>
  <rect x="368" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I3 品目 ●</text><text x="427" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">全社品目 ID</text>
  <rect x="490" y="1158" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1179.2" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">—</text>
  <rect x="30" y="1198" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1219.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">関係</text>
  <rect x="124" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O13 所属 ●</text><text x="183" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">従業員×組織×役職</text>
  <rect x="246" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P7 取引先の役割 ●</text><text x="305" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">得意先・仕入先</text>
  <rect x="368" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I5 品目×拠点 ●</text><text x="427" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">（仮）</text>
  <rect x="490" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="549" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X7 コード対応表 ●</text><text x="549" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">アプリ ↔ 全社 ID</text>
  <rect x="30" y="1238" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1259.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">ビジネスルール</text>
  <rect x="124" y="1238" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O15 承認経路</text><text x="183" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別・要判断</text>
  <rect x="246" y="1238" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P11 取引条件 ●</text><text x="305" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">P12 与信は個別</text>
  <rect x="368" y="1238" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I8 単位換算 ●</text><text x="427" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">I11 部品表は個別</text>
  <rect x="490" y="1238" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X9 採番の規則</text><text x="549" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">X11 仕訳の決め方</text>
  <rect x="30" y="1278" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1299.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">取引・残高</text>
  <rect x="124" y="1278" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O18 勤怠・給与</text><text x="183" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別（HCM）</text>
  <rect x="246" y="1278" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="305" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P15 受注・請求</text><text x="305" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別（販売）</text>
  <rect x="368" y="1278" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="427" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I13 在庫・残高 ◆</text><text x="427" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">I4 ロット ◆（仮）</text>
  <rect x="490" y="1278" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="549" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X8 伝票の連結 ◆</text><text x="549" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">X12 仕訳は会計</text>
  <text x="30" y="1342.2" text-anchor="start" font-size="9" fill="var(--muted)">● ゴールデン（hub）◆ 共通トランザクション 無印 = 共通コードか個別。番号は 04 §3.3（63 件の抜粋）</text>
  <rect x="634" y="1062" width="818" height="292" rx="8.76" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="644" y="1080.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">AI 駆動開発（AR-06・AI-00）— 人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する</text>
  <rect x="648" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(707,1103) scale(1,1) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="719" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">人（PM・オーナー）</text><text x="719" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">依頼と承認</text>
  <rect x="812" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(871,1103) scale(1,1) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="883" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Claude Code</text><text x="883" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">Skill・Subagent</text>
  <rect x="976" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1035,1103) scale(1,1) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="1047" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">GitHub</text><text x="1047" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">Issue・PR・CODEOWNERS</text>
  <rect x="1140" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1199,1103) scale(1,1) translate(-0,-0)" fill="var(--ok)"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g><text x="1211" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="1211" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">検証 V1〜V8・deploy-db</text>
  <rect x="1304" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1363,1103) scale(1,1) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="1375" y="1132.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">AWS</text><text x="1375" y="1146.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ECS 1 回実行 → Aurora</text><text x="1375" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">定義の同期先（G3）</text>
  <rect x="648" y="1218" width="200" height="82" rx="8.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA20)"/><g transform="translate(655,1250) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="680" y="1243.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">過去の受託・SES の業務知識</text><text x="680" y="1256.0" text-anchor="start" font-size="8.7" fill="var(--muted)">請負・受託・SES の現場から</text><text x="680" y="1268.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code が読む（オーナー 12/16）</text><text x="680" y="1281.8" text-anchor="start" font-size="8.7" fill="var(--muted)">置き場所・機密の扱いは未決</text>
  <rect x="860" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="890" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">knowledge/ の YAML</text>
  <rect x="1055.33" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="1085.33" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">entities-diff.yaml</text>
  <rect x="1250.67" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1257.67,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="1280.67" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ER 図</text>
  <rect x="860" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="890" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">DDL 案 db/migrations</text>
  <rect x="1055.33" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1085.33" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">arch.md・adr.md</text>
  <rect x="1250.67" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1257.67,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="1280.67" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Issue ai:model-gen</text>
  <rect x="860" y="1294" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1302) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="890" y="1313.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">検証の記録・講評</text>
  <rect x="1055.33" y="1294" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1302) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M2 3h20v13.5H2z"/><path d="M9.5 17.5h5V20h-5z"/><path d="M6 20.5h12V22H6z"/></g><text x="1085.33" y="1313.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Pages の文書</text>
  <text x="760" y="1319.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--accent2)">↑ 受託・SES から</text>
  <text x="1112" y="1341.2" text-anchor="start" font-size="9" fill="var(--muted)">札は行き来するもの（06 §4）。プログラムの作り方は未設計</text>
  <rect x="20" y="1368" width="1432" height="84" rx="2.52" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="28" y="1374" width="124" height="72" rx="7.2" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.6"/><g transform="translate(79,1381) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="90" y="1423.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">開発 / インフラ環境</text><text x="90" y="1437.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">AWS・Ubuntu・Docker</text>
  <rect x="176" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(230.889,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="241.889" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AWS（東京）</text><text x="241.889" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">本番（D-12）</text>
  <rect x="317.778" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(372.667,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#e95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z"/></g><text x="383.667" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Ubuntu（Linux）</text><text x="383.667" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">OS・ミドル（仮置き）</text>
  <rect x="459.556" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(514.444,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#2496ed"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z"/></g><text x="525.444" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Docker</text><text x="525.444" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">開発環境で使う</text>
  <rect x="601.333" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(656.222,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="667.222" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">GitHub</text><text x="667.222" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">原本・Actions・Pages</text>
  <rect x="743.111" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(798,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="809" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Claude Code</text><text x="809" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">AI 駆動開発の作業場</text>
  <rect x="884.889" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(939.778,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M24 22.525H0l12-21.05 12 21.05z"/></g><text x="950.778" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Vercel</text><text x="950.778" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">PoC 段階（D-12）</text>
  <rect x="1026.67" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1081.56,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="1092.56" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">PostgreSQL</text><text x="1092.56" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">Aurora 互換</text>
  <rect x="1168.44" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1223.33,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#3776ab"><path d="M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></g><text x="1234.33" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Python</text><text x="1234.33" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">販売・新規のアプリ</text>
  <rect x="1310.22" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1365.11,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#b07219"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z"/></g><text x="1376.11" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Java（OpenJDK）</text><text x="1376.11" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">生産（仮置き・Q-38）</text>
  <rect x="20" y="1466" width="1432" height="70" rx="2.1" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="28" y="1472" width="124" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.6"/><g transform="translate(79,1479) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="90" y="1507.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">請負・受託・SES</text><text x="90" y="1521.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">ERP の外側の仕事</text>
  <rect x="176" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="210" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ERP カスタマイズ</text><text x="210" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">アドオン環境に載せる</text>
  <rect x="431.6" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(438.6,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="465.6" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">現行レガシーの AX マイグレーション</text><text x="465.6" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">初期移行費用</text>
  <rect x="687.2" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(694.2,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="721.2" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">他新規開発</text><text x="721.2" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">受託追加開発</text>
  <rect x="942.8" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(949.8,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="976.8" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">SES</text><text x="976.8" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">業務知識を AI 駆動開発へ（12/16）</text>
  <rect x="1198.4" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1205.4,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="1232.4" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">AI 受託開発</text><text x="1232.4" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">ERP を指す吹き出し（置き場所は解釈）</text>
  <text x="1506" y="50.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">数字（ブループリント）</text>
  <rect x="1506" y="542" width="214" height="106" rx="10.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1602,549) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1613" y="599.2" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">現状クラウドサービス</text><text x="1613" y="612.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">6 億（@400 円/月）。年額かは未確認</text><text x="1613" y="626.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">830 社・18 万 Lic</text><text x="1613" y="640.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">勤怠・経費・明細から矢印</text>
  <rect x="1506" y="358" width="214" height="92" rx="9.2" fill="color-mix(in srgb,#d9534f 14%,var(--bg2))" stroke="#d9534f" stroke-width="1.8" filter="url(#shA20)"/><g transform="translate(1602,365) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1613" y="414.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">目標 120 億 / 5 年以内</text><text x="1613" y="428.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">@8,000 円（20 倍）で同じ社数・Lic</text><text x="1613" y="442.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">なら 6 億 × 20（01 で検算）</text>
  <rect x="1506" y="1460" width="214" height="82" rx="8.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1603,1467) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="1613" y="1506.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">収益源</text><text x="1613" y="1520.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ライセンスフィー・初期移行費用</text><text x="1613" y="1534.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">受託追加開発・AX コンサルフィー</text>
  <text x="893" y="1199.2" text-anchor="start" font-size="9" fill="var(--accent2)">還流: knowledge/ とタグ・task-log・Memory</text>
  <text x="1168" y="227.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">← 請負・受託から（将来の移行。オーナー 12/16）</text>
  <text x="1360" y="405.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--ok)">← 請負・受託から</text>
  <text x="20" y="1562.6" text-anchor="start" font-size="10" fill="var(--muted)">線: 緑の太線 = 本体が AX 化を支える（ブループリントの上向き矢印）　橙 = 入口・イベント・仕訳　青 = 同期 API・自分のスキーマ　緑 = 分析へ　赤 = 目標へ　紫 = AI 駆動開発（点線は過去の業務知識）　青の点線 = データ HUB への同期　｜　点線の箱 = 未確認・未決　★ = ブループリントの黄色網掛け</text>
  <text x="20" y="1582.6" text-anchor="start" font-size="10" fill="var(--muted)">ブループリントに無く本図で足したもの: 入口・横断の中身（02・03）、サービス HUB・データ HUB（05）、データモデル（04）、AI 駆動開発（06・AI-00）、購買・店舗（Q-31）、SES と過去の業務知識（オーナー 12/16）。置き場所の名前は 03 §4.1 に合わせた</text>
  <text x="20" y="1602.6" text-anchor="start" font-size="10" fill="var(--muted)">緑の点線 = 請負・受託の仕事も将来 GrowthNow 本体と AX 化へつなげる（移行を見据える。オーナー 2026-12-16。何を・いつ・どう移すかは未設計）</text>
  <path d="M236,116 L236,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M378,116 L378,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M520,116 L520,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M662,116 L662,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M804,116 L804,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M946,116 L946,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M784,362 L784,264" fill="none" stroke="var(--ok)" stroke-width="3" marker-end="url(#arA205)"/>
  <path d="M784,204 L784,176" fill="none" stroke="var(--ok)" stroke-width="3" marker-end="url(#arA205)"/>
  <path d="M878,264 L878,274" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M910,234 L940,234" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M1052,303 L1066,303" fill="none" stroke="#c9a800" stroke-width="1.6" marker-end="url(#arA200)"/>
  <path d="M1272,303 L1286,303" fill="none" stroke="#c9a800" stroke-width="1.6" marker-end="url(#arA200)"/>
  <path d="M301,458 L301,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M550,458 L550,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M799,458 L799,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M1072,458 L1072,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M366,504 L366,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M643,504 L643,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M880,504 L880,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M1124,504 L1124,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M266,654 L266,680" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M466,654 L466,680" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M906,654 L906,680" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA206)"/>
  <path d="M184,574 L162,574 L162,945 L636,945 L636,932" fill="none" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA203)"/>
  <path d="M920,719 L932,719" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA206)"/>
  <path d="M962,680 L962,670 L643,670 L643,654" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA206)"/>
  <path d="M1198,604 L1506,604" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arA204)"/>
  <path d="M676,758 L676,816" fill="none" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA203)"/>
  <path d="M346,874 L358,874" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M706,825 L726,825" fill="none" stroke="var(--ok)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
  <path d="M896,825 L916,825" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA205)"/>
  <path d="M1086,825 L1106,825" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA205)"/>
  <path d="M1356,380 L1506,380" fill="none" stroke="#d9534f" stroke-width="1.6" marker-end="url(#arA201)"/>
  <path d="M790,1132 L812,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M954,1132 L976,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1118,1132 L1140,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1282,1132 L1304,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1375,1168 L1375,1186 L883,1186 L883,1168" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M738.111,1476 L738.111,1300" fill="none" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M1021.67,1476 L1021.67,1345 L752.111,1345 L752.111,1300" fill="none" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M828,1218 L828,1168" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1442,1501 L1506,1501" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M1442,1482 L1468,1482 L1468,392 L1356,392" fill="none" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
  <path d="M1442,1492 L1488,1492 L1488,234 L1160,234" fill="none" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
</svg>

<!-- /diagram:a-20 -->

> **素案です。** ブループリントの読み取りには、オーナーに確かめていない解釈が含まれます（§5.2）。製品構成や方式の決定は、この図ではなく台帳（Q-NN）と本シリーズの各文書に従います。A-01 と同じく、台帳で未決の Q-02（全データの持ち方）・Q-03（テナントの分離水準）を、図では 1 つの形（Aurora 1 クラスタ・RLS）で描いています。RLS は行レベルセキュリティ（DB が行ごとに読み書きを制限し、テナントの行を分ける仕組み。[03](03-infrastructure.md) §10）です。業務アプリ欄の Java は生産管理の仮置きです（Q-38）。

図の記号は次のとおりです。

| 記号 | 意味 |
|---|---|
| ★ と黄色の箱 | ブループリントで黄色の網掛けになっているもの（1 月の成果物の主対象） |
| 点線の箱 | 未確認・未決（Q-NN を箱の中に書いた） |
| 緑の太線 | ブループリントの「GrowthNow → AX 化 → 標語」の上向き矢印 |
| 円柱 | データベース（Aurora PostgreSQL とスキーマ） |
| ● / ◆ | データモデル欄の ゴールデンマスタ / 共通トランザクション（[04](04-data.md) §3.3 の番号） |

### 1.2 アーキテクチャ全体図（図 A-01）— 何をどこに置くか

**A-20 の「GrowthNow 本体」の段だけを拡大し、アプリケーションの範囲で「何をどこに置き、どこが何の正本になるか」**を 1 枚にしたものです。図の上に A-20 の段を並べ、本体の段から本図へ絞っています。本体の外の段（ユーザー企業・AX 化（アドオンを含む）・データモデル・AI 駆動開発・開発 / インフラ・請負）は、図の下に「本図の外」としてまとめました（オーナー指示 2026-12-16）。
連携は **2 つの HUB** で描きます。**サービス HUB**（SoE・リアルタイムの中継点）と、**データ HUB**（SoR・時間・日次で同期した唯一の正式データ）です（[05](05-data-future.md) §1.0）。**サービス HUB の方式（案 A / B / 折衷）は N21 で未決**です。枠は破線にし、中には両案に共通する機能（同期 API・共通トランザクション・イベント・仕訳ゲートウェイ）を並べただけで、**サービスの切り方・入口の位置・MDM と同じサービスか別かは描いていません**。マスタの登録の場所（N26）とデータ HUB の置き場所（N27）も未決です（[05](05-data-future.md) §10.4 の未起票の候補）。**食い違いの正は 2026-12-16 に決まりました**（D-13: マスタと「両方」で持つデータはデータ HUB が完全な正本。D-14: 個別の取引はアプリが正本で、データ HUB へ同期する）。**データ HUB に残すのは業務ロジックの結果だけで、計算ロジックはアプリが持ちます**（D-15）。
技術前提（Python / PostgreSQL）はオーナー確認済みで、生産管理は Java と仮置き（Q-38）です。**DWH とインフラとテナント分離は未決**です。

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

<svg viewBox="0 0 1180 1020" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。上に全体イメージ A-20 の段（ユーザー企業・AX 化・GrowthNow 本体・データモデル・AI 駆動開発・開発 / インフラ・請負）を並べ、GrowthNow 本体の段だけを拡大してアプリケーションの範囲を描く。本体の中は、入口（画面・企業 SSO・API ゲートウェイ）、左に業務アプリ（販売 Python ベータ、生産 Java と仮置き PoC、店舗・購買は Q-31、会計・経費・明細は Q-39、HCM ほぼ完成）、中央に 2 つの HUB（サービス HUB は SoE のリアルタイムの中継点で同期 API・共通トランザクション・イベント・仕訳ゲートウェイ、方式は N21 で未決。データ HUB は SoR の唯一の正式データ（マスタと両方で持つデータは完全な正本 D-13、取引はアプリの正本から同期 D-14、残すのは業務ロジックの結果だけで計算ロジックはアプリ D-15）で Aurora PostgreSQL の hub（ゴールデンマスタ・伝票の連結）と確定取引の写し、S3 の原本、時間・日次で同期）、右に将来の分析（S3 データレイク、DWH は Q-32、Glue Data Catalog、組み込み BI）、下に横断 3 帯と要点。本図の外としてユーザー企業、AX 化（アドオン環境を含む）、データモデル、AI 駆動開発、開発 / インフラ環境（本番 AWS・PoC は Vercel。D-12）、請負・受託。" style="width:100%;height:auto;min-width:min(100%,991px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="20" y="24" font-size="15" font-weight="700" fill="var(--text)">GrowthNow システムアーキテクチャ全体図 — 全体イメージ（A-20）から「GrowthNow 本体」へ絞る</text>
  <text x="20" y="42" font-size="10" fill="var(--warn)">橙の破線＝まだ決まっていない要素。形は種別を表す（下の凡例）</text>
  <text x="20" y="80" font-size="10" font-weight="700" fill="var(--muted)">A-20 の段</text>
  <text x="20" y="94" font-size="9" fill="var(--muted)">（上から順）</text>
  <rect x="100" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="163.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">ユーザー企業</text>
  <rect x="236" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="299.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">AX 化</text>
  <rect x="372" y="64" width="230" height="36" rx="8" fill="color-mix(in srgb,var(--accent2) 22%,var(--bg2))" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="487.0" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GrowthNow 本体（この図の範囲）</text>
  <rect x="612" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="675.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">データモデル</text>
  <rect x="748" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="811.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">AI 駆動開発</text>
  <rect x="884" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="947.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">開発 / インフラ</text>
  <rect x="1020" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="1083.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">請負・受託</text>
  <path d="M372,100 L20,150 M602,100 L1160,150" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="6 5"/>
  <path d="M372,100 L20,150 L1160,150 L602,100 Z" fill="var(--accent2)" opacity=".06"/>
  <text x="590" y="136" text-anchor="middle" font-size="10" fill="var(--muted)">本体の段だけを拡大（アプリケーションの範囲）。ほかの段は図の下「本図の外」と A-20 で見る</text>
  <rect x="20" y="150" width="1140" height="682" rx="14" fill="none" stroke="var(--accent2)" stroke-width="2.4"/>
  <text x="36" y="172" font-size="13" font-weight="700" fill="var(--text)">GrowthNow 本体<tspan font-size="10" font-weight="400" fill="var(--muted)">　全業務アプリ ＋ 全データを保有（★）。AWS 上（D-12）・テナント方式</tspan></text>
  <path d="M46,186 H256 A10,10 0 0 1 266,196 V230 A10,10 0 0 1 256,240 H46 A10,10 0 0 1 36,230 V196 A10,10 0 0 1 46,186 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M36,200 H266" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="47" cy="193.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="56" cy="193.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="151.0" y="220" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">画面</text>
  <text x="151.0" y="234" text-anchor="middle" font-size="9" fill="var(--muted)">TypeScript（枠組みは未決）</text>
  <rect x="284" y="186" width="196" height="54" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="382.0" y="210" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">企業 SSO</text>
  <text x="382.0" y="224" text-anchor="middle" font-size="9" fill="var(--muted)">Cognito（SAML / OIDC）</text>
  <path d="M511,186 H1131 L1144,213.0 L1131,240 H511 L498,213.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="821.0" y="210" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">API ゲートウェイ — 同期の単一入口</text>
  <text x="821.0" y="224" text-anchor="middle" font-size="9" fill="var(--muted)">認証・テナント確定・監査・課金計測（自作 GW と仮置き。03）</text>
  <line x1="266" y1="213" x2="282" y2="213" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="480" y1="213" x2="496" y2="213" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <rect x="36" y="256" width="240" height="420" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.6" opacity=".95"/>
  <rect x="36" y="256" width="240" height="34" rx="14" fill="var(--accent2)" opacity="1"/>
  <rect x="36" y="276" width="240" height="14" fill="var(--accent2)" opacity="1"/>
  <text x="50" y="279" font-size="13.5" font-weight="700" fill="#fff">業務アプリ</text>
  <text x="262" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">取引の正本（D-14）</text>
  <rect x="292" y="256" width="578" height="420" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.6" opacity=".95"/>
  <rect x="292" y="256" width="578" height="34" rx="14" fill="var(--accent)" opacity="1"/>
  <rect x="292" y="276" width="578" height="14" fill="var(--accent)" opacity="1"/>
  <text x="306" y="279" font-size="13.5" font-weight="700" fill="#fff">連携 — 2 つの HUB</text>
  <text x="856" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">05 §1.0</text>
  <rect x="886" y="256" width="258" height="420" rx="14" fill="color-mix(in srgb,var(--ok) 6%,var(--bg3))" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="8 6" opacity=".55"/>
  <rect x="886" y="256" width="258" height="34" rx="14" fill="var(--ok)" opacity=".7"/>
  <rect x="886" y="276" width="258" height="14" fill="var(--ok)" opacity=".7"/>
  <text x="900" y="279" font-size="13.5" font-weight="700" fill="#fff">分析・活用</text>
  <text x="1130" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">将来</text>
  <text x="50" y="308" font-size="10" font-weight="700" fill="var(--accent2)">ERP</text>
  <path d="M60,314 H252 A10,10 0 0 1 262,324 V354 A10,10 0 0 1 252,364 H60 A10,10 0 0 1 50,354 V324 A10,10 0 0 1 60,314 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M50,328 H262" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="321.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="70" cy="321.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="156.0" y="346" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="156.0" y="360" text-anchor="middle" font-size="9" fill="var(--muted)">Python</text>
  <rect x="212" y="317" width="44" height="14" rx="7" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="234.0" y="327.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M60,370 H252 A10,10 0 0 1 262,380 V410 A10,10 0 0 1 252,420 H60 A10,10 0 0 1 50,410 V380 A10,10 0 0 1 60,370 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M50,384 H262" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="377.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="70" cy="377.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="156.0" y="402" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="156.0" y="416" text-anchor="middle" font-size="9" fill="var(--muted)">Java と仮置き（Q-38）</text>
  <rect x="224" y="373" width="32" height="14" rx="7" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="240.0" y="383.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M60,426 H252 A10,10 0 0 1 262,436 V466 A10,10 0 0 1 252,476 H60 A10,10 0 0 1 50,466 V436 A10,10 0 0 1 60,426 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M50,440 H262" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="433.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="70" cy="433.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="156.0" y="458" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="156.0" y="472" text-anchor="middle" font-size="9" fill="var(--muted)">有無と中身は未確認（Q-31）</text>
  <text x="50" y="494" font-size="10" font-weight="700" fill="var(--warn)">位置づけ未確認（Q-39）</text>
  <path d="M60,500 H252 A10,10 0 0 1 262,510 V540 A10,10 0 0 1 252,550 H60 A10,10 0 0 1 50,540 V510 A10,10 0 0 1 60,500 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M50,514 H262" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="507.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="70" cy="507.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="156.0" y="532" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計 / 経費 / 明細発行</text>
  <text x="156.0" y="546" text-anchor="middle" font-size="9" fill="var(--muted)">仕訳を受ける側</text>
  <text x="50" y="568" font-size="10" font-weight="700" fill="var(--ok)">HCM</text>
  <path d="M60,574 H252 A10,10 0 0 1 262,584 V630 A10,10 0 0 1 252,640 H60 A10,10 0 0 1 50,630 V584 A10,10 0 0 1 60,574 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M50,588 H262" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="581.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="70" cy="581.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="156.0" y="607" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="156.0" y="621" text-anchor="middle" font-size="9" fill="var(--muted)">人事・労務・評価・給与</text>
  <text x="156.0" y="635" text-anchor="middle" font-size="9" fill="var(--muted)">タレントマネジメント</text>
  <rect x="202" y="577" width="54" height="14" rx="7" fill="color-mix(in srgb,var(--ok) 20%,var(--bg2))" stroke="var(--ok)" stroke-width="1"/>
  <text x="229.0" y="587.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <text x="50" y="660" font-size="8.5" fill="var(--muted)">各アプリは自分のデータ（取引）を持つ</text>
  <rect x="304" y="298" width="554" height="164" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.4" stroke-dasharray="6 4"/>
  <text x="316" y="315" font-size="11" font-weight="700" fill="var(--text)">サービス HUB — SoE・リアルタイムの中継点<tspan font-size="9" font-weight="400" fill="var(--warn)">　方式（案 A / B / 折衷）は N21 で未決</tspan></text>
  <path d="M329,326 H475 L488,352.0 L475,378 H329 L316,352.0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="402.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="402.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">REST＋JSON・OpenAPI</text>
  <text x="402.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">Cognito JWT（05 §1.6）</text>
  <rect x="500" y="326" width="192" height="52" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="596.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="596.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">7W2H で汎化（04 §5.6）</text>
  <text x="596.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">採番・冪等・引当・与信残</text>
  <rect x="712" y="318" width="134" height="52" rx="8" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.1" opacity=".55"/><rect x="708" y="322" width="134" height="52" rx="8" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.1" opacity=".55"/><rect x="704" y="326" width="134" height="52" rx="8" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="775.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">イベント</text>
  <text x="775.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">Outbox →</text>
  <text x="775.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">EventBridge・SQS（仮）</text>
  <rect x="704" y="394" width="142" height="44" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="775.0" y="413" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="775.0" y="427" text-anchor="middle" font-size="9" fill="var(--muted)">仕訳は 1 経路だけ</text>
  <text x="316" y="398" font-size="9" fill="var(--warn)">中は両案に共通する機能の並び。サービスの</text>
  <text x="316" y="410" font-size="9" fill="var(--warn)">切り方・入口の位置・MDM との関係は描かない</text>
  <text x="316" y="438" font-size="9" fill="var(--muted)">アプリどうしは直接つながず、ここを通す</text>
  <text x="316" y="451" font-size="9" fill="var(--muted)">（P2P のスパゲッティを避ける。オーナー 12/16）</text>
  <line x1="488" y1="352" x2="498" y2="352" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="692" y1="352" x2="702" y2="352" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="775" y1="378" x2="775" y2="392" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <rect x="304" y="476" width="554" height="188" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="316" y="493" font-size="11" font-weight="700" fill="var(--text)">データ HUB — SoR・唯一の正式データ</text>
  <text x="316" y="514" font-size="9" fill="var(--muted)">業務ロジックの結果だけを残す</text>
  <text x="316" y="527" font-size="9" fill="var(--muted)">（計算ロジックはアプリ。D-15）</text>
  <text x="316" y="540" font-size="9" fill="var(--muted)">マスタ・両方は完全な正本（D-13）</text>
  <text x="316" y="553" font-size="9" fill="var(--muted)">取引はアプリの正本から同期（D-14）</text>
  <text x="316" y="566" font-size="9" fill="var(--muted)">置き場所 N27・登録の場所 N26</text>
  <path d="M329,588 H475 L488,612.0 L475,636 H329 L316,612.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="402.0" y="609" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="402.0" y="623" text-anchor="middle" font-size="9" fill="var(--muted)">ゴールデンの配信</text>
  <path d="M500,513 a100.0,11 0 0 1 200,0 v120 a100.0,11 0 0 1 -200,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="600.0" cy="513" rx="100.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="600.0" y="555" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="600.0" y="569" text-anchor="middle" font-size="9" fill="var(--muted)">1 クラスタ（Q-02・Q-03）</text>
  <text x="600.0" y="583" text-anchor="middle" font-size="9" fill="var(--muted)">hub ゴールデンマスタ・</text>
  <text x="600.0" y="597" text-anchor="middle" font-size="9" fill="var(--muted)">伝票の連結（在庫は両方。N27）</text>
  <text x="600.0" y="611" text-anchor="middle" font-size="9" fill="var(--muted)">確定取引の結果（正本はアプリ）</text>
  <path d="M716,515 a65.0,9 0 0 1 130,0 l-11.7,46 a53.3,7.6 0 0 1 -106.6,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="781.0" cy="515" rx="65.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="781.0" y="541" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3（原本）</text>
  <text x="781.0" y="555" text-anchor="middle" font-size="9" fill="var(--muted)">画像・動画・帳票</text>
  <text x="716" y="594" font-size="8.5" fill="var(--muted)">同じクラスタに各アプリの</text>
  <text x="716" y="607" font-size="8.5" fill="var(--muted)">スキーマ sales・production・</text>
  <text x="716" y="620" font-size="8.5" fill="var(--muted)">hcm・accounting と ext、</text>
  <text x="716" y="633" font-size="8.5" fill="var(--muted)">integration（03 の仮置き。N27）</text>
  <line x1="488" y1="612" x2="498" y2="596" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M560,240 V248 H156 V256" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="760" y1="240" x2="760" y2="297" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="262" y1="336" x2="314" y2="350" stroke="var(--info)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <path d="M704,416 H284 V525 H264" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="262" y1="606" x2="314" y2="612" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="660" y1="378" x2="660" y2="504" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <text x="666" y="482" font-size="8.5" fill="var(--accent)">同期</text>
  <path d="M700,576 H878 V332 H898" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <path d="M900,309 a115.0,9 0 0 1 230,0 l-20.7,44 a94.3,7.6 0 0 1 -188.6,0 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1015.0" cy="309" rx="115.0" ry="9" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1015.0" y="334" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 データレイク</text>
  <text x="1015.0" y="348" text-anchor="middle" font-size="9" fill="var(--muted)">Iceberg</text>
  <path d="M900,383 a115.0,11 0 0 1 230,0 v46 a115.0,11 0 0 1 -230,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1015.0" cy="383" rx="115.0" ry="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1015.0" y="409" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">DWH・クエリ基盤</text>
  <text x="1015.0" y="423" text-anchor="middle" font-size="9" fill="var(--muted)">Redshift Serverless が候補（Q-32）</text>
  <rect x="900" y="450" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1015.0" y="469" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Glue Data Catalog</text>
  <text x="1015.0" y="483" text-anchor="middle" font-size="9" fill="var(--muted)">意味の正本・原本は GitHub（N7）</text>
  <path d="M910,504 H1120 A10,10 0 0 1 1130,514 V550 A10,10 0 0 1 1120,560 H910 A10,10 0 0 1 900,550 V514 A10,10 0 0 1 910,504 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M900,518 H1130" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="911" cy="511.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="920" cy="511.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="1015.0" y="539" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="1015.0" y="553" text-anchor="middle" font-size="9" fill="var(--muted)">「BI ツール不要」の実体</text>
  <rect x="900" y="570" width="230" height="40" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1015.0" y="587" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="1015.0" y="601" text-anchor="middle" font-size="9" fill="var(--muted)">OCR・文字起こし</text>
  <text x="900" y="632" font-size="8.5" fill="var(--muted)">作るかどうか・バッチか CDC か・</text>
  <text x="900" y="645" font-size="8.5" fill="var(--muted)">指標定義（Q-06）から決める</text>
  <rect x="36" y="688" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-dasharray="6 4"/>
  <text x="216" y="707" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <text x="216" y="722" text-anchor="middle" font-size="9" fill="var(--muted)">入口で確定・Aurora で RLS（方式は Q-03）</text>
  <rect x="408" y="688" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="588" y="707" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <text x="588" y="722" text-anchor="middle" font-size="9" fill="var(--muted)">操作記録・電帳法・改ざん防止（S3 Object Lock）</text>
  <rect x="780" y="688" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="960" y="707" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="960" y="722" text-anchor="middle" font-size="9" fill="var(--muted)">ジョブ（締め・夜間）・監視・リリース</text>
  <text x="36" y="756" font-size="10.5" font-weight="700" fill="var(--text)">この構成の要点</text>
  <text x="36" y="774" font-size="9.5" fill="var(--muted)">・各アプリは自分の取引の正本を持ち、データ HUB へ同期する（D-14）。アプリどうしは直接つながず、リアルタイムが要る共通の取引はサービス HUB の同期 API を通す</text>
  <text x="36" y="790" font-size="9.5" fill="var(--muted)">・データ HUB は、アプリの業務ロジックの結果だけを時間・日次で集めた唯一の正式データ（計算ロジックはアプリ。D-15）。マスタと両方で持つデータは完全な正本（D-13）、取引の正本はアプリ（D-14）</text>
  <text x="36" y="806" font-size="9.5" fill="var(--muted)">・仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路だけ。マスタの参照は基準日を必須にする（履歴が崩れるため）</text>
  <text x="20" y="862" font-size="10.5" font-weight="700" fill="var(--text)">本図の外</text>
  <text x="20" y="876" font-size="9" fill="var(--muted)">（A-20 のほかの段）</text>
  <rect x="128" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="210" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">ユーザー企業</text>
  <text x="210" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">A〜E 社・AI・市場</text>
  <rect x="300" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 4"/>
  <text x="382" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AX 化（アドオン環境を含む）</text>
  <text x="382" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">AI は Claude Code・改修 Q-01</text>
  <rect x="472" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="554" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">データモデル</text>
  <text x="554" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">マスタと取引（04）</text>
  <rect x="644" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="726" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="726" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">Claude Code → GitHub → AWS</text>
  <rect x="816" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="898" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">開発 / インフラ環境</text>
  <text x="898" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">本番 AWS・PoC は Vercel（D-12）</text>
  <rect x="988" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1070" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">請負・受託</text>
  <text x="1070" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">将来は本体・AX 化へ</text>
  <text x="20" y="958" font-size="10.5" font-weight="700" fill="var(--text)">形の意味</text>
  <path d="M96,944 H106 A10,10 0 0 1 116,954 V954 A10,10 0 0 1 106,964 H96 A10,10 0 0 1 86,954 V954 A10,10 0 0 1 96,944 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><path d="M86,958 H116" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="97" cy="951.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="106" cy="951.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="124" y="958" font-size="10" fill="var(--muted)">アプリ</text>
  <path d="M262,955 a15.0,11 0 0 1 30,0 v-2 a15.0,11 0 0 1 -30,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="277.0" cy="955" rx="15.0" ry="11" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="300" y="958" font-size="10" fill="var(--muted)">データベース</text>
  <path d="M438,953 a15.0,9 0 0 1 30,0 l-2.7,2 a12.3,7.6 0 0 1 -24.6,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="453.0" cy="953" rx="15.0" ry="9" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="476" y="958" font-size="10" fill="var(--muted)">ストレージ</text>
  <path d="M627,944 H631 L644,954.0 L631,964 H627 L614,954.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="652" y="958" font-size="10" fill="var(--muted)">IF・ゲートウェイ</text>
  <rect x="798" y="936" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="794" y="940" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="790" y="944" width="22" height="20" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="828" y="958" font-size="10" fill="var(--muted)">イベント・キュー</text>
  <rect x="966" y="944" width="30" height="20" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="1004" y="958" font-size="10" fill="var(--muted)">処理</text>
  <text x="20" y="986" font-size="10.5" font-weight="700" fill="var(--text)">色の意味</text>
  <rect x="86" y="976" width="13" height="13" rx="4" fill="var(--accent2)"/>
  <text x="105" y="986" font-size="10" fill="var(--muted)">業務アプリ・入口</text>
  <rect x="276" y="976" width="13" height="13" rx="4" fill="var(--info)"/>
  <text x="295" y="986" font-size="10" fill="var(--muted)">サービス HUB</text>
  <rect x="466" y="976" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="485" y="986" font-size="10" fill="var(--muted)">データ HUB・連携</text>
  <rect x="656" y="976" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="675" y="986" font-size="10" fill="var(--muted)">分析（将来）</text>
  <rect x="846" y="976" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="865" y="986" font-size="10" fill="var(--muted)">未決・PoC</text>
  <text x="20" y="1006" font-size="9.5" fill="var(--muted)">バッジはアプリの成熟度。点線の矢印は時間・日次の同期と分析へのコピー（方式は未決）。アプリと HUB の線は代表だけを描いた。★ = ブループリントの黄色網掛け。<tspan fill="var(--warn)">連携機能はどのアプリでも未実装</tspan></text>
</svg>

<!-- /diagram:a-01 -->

### 1.3 ブループリントを読み直して分かったこと（2026-12-16）

オーナーから原本の PDF を受け取り、画像を 90° 回して読み直しました。
[プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1.1 の書き起こしと違う点が 3 つあります。

| # | 原本で読めること | 12/07 の書き起こし | 影響 |
|---|---|---|---|
| 1 | **「勤怠管理・経費管理・明細発行」の列から「現状クラウドサービス 6 億（@400 円/月）・830 社・18 万 Lic」へ矢印が引かれている**。根元は経費管理の右端に見え、列全体からか経費管理だけからかは判別できない | 矢印は書かれていない | 今の 6 億の事業は、勤怠・経費・明細の製品である可能性がある。**Q-39（会計・経費・明細はどの群か）の手がかり**。オーナーに確認が要る（未確認） |
| 2 | 「会計」は ERP の箱の中ではなく、**ERP と HCM・GW の間に独立した縦長の箱**で置かれている | ERP の下位に会計を並べていた | 会計を ERP 群・HCM 群のどちらにも入れない読み方ができる。図では独立した群にした |
| 3 | 比較の吹き出し（D365・SAS）は「**ツール**」の箱を指し、「AI 受託開発」の吹き出しは **ERP** の箱を指している | AI 受託開発は ERP の箱に併記と読んでいた（プログラム計画 §3.4）。D365 の指す先は書かれていない | D365 と比べている対象が「ツール」なのか製品全体なのかが分からない（未確認） |

ほかに、「全データを保有」の帯から目標（仮に @8,000…120 億 5 年以内）への矢印と、請負 2 つ（現行レガシー AX マイグレーション・他新規開発）から収益源の箱への矢印も原本にあります。
12/07 の書き起こしはこれらを表へ転記しただけで、矢印は描いていません。
市場の数字、AX 化の流れ、ユーザー固有アドオン環境、インフラ環境の AWS・Vercel・GitHub、請負の 3 つ、収益源 4 つの文言は書き起こしのとおりでした。

### 1.4 段ごとの対応 — ブループリントの言葉と、書き込んだ中身

| 段 | ブループリントの言葉 | 書き込んだ中身 | 出典 | 決まっていないこと |
|---|---|---|---|---|
| ユーザー企業 | A〜E 社、AI、市場の数字 | 企業ごとにテナント。企業の中の AI も利用者に数える | ブループリント | 「AI」の雲が何を指すか（未確認） |
| AX 化 | AX 化、AX コンサルティング、★AI エージェント・AI フリー開発、★BI ツール不要・コンサル不要、★キントーン化 | **AI エージェント・AI フリー開発は Claude Code で実施し、過去のアーキテクチャや業務知識は AWS 側に持つ**（オーナー 2026-12-16。下の注）。BI ツール不要の実体は組み込み BI。キントーン化は D-02「顧客がアプリを改修できる仕組み」 | オーナー、台帳 D-01・D-02、[06](06-ai-driven-future.md)、[03](03-infrastructure.md) §4・§5 | D-11 で、製品の中の AI エージェントも Claude Code と Claude（チャット形式をカスタマイズ）に寄せると決定。未決は Claude を呼ぶ経路（Bedrock か API か）とカスタマイズの形、Q-32、キントーン化の実現方式 |
| アドオン | ユーザー固有アドオン環境（サードパーティ化） | 顧客改修機構（Lambda）・ext スキーマ・ノーコード設定。公開 API・Webhook | [02](02-system.md) §4 L2・§6 | Q-01、外部向けの入口 |
| 本体: 入口 | テナント方式、ツール | 画面（TypeScript）・企業 SSO（Cognito）・API ゲートウェイ | [02](02-system.md) §4、[03](03-infrastructure.md) §4 | Q-03、画面の枠組み、「ツール」の中身 |
| 本体: 業務アプリ | ERP、会計、HCM・GW、勤怠・経費・明細 | 販売（Python・ベータ）、生産（**Java と仮置き**・PoC）、店舗・購買（Q-31）、HCM 4 つ | §2・§3 | Q-31、Q-39、Q-38 |
| 本体: サービス HUB | （無し） | **SoE・リアルタイムの中継点**。同期 API、共通トランザクション、イベント、仕訳ゲートウェイ。アプリどうしは直接つながずここを通す（オーナー 2026-12-16） | [04](04-data.md) §5、[05](05-data-future.md) §1 | N21（方式）、Q-40（範囲） |
| 本体: データ HUB・分析 | ★全データを保有 | **データ HUB（SoR・唯一の正式データ）**: 業務ロジックの結果だけを残す（D-15）。「両方」で持つデータは完全な正本（D-13）、取引の正本はアプリで結果を同期（D-14。間隔は N27）。マスタもデータ HUB に置くのは [05](05-data-future.md) §1.0 の解釈（登録の場所は N26）。ハブサービス（MDM）と Aurora PostgreSQL。**分析（将来）**: S3・Redshift・組み込み BI・Glue、S3 Object Lock | [05](05-data-future.md) §1.0、[03](03-infrastructure.md) §4.1・§5 | N26・N27、Q-02、Q-32 |
| 本体: 横断 | （無し） | A 認証・テナント、B 監査・法令、C 運用 | [02](02-system.md) §4 | — |
| データモデル | （無し） | 縦 5 段 × 横 4 列とテナントの軸。番号つきの抜粋 | [04](04-data.md) §1・§3.3 | N1 ほか 04 §7 |
| AI 駆動開発 | （無し） | 人 → Claude Code → GitHub → Actions → AWS と、行き来する札 8 種。**過去の受託開発・SES の業務知識を Claude Code が読む**（オーナー 2026-12-16。請負・受託・SES の段から紫の点線） | [06](06-ai-driven-future.md) §2・§4、[システムインプリメント設計](../system-implementation-design.md) §2 | プログラムの作り方、過去の知識を使ってよい範囲（N31） |
| 開発 / インフラ環境（ブループリントでは「インフラ環境」。オーナー 2026-12-16 に改名） | AWS、Vercel、GitHub | 本番は AWS、**Vercel は PoC 段階で使う**（D-12）。**OS・ミドルは Ubuntu（Linux）と仮置き、開発環境で Docker を使う**（オーナー 2026-12-16）。Claude Code・PostgreSQL・言語（Python と Java を別の箱にした）を足した | オーナー、台帳 D-01、[03](03-infrastructure.md) §0・§5・§7・§9 | D-12 で決定（本番 AWS・PoC は Vercel、2026-12-16）。PoC から本番へ移す扱いは未決 |
| 請負・受託・SES | ERP カスタマイズ、現行レガシー AX マイグレーション、他新規開発、AI 受託開発（ERP を指す吹き出し） | 4 つに **SES**（オーナー 2026-12-16。ブループリントには無い）を足した。AI 受託開発をここに置いたのは筆者の解釈。**受託と SES の業務知識を AI 駆動開発（Claude Code）へ渡す線を足した**（オーナー 2026-12-16）。**請負・受託から GrowthNow 本体と AX 化への線（将来の移行）を足した**（オーナー 2026-12-16） | ブループリント | 製品とどう線を引くか（Q-01） |

**過去の受託開発・SES の業務知識（オーナー 2026-12-16）**: 過去の受託開発や SES で得た業務知識を、AI（Claude Code）で使う、というイメージです。図 A-20 では、請負・受託・SES の段（受託と SES の箱）から AI 駆動開発の区画の「過去の受託・SES の業務知識」へ紫の点線を引き、そこから Claude Code へつないでいます。[06](06-ai-driven-future.md) の知識 K1〜K8 に K9 として足し、取り込むもの・取り込まないもの（案）は [システムインプリメント設計](../system-implementation-design.md) §2.3 に書き、仕組み X-14 として [インプリメント 02](../implementation/02-knowledge-generation.md) §1 に割り当てました。**顧客との契約で使ってよい範囲（顧客名・設計書・業務データの扱い）は確かめておらず、N31 として残します**（§5.2 の 15）。

**OS・ミドルと開発環境（オーナー 2026-12-16）**: OS・ミドルウェアは Linux（Ubuntu）を使う見込み（オーナーの言葉は「使うと思う」なので仮置き）、開発環境には Docker を使います。[03](03-infrastructure.md) §4 のコンテナの土台を Ubuntu と仮置きしました。

**言語の仮置き（2026-12-16 オーナー）**: 生産管理は Java の可能性が高いため Java と仮置きし、販売管理と新規は Python とする。
混在の境界は業務アプリと統合の間の 1 本に限る（[02](02-system.md) §4）。

**AX 化の「★ AI エージェント・AI フリー開発」について（オーナー 2026-12-16）**: ここは **Claude Code で実施**し、過去のアーキテクチャや業務知識は **AWS 側に持つ**、という [06 AI 駆動開発の将来像](06-ai-driven-future.md) のイメージです。図 A-20 では、この箱と、AI 駆動開発の区画の AWS の箱（「定義の同期先（G3）」）に書き込みました。06 との対応は次のとおりです。

| オーナーのイメージ | 06 での書き方 | まだ決まっていないこと |
|---|---|---|
| Claude Code で実施する | AI 駆動開発の中心は Claude Code（Skill・Subagent）。人が決め、Claude Code が作り、GitHub で確かめる（06 §2 の図 A-10・§4） | — |
| 過去のアーキテクチャ・業務知識を AWS 側に持つ | 06 は**知識の原本を GitHub に置く**（06 §0）。知識 K1〜K6 は `knowledge/` に置く想定で、いまは Markdown の文章（06 §3）。AWS（Glue Data Catalog）に載せて Claude Code から引くのは **G3**（06 §6） | 原本を GitHub に置き AWS に同期するか、AWS を原本にするか。[05](05-data-future.md) の N7 は**データ定義**の原本の問いで、アーキ標準や業務知識まで含むかは決めていない。AWS Context を使うかは、東京に無いため 05 の N9 次第。06 で AWS に置くのはデータ定義と DDL だけで、アーキ標準を AWS に置くとは書いていない。G3 で AWS を使うのは AWS の検証環境が前提（06 §0・§6。クラウドは D-12 で本番 AWS と決定） |

**台帳では D-01（2026-12-07）で「AI 駆動開発は、まず (a) 開発手法として標準化する」と決めています。** 今回のオーナーの言葉は、この (a) の具体化と読めます。一方、12/07 のプログラム計画 §3.4 は、この箱から「BI ツール不要・コンサル不要」と「キントーン化」へ伸びる矢印が **(b) 製品機能の読みを支える**と書いています。D-02（キントーン化 = 顧客がアプリを改修できる仕組み）も、参考に「UI から Claude Code を呼ぶ」実装を挙げています。また [03](03-infrastructure.md) §4・§5 は、**製品の中で動く AI エージェント**を Amazon Bedrock（使うモデルは未決）として置いています。**製品の中の AI エージェントも、Claude Code と Claude（チャット形式のものをカスタマイズして使う）に寄せる、とオーナーが決めました**（2026-12-16、台帳 [D-11](../open-questions.md)。旧 N30）。03 の Bedrock は「AWS の中から Claude を呼ぶ経路」と読めば両立しますが、Bedrock 経由か Anthropic の API か、カスタマイズの形は決めていません（§5.2 の 10）。

**請負・受託から GrowthNow 本体・AX 化への線（オーナー 2026-12-16）**: 請負・受託の仕事も、将来は GrowthNow と AX 化へつながり、移行を見据える、というイメージです。図では最下段から本体と AX コンサルティングへ緑の点線で描きました。**何を・いつ・どう移すか（受託で作ったアプリをアドオン環境に載せるのか、顧客を GrowthNow のテナントに移すのか）は設計していません**（§5.2 の 12）。

**開発 / インフラ環境の Vercel（オーナー 2026-12-16）**: Vercel は **PoC 段階で使う**イメージです。台帳の決定済み **D-01（2026-12-07）は、AI 駆動開発の前提を「Claude Code × GitHub × AWS/Vercel」としており**、段の名前を「開発 / インフラ環境」にしたことと合わせて、この位置づけを裏づけます。一方、[03](03-infrastructure.md) §0・§7 は **PoC を含めて AWS 一本化を推奨**しています（03 §5 の段階 1「最小（PoC）」は単一 AWS アカウント、§6.2 の開発アカウントは「日々の開発と PoC」、§7 の最初の一歩は RLS の PoC）。オーナーの「PoC で Vercel」はこの推奨と一部ずれ、03 §9 の採らなかった案「画面だけ Vercel に置く」を再検討する条件（画面層の高速反復が必要になったとき）に近いと筆者は読みます。**オーナーの確認を経て、台帳の Q-20 は D-12「本番は AWS、Vercel は PoC 段階で使う」として決定済みにしました（2026-12-16）**（§5.2 の 11）。

### 1.5 名前が揃っていない箇所（本図での扱い）

文書によって呼び名が違うものがあります。本図は [03](03-infrastructure.md) §4.1 に合わせました。
群の切り方も図によって違います。会計・経費・明細をどの群に入れるかは Q-39 で未決のため、[02](02-system.md) の A-19 は 02 の区分（会計・経費を 1 つ）、本図 A-20 はブループリント原本の配置（会計を独立、経費を勤怠・明細と並べる）に従いました。

| 対象 | 呼び名の揺れ | 本図 |
|---|---|---|
| ハブのスキーマ | 以前は `mdm` / `ods`（A-01）と `hub`（02・03・04）。A-01 は 2026-12-16 に `hub` に揃えた | `hub` |
| ハブそのもの | データハブ / ハブサービス（MDM）/ MDM サービス | ハブサービス（MDM） |
| 生産のスキーマ | `prod` と `production` | `production` |
| 共通トランザクションの数 | 4 件（04 §3.4）と 6 件 + 候補 3 件（04 §5.5） | A-20 は 04 §5.5（伝票の連結）を出典にし、同期 API の箱には候補の与信（TR-13）も並べた。A-01 は 04 §3.4 の 4 件 |
| 「段階」 | PoC・検証・本番（03）、1〜3（05）、G1〜G3（06） | 図では使わない |

店舗管理・購買・経費のスキーマは割り当てられていません（03 §4.1）。

---
## 2. いま何がどこまでできているか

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
| **ERP** | 店舗管理・購買（Q-31） | 未確認・未着手 | 未実装 |
| 未確認 | 会計 / 経費 / 明細発行 | 未確認（Q-39） | 未実装 |

**この表で見るべきは右の列です。** 1 つも埋まっていません。

> **HCM がほぼ完成していながら、連携だけが残っている。** これがこの案件の構図を
> 端的に示しています。モジュールを個別に完成させても、繋ぐ仕組みが無ければ
> **「全業務アプリ＋全データを保有」は成立しません。**

### 2.1 これが示すこと

| # | 読み取り |
|---|---|
| 1 | **残っている仕事の本体は連携層**（§1.2 の A-01 の中央、2 つの HUB）。モジュールの作り込みではない |
| 2 | 1 月の要件定義・概要設計は、**連携層の設計に重心を置くべき** |
| 3 | HCM が先行しているので、**最初の連携は HCM ↔ 会計（人件費の仕訳）が現実的**。相手が無いと検証できない |
| 4 | 生産管理が PoC レベルなので、**ここだけ要件定義のやり方が違う**（As-Is が薄く、To-Be を書く比重が高い） |

> **「既存アプリのブラッシュアップ」という言葉の意味が、モジュールごとに違います。**
> HCM は仕上げ、販売管理は改良、生産管理は実質これから作る。
> 同じ扱いで工数を見積もると外します。

---
## 3. 製品構成 — ERP / HCM / MDM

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
## 4. 未決と、全体図（§1.2 の A-01）のどこに効くか

| 未決 | 図のどこ | 決まらないと |
|---|---|---|
| D-12 インフラ（旧 Q-20。2026-12-16 決定） | 下の「本図の外」の開発 / インフラ環境。本番は AWS、Vercel は PoC 段階 | PoC から本番へ移す扱いと、Vercel を扱う標準は未決 |
| Q-03 テナント分離 | 横断 A「認証・認可・テナント」（破線） | DB 構成とバックアップ単位が決まらない |
| Q-02 全データ保有の持ち方 | データ HUB の Aurora PostgreSQL | スキーマ設計が始まらない |
| Q-32 DWH | 分析・活用の「DWH・クエリ基盤」（破線） | 分析側が組めない |
| Q-01 顧客改修の線引き | 「本図の外」の AX 化（アドオン環境を含む）（破線） | データモデルを固定できない |
| Q-29 / Q-30 既存アプリ | 左の成熟度バッジ（ベータ版 / PoC） | 統合か連携かで、連携（サービス HUB・データ HUB への同期）の重さが変わる |
| N21 サービス HUB の方式（05 §10.4 の未起票の候補） | サービス HUB の枠（破線） | 案 A / B / 折衷のどれかで、入口と共通サービスの描き方が変わる（05 §3） |
| N26・N27 データ HUB（05 §10.4 の未起票の候補） | データ HUB の枠と説明文 | マスタの登録場所（N26）、置き場所と同期の間隔（N27）。**食い違いの正は 2026-12-16 に決定**（D-13: マスタと両方のデータはデータ HUB が正本、D-14: 取引はアプリが正本） |
| Q-31 店舗・購買 / Q-38 言語 / Q-39 会計 | 業務アプリの破線とバッジ | アプリの数と言語、仕訳を受ける側が決まらない |

---
## 5. このドキュメントで確認していないこと

### 5.1 全体図・成熟度・製品構成

1. **§1.2 の図 A-01 は、台帳で未決の 2 点（Q-02 マスタの持ち方 / Q-29 既存販売管理の実態）を確定として描いている**。オーナー発言が根拠で、台帳側と揃えていない
2. §2 の成熟度（ほぼ完成 / ベータ版 / PoC）は**オーナーからの聞き取り**で、実物のコード・画面・データを見ていない
3. **店舗管理、会計 / 経費 / 明細発行の状況は未確認**（Q-31 / Q-39）
4. §3 の MDM に入れる範囲（どのトランザクションまで共通化するか）は**線引きしていない**（Q-40）
5. 本書は 2026-12-10 に PJ 運営ガイドから**移設しただけ**で、内容の再検証はしていない
6. §1.1 の A-20 は素案で、ブループリントの読み取りにオーナー未確認の解釈を含む（§5.2）。本書では図を載せただけで、§2〜§4 の記述と A-20 の箱を 1 つずつ突き合わせてはいない
7. **§1.2 の A-01 は 2026-12-16 にオーナー指示で描き直した**（A-20 からのスコープ、2 つの HUB、スキーマ名を `hub` に、生産の Java、店舗・購買、Vercel の PoC）。サービス HUB とデータ HUB の分け方はオーナーの言葉（12/16）からの筆者の解釈を含み（05 §1.0）、**方式（N21）とデータ HUB の置き場所（N27）は未決のまま**描いている。A-01 と A-20 の箱を 1 つずつ突き合わせてはいない
8. **A-20 にも 2026-12-16（夜）にサービス HUB とデータ HUB を描いた**（オーナー指示）。ハブサービス（MDM）は A-01 と同じくデータ HUB の中に置いた。A-20 と A-01 の箱を 1 つずつ突き合わせてはいない。N21・N27 が決まったら事前整理の計画 2-2 で描き直す
9. A-01 でデータ HUB の中に S3（原本）を置いたのは筆者の配置で、05 §1.0 にも A-20 にも無い

### 5.2 全体イメージ詳細（図 A-20。旧 08 §5。番号は旧 08 のまま）

1. **ブループリントの読み直しは目視で、作成者の意図は確かめていない**。§1.3 の 3 点（とくに勤怠・経費・明細 → 現状クラウドサービスの矢印の意味）はオーナーへの確認が要る
2. 「AI」の雲が何を指すかは**解釈していない**。図には言葉をそのまま置いた。キントーン化は台帳 D-02（顧客がアプリを改修できる仕組み）に合わせたが、実現方式は決まっていない。「ツール」の箱は「中身は未確認」とだけ書いた
3. **AI 受託開発を「請負・受託」の段に置いたのは筆者の解釈**。12/07 §3.4 の「AI フリー開発は開発手法か製品機能か」とは別の論点で、どちらとも決めていない
4. 「現状クラウドサービス 6 億」が**年額かどうかは確かめていない**。原本は「6億（@400円/月）」で、18 万 Lic × 400 円 × 12 か月 = 8.64 億と合わない（[01](01-business.md) §2.1）
5. **生産管理の Java はオーナーの見込みによる仮置き**で、実物（コード・リポジトリ）を見ていない（Q-29）
6. 図の中身は、オーナー 2026-12-16 の指示で書き込んだところ（AX 化の AI エージェントの箱、AI 駆動開発の区画の AWS の箱、請負・受託からの線、Vercel の箱、段の名前「開発 / インフラ環境」の 5 か所と、同日夜のサービス HUB・データ HUB の 2 段、SES の箱、過去の受託・SES の知識とその線、Ubuntu・Docker の箱）を除き、既存の文書（再編前の AR-00〜07、AI-00、台帳 open-questions.md の D-01・D-02、12/07 のプログラム計画 §3.4）からの転記で、**本書で新しく決めたことは無い**（図に置いた解釈は 2・3・7・8 のとおりで、いずれも決定ではない）。転記元が未決のものは未決のまま
7. データモデル欄は 63 件からの**抜粋**で、各セルの代表を選んだのは筆者の判断
8. 公開 API・Webhook の箱は「サードパーティ化」から筆者が補ったもので、どの文書でも設計していない
9. 費用（ブループリントの比較・目標）は転記で、**検算は [01](01-business.md) に譲り本書ではしていない**
10. **N30 は 2026-12-16 にオーナーが決めた（D-11: Claude Code と Claude〈チャット形式のものをカスタマイズ〉に寄せる）。** Claude を呼ぶ経路（[03](03-infrastructure.md) §4・§5 の Amazon Bedrock か、Anthropic の API か）と、「チャット形式のカスタマイズ」が何を指すか（Claude のプロジェクト・Skill のような設定か、API で作る自前の画面か）は確かめていない。製品の中で Claude Code を動かす形（Agent SDK・ヘッドレス実行など）と、マルチテナントの SaaS に組み込むときの利用条件も確かめていない。過去のアーキテクチャ・業務知識を AWS 側に持つときの原本の置き場所も未決（05 の N7 はデータ定義の原本の問いで、知識全体に広げるかは別に決める）
11. Vercel を「PoC 段階で使う」としたのはオーナーのイメージ（2026-12-16）で、**[03](03-infrastructure.md) の「PoC を含めて AWS 一本化」の推奨（§0・§5・§7）と一部ずれる**。03 §0 には注記を足した。**台帳では Q-20 を D-12（本番は AWS、PoC 段階は Vercel）として決定済みにした（2026-12-16、オーナー）**。03 の段階 1（PoC）の構成は AWS のまま書いてあり、Vercel で PoC をするときの構成と、PoC から本番へ移すときの扱いは決まっていない
12. 請負・受託から本体・AX 化への線は**イメージだけで、移す対象・時期・方法は設計していない**。受託で作ったものがアドオン環境（Q-01）に載るのか、顧客を GrowthNow のテナントに移すのかも未確認
13. 図 A-20 の製品のアイコン（AWS・GitHub・Claude・Python・PostgreSQL・Vercel・TypeScript・OpenJDK・Ubuntu・Docker）は [Simple Icons](https://simpleicons.org/)（v16.41.0、CC0-1.0）のパスを使った。**Java のロゴは Simple Icons に無い**（2026-12-16 に java.svg の取得が失敗することで確認。収録されていない理由は確かめていない）ので、Java の箱には OpenJDK のアイコンを使った。生産管理の実装が OpenJDK 系かどうかは確かめていない（Q-29）。ロゴの商標は各社に帰属する。Docker のアイコンは v16.41.0 の収録のまま（簡略化したクジラの形）
14. A-20 のサービス HUB・データ HUB は A-01 と同じ解釈（05 §1.0）で描いた。データ HUB の箱の中身（ハブサービスと Aurora）は 03 の仮置きのままで、データ HUB の置き場所（N27）次第で変わる
15. **過去の受託開発・SES の業務知識を Claude Code に読ませてよい範囲は確かめていない**（N31。台帳には未起票）。顧客との契約（秘密保持）で、顧客名・設計書・業務の決まりのどこまでを社内の知識にしてよいかは案件ごとに違うはずで、棚卸しもしていない
16. Ubuntu は「使うと思う」というオーナーの言葉からの仮置き。Docker を開発環境でどう使うか（Dev Container か、手元の Compose か）は決めていない

---
## 関連

- [ビジネスアーキテクチャ](01-business.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [04 データモデル](04-data.md)
- [05 データの置き場所と管理](05-data-future.md)
- [AI 駆動開発の将来像](06-ai-driven-future.md)
- [PJ 運営ガイド](../pj-operation-guide.md)
- [未決事項台帳](../open-questions.md)
- [図の棚卸し（5W2H）](../diagram-inventory.md)
