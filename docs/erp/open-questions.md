# 未決事項台帳

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 未決事項台帳（随時更新） |
| 文書 ID | **PM-04** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | F-1 |
| 対象 | GrowthNow 開発 / AI 駆動開発の標準化 |
| 方針 | **未決がはみ出すことは許容する。ただし台帳に載っていないものは「決まった」ものとして扱われる** |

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
  <path d="M342.0,434 H686.0 A8,8 0 0 1 694.0,442 V493 C593.2,511 434.8,479 334.0,493 V442 A8,8 0 0 1 342.0,434 Z" fill="color-mix(in srgb,var(--warn) 12%,var(--bg3))" stroke="var(--warn)" stroke-width="3" filter="url(#shD)"/>
  <path d="M335.0,460 H693.0" stroke="var(--warn)" stroke-width="2" opacity="1"/>
  <text x="514.0" y="452" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">PM-04 未決事項台帳</text>
  <text x="514.0" y="480" text-anchor="middle" font-size="11" font-weight="400" fill="var(--muted)">何が決まっていないか — 未決 39・確認中 1 / 決定 15</text>
  <rect x="634.0" y="423" width="60" height="21" rx="10.5" fill="var(--warn)"/>
  <text x="664.0" y="438" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">現在地</text>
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

本書は「状態」段にあたります。基準文書すべてから参照され、**ここに載っていない未決は「決まった」ものとして扱われます**。

---

## 0. この台帳の使い方

- **問いは疑問形で書く**。「〜の検討」は何も決まらないまま残る
- **決める人と期限を空欄にしない**。空欄は「誰も決めない」と同義
- **決まったものは消さず §2 へ移す**。理由を残さないと同じ議論を繰り返す
- **保留も状態として書く**。理由つきで保留するのは、未決のまま放置するのと違う

> 状態: 🔴 未決 / 🟡 確認中 / ⚪ 保留（理由あり） / ✅ 決定

---

## 1. 未決事項

### 1.1 製品・事業（GrowthNow）

| ID | 問い | これが決まらないと | 決める人 | 期限 | 状態 |
|---|---|---|---|---|---|
| Q-01 | 「顧客がある程度自由に改修できる」の**線引きはどこか**（画面のみ / 項目追加 / データ構造変更） | 「全データを保有」と衝突するかが判定できず、データモデルが決められない | 企画 + アーキ | 12/19 | 🔴 |
| Q-02 | 「全データを保有」はどう持つか（単一モデル / モジュール別＋統合層） | 概要設計の根幹。後から変えられない | アーキ | 12/19 | 🔴 |
| Q-03 | マルチテナントの分離水準は（完全分離 / 共有 / 中間） | インフラ・データモデル・価格すべてに波及 | アーキ | 12/19 | 🔴 |
| Q-04 | 電子帳簿保存法・インボイス制度への**対応水準**は | **後から足せない**。データモデルの根に関わる | 業務 | 12/19 | 🔴 |
| Q-05 | 人事マスタの履歴をどう持つか（現在値のみ / 時点指定可能） | 全モジュールが依存する | 業務 + アーキ | 12/19 | 🔴 |
| Q-06 | 「BI ツール不要」の水準は（定型帳票 / アドホック分析 / 予実）。**指標定義は誰が持つか** | 機能範囲が決まらない。指標定義を製品に載せないと「コンサル不要」は成立しない | 企画 + 業務 | 12/26 | 🔴 |
| Q-13 | 既存の 830 社・18 万 Lic は**移行対象か、新規開拓か** | 移行機能を作るかが決まらない。優先順位が逆転する | 企画 | 12/26 | 🔴 |
| Q-14 | @8,000 円（現状比 20 倍）を正当化する価値は何か | 要件の優先順位の根拠が無い | 企画 | 12/26 | 🔴 |
| Q-15 | 現状クラウドサービス（6 億 / 830 社 / @400 円）は**何のサービスか**。**数字が噛み合わない**（下記） | Q-13・Q-14 の前提。**120 億の根拠が崩れる**。テナント数とデータ量はデータ設計の入力でもある | 笹尾（要確認） | 12/12 | 🔴 |
| Q-16 | ブループリントの位置づけは（正式決定 / 構想メモ）。他に資料はあるか | 前提の確からしさが分からない | 笹尾（要確認） | 12/12 | 🔴 |
| Q-17 | 個社カスタムが製品本体を侵食しない構造をどう作るか | 保守コストの上限が決まらない | アーキ | 1/9 | 🔴 |
| Q-18 | 会計の正しさ（監査証跡・職務分離）をどう担保するか | **AI 開発が最も効きにくい領域**。方式が要る | 業務 | 1/9 | 🔴 |
| Q-29 | 既存アプリの**中身**（スキーマ・規模・データ構造）。成熟度は D-08 で判明済み | 既存を活かすか作り直すかが判断できない。**As-Is を読む工数も見積もれない** | 笹尾 | 12/19 | 🟡 |
| Q-30 | 既存アプリを GrowthNow に**統合するのか、連携するのか** | 「全データを保有」が成立するかが決まる。Q-02 の前提条件 | 企画 + アーキ | 12/19 | 🔴 |
| Q-31 | **店舗管理に既存アプリはあるか。購買・在庫は対象か** | 対象範囲が確定しない | 笹尾 | 12/12 | 🔴 |
| Q-32 | **DWH / クエリ基盤を何にするか** | 分析基盤が組めない。「BI ツール不要」の実装方式が決まらない | アーキ | 1/9 | 🔴 |
| Q-33 | 共通マスタハブと各モジュールの**配信方式**（同期 API / イベント / CDC / 共有スキーマ） | アダプタの作り方が決まらない。既存アプリの改修量に直結 | アーキ | 12/19 | 🔴 |
| Q-34 | イベント配信基盤に**何を使うか**。@8,000 円/月で運用費が成立するか | マネージド Kafka は低単価 SaaS では費用が重い可能性がある（未試算） | アーキ | 1/9 | 🔴 |
| Q-35 | 既存 DB の **6 項目**（tenant_id / 金額列の型 / 有効期間列 / 伝票の UPDATE・DELETE / 制約 / テーブル数とデータ量） | **接続できれば数時間で埋まる**。これなしに移行工数は 1 桁の精度でも出ない | 笹尾 | 12/19 | 🔴 |
| Q-36 | **「顧客 A だけ昨日の状態に戻す」に応えるか**。応えるなら分離方式が変わる | プール方式では**インフラのバックアップ機能だけでは応えられない**。契約・SLA に関わる | 企画 + アーキ | 12/19 | 🔴 |
| Q-37 | 既存アプリの組み込みは **A 作り直し / B2 包む / C そのまま連携** のどれか | Q-30 の具体形。B2 推奨だが**所有権をハブへ移す合意**が要る | 企画 + アーキ | 12/19 | 🔴 |
| Q-38 | 言語を **Python 統一**にするか、Java 併存を認めるか | 採用・育成と担当の分断に関わる。**社内スキル分布が未確認**。生産管理は **Java と仮置き**（12/16 オーナー。可能性が高いが未確認）なので、統一には生産管理の作り直しが要る | 笹尾 | 12/26 | 🔴 |
| Q-39 | **会計 / 経費 / 明細発行は ERP 群か HCM 群か、それとも対象外か** | 対象範囲が確定しない。仕訳の正本がどこかも決まらない。**手がかり（12/16）**: ブループリント原本では「勤怠・経費・明細発行」から「現状クラウドサービス 6 億・830 社」へ矢印があり、会計は ERP と HCM の間の独立した箱（[AR-00](architecture/00-overview.md) §1.3。意味は未確認） | 笹尾 | 12/12 | 🔴 |
| Q-40 | **MDM にどこまで上げるか**（マスタ ＋ どのトランザクション） | **この製品の設計そのもの**。上げすぎると各アプリが動けず、足りないと統合が成立しない | 企画 + アーキ | 12/19 | 🔴 |
| Q-41 | **@8,000 円の課金単位は何か**（全従業員 / 業務を行う利用者 / モジュール別） | **120 億の計算と、価格が見合うかの判断の両方が変わる**。1 社平均 217 Lic は全従業員を数えているように見えるが、D365 BC の @20,000 円は利用者単価で、比較の前提が揃っていない（[ビジネスアーキテクチャ](architecture/01-business.md) §3.3） | 企画 | 12/26 | 🔴 |

> **【算術の不整合 2026-12-09】** ブループリントの 3 つの数字が噛み合いません。
>
> | 計算 | 結果 |
> |---|---|
> | 18 万 Lic × @400 円 × 12 か月 | **8.64 億円/年** |
> | ブループリント記載 | **6 億円** |
> | 6 億から逆算した単価 | **278 円/月**（@400 ではない） |
> | 1 社あたり | **217 ライセンス**（中小企業としては多い） |
>
> **120 億の算出根拠「6 億 × 20 倍」は、この 6 億に依存しています。**
> 6 億が年額でないのか、Lic 数が稼働ベースでないのか、@400 が平均でないのか、
> **どれも確認できていません**。

### 1.2 開発標準・仕組み

| ID | 問い | これが決まらないと | 決める人 | 期限 | 状態 |
|---|---|---|---|---|---|
| Q-07 | 真ソースとランタイムの**手動コピー同期をやめるか** | 規約に書いてあるのに**3 件ずれている**。手動を前提にする限り再発する | 笹尾 | 12/19 | 🔴 |
| Q-08 | AI に**許さない操作**をどう定義するか | 統制系の変更が無審査で通っている（実測 16.7%） | 笹尾 | 12/19 | 🔴 |
| Q-09 | Subagent の命名・粒度をどう統一するか（`-engineer` / `-developer`） | **2 リポジトリで共通エージェント 0 件**。横展開できない | 笹尾 | 12/19 | 🔴 |
| Q-19 | 標準の置き場所はどこか（既存リポジトリ / 新規 / Plugin 配布） | 作ったものがどこに溜まるか決まらない | 笹尾 | 12/19 | 🔴 |
| Q-21 | 受入判定の仕組みをどう作るか（受入条件 → 合否 → 証拠） | 「緑なのに使えない」が止まらない。**現状 0 件** | 笹尾 | 1/9 | 🔴 |
| Q-22 | Memory に何を置き、何を置かないか。鮮度はどう管理するか | 古い観測が事実として扱われる | 笹尾 | 1/16 | 🔴 |

### 1.3 ドキュメント運用

| ID | 問い | これが決まらないと | 決める人 | 期限 | 状態 |
|---|---|---|---|---|---|
| Q-10 | **Word 文書の生成**をどう実現するか | 要件定義書が出せない。**現状 Office は Excel のみ** | 笹尾 | 12/19 | 🔴 |
| Q-11 | **PowerPoint の生成**をどう実現するか | 投資判断資料が出せない | 笹尾 | 12/26 | 🔴 |
| Q-12 | 社内フォーマット（表紙・改訂履歴・承認欄）はあるか。**Markdown からの変換で再現できるか** | 再現できないなら「中身は MD / 体裁はテンプレート」の分離が要る。**未検証** | 笹尾 | 12/19 | 🔴 |
| Q-23 | 承認後の版をどこに置くか（SharePoint / Teams / Git） | 原本が 2 つに割れる | 笹尾 | 12/26 | 🔴 |
| Q-24 | 社内に既存の PJ 運営ルール・開発標準はあるか | **あれば本ガイドと衝突する**。作り直しになる | 笹尾 | 12/12 | 🔴 |

### 1.4 体制・進め方

| ID | 問い | これが決まらないと | 決める人 | 期限 | 状態 |
|---|---|---|---|---|---|
| Q-25 | 実際の体制（人員・役割・決裁者）は | 誰に判断を仰ぐかが決まらない。**Q-01〜Q-06 の「決める人」が埋まらない** | 笹尾 | 12/12 | 🔴 |
| Q-26 | 投資判断の決裁プロセスは（誰が、どの数字を見て、いつ決めるか） | 企画資料の作り方が決まらない | 笹尾 | 12/19 | 🔴 |
| Q-27 | 年末年始の稼働日は | スケジュールの前提（約 7 週）が変わる | 笹尾 | 12/12 | 🔴 |
| Q-28 | 1 月必須 20 件の工数は足りるか | **見積もっていない**。「7 週で足りるか」に答えられていない | 笹尾 | 12/19 | 🔴 |

---

## 2. 決定済み

| ID | 問い | 決定 | 決定日 | 決めた人 |
|---|---|---|---|---|
| D-01 | AI 駆動開発は (a) 開発手法 / (b) 製品機能 のどちらか | **案件未確定のため、まず (a) を「標準化すべき仕組み」として整理する**。Claude Code × GitHub（`gh`）× AWS/Vercel を前提に、Skill / Subagent / Plugin / Memory、およびドキュメント運用（HTML / MS365）を標準化する | 2026-12-07 | 笹尾 |
| D-02 | 「キントーン化」の意味 | **顧客がある程度自由にアプリケーションを改修できる仕組み作り**。decision-cockpit の「UI から Claude Code を呼ぶ」実装が参考になる | 2026-12-07 | 笹尾 |
| D-03 | ブループリントの数値（120 億 / 5 年など）の扱い | **目標値**。ただし目標なので達成するための動きを取る | 2026-12-07 | 笹尾 |
| D-04 | 要件定義書の読み手 | **社内合意および投資判断軸がメイン**。概要設計に繋げるため開発指示にもなりうる。**まず要件定義で必要な成果物一覧の整理から着手する** | 2026-12-07 | 笹尾 |
| D-05 | 1 月の対象範囲 | 黄色網掛け部分が主。ただし**ERP 全体像の把握は範囲内**であり、要件定義では**全体構想（外部 IF）を把握して進める** | 2026-12-07 | 笹尾 |
| D-08 | 各モジュールはどこまでできているか | **HCM はほぼ完成**（連携機能はまだ）／**販売管理はベータ版あり**／**生産管理は PoC レベル**。**連携機能はどのモジュールでも未実装** | 2026-12-09 | 笹尾 |
| D-09 | 製品の括り方 | **ERP = 販売管理 / 生産管理 / 店舗管理**。**HCM = 人事 / 労務管理 / 評価制度 / 給与管理 / タレントマネジメント**。両者が共有するものが **MDM**（**マスタだけでなくトランザクションも含む**。例: 在庫情報） | 2026-12-09 | 笹尾 |
| D-07 | GrowthNow の対象モジュールに販売管理・生産管理・店舗管理を含むか | **含む。** さらに**販売管理と生産管理は既存アプリが存在**し、そのブラッシュアップも笹尾さんの担当範囲 | 2026-12-08 | 笹尾 |
| D-10 | 1/31 の期限は何の期限か | **「2 月の PJ 開始時に要件定義を始められる状態にする」期限**。PJ の具体的なスケジュールは 2 月に決まる。1 月までは企画（費用・ターゲット・ブランディング・マーケティング）・アーキテクチャのブループリント・インプリメント設計の素案を整理する（[事前整理の計画](pre-project-plan.md)） | 2026-12-16 | 笹尾 |
| D-06 | 未決事項を残したまま 1 月に出してよいか | **はみ出しは許容**。ただし**何を確認すべきかは別途整理し、HTML で公開する**（＝本台帳） | 2026-12-07 | 笹尾 |
| D-11 | 製品の中の AI エージェントも Claude Code に寄せるか（アーキ 00 §1.4 の AX 化の箱。旧 N30） | **Claude Code と Claude（チャット形式のものをカスタマイズして使う）に寄せる**（オーナーの言葉は「claude code とclaude（チャット形式のをカスタマイズ）で寄せて」）。Claude を呼ぶ経路（Amazon Bedrock か Anthropic の API か）と、「チャット形式のカスタマイズ」の具体的な形は未決 | 2026-12-16 | 笹尾 |
| D-12 | AWS と Vercel の使い分け基準は。GrowthNow はどちらか（旧 Q-20） | **本番（GrowthNow 本体）は AWS。Vercel は PoC 段階で使う。** アーキ 03 の「PoC を含めて AWS 一本化」の推奨のうち、PoC の部分はこの決定で置き換わる。PoC から本番へ移すときの扱いと、Vercel を扱う標準（現状 0 件）は未決 | 2026-12-16 | 笹尾 |
| D-13 | 「両方」で持つデータ（在庫・引当・与信の残りなど）がデータ HUB とサービス HUB で食い違ったとき、どちらを正とするか（旧 N28。アーキ 05 §1.5） | **データ HUB を完全な正本とする**（オーナーの言葉は「データHUBが完全な正本」）。正とするのは同期が済んだ時点の値と読む（筆者の読み）。まだ同期していないサービス HUB の値（直近の引当など）の扱いと、突き合わせの手順は未決 | 2026-12-16 | 笹尾 |
| D-14 | 個別の取引（受注・仕訳など）で、発生元のアプリの正本とデータ HUB のどちらが正か（旧 N29。アーキ 05 §1.5） | **個別アプリを正本とし、データ HUB へ同期する**（オーナーの言葉は「個別アプリが最初の入り口のため個別アプリを正本としてデータHUBに同期して」）。訂正・取消はアプリで行い、同期で反映すると読む（筆者の読み）。[02](architecture/02-system.md) §1 の「業務トランザクションの正本は各モジュール」と同じ向き。**「正本」は取引を登録・訂正する場所、データ HUB の「唯一の正式データ」は全社で参照・集計するときの唯一の場所、と分けて使う**（オーナー確認 2026-12-16） | 2026-12-16 | 笹尾 |
| D-15 | データ HUB に何を残すか。計算のロジックはどこに置くか | **データ HUB には、個別アプリの業務ロジックの結果だけを残す。データを算出するための個別の計算ロジックは、個別アプリ側で管理する**（オーナーの言葉は「データHUBには個別アプリの業務ロジックの結果のみを正本として残す。※データ算出のための個別計算ロジックなどは個別アプリ側で管理する」）。どこまでを「結果」とするか（明細の全項目か、ID・数量・金額だけか）と、計算途中のデータ（所要量計算の中間など）を残さないことの確認は未決 | 2026-12-16 | 笹尾 |

---

## 3. 集計

| 状態 | 件数 |
|---|---|
| 🔴 未決 | **39** |
| 🟡 確認中 | 1 |
| ✅ 決定 | 15 |

### 期限別

| 期限 | 件数 | 内容 |
|---|---|---|
| **12/12** | **7** | Q-15, Q-16, Q-24, Q-25, Q-27, Q-31, **Q-39** |
| 12/19 | 19 | Q-01〜Q-05, Q-07〜Q-10, Q-12, Q-19, Q-26, Q-28, Q-30, Q-33, Q-35, Q-36, Q-37, **Q-40** |
| 12/26 | 7 | Q-06, Q-11, Q-13, Q-14, Q-23, **Q-38**, **Q-41** |
| 1/9 | 5 | Q-17, Q-18, Q-21, **Q-32, Q-34** |
| 1/16 | 1 | Q-22 |

> **12/12 の 7 件は、どれも「聞けば分かる」類です。** とくに **Q-25（体制）が埋まらないと、他の 23 件の「決める人」が埋まりません**。ここが最初の詰まりどころになります。

> **Q-24（社内に既存標準があるか）も先に潰すべきです。** あれば [PJ 運営ガイド](pj-operation-guide.md) と [システムインプリメント設計](system-implementation-design.md) は作り直しになります。

---

## 4. この台帳で確認していないこと

1. **未決 39 件で網羅できているかは分からない**。要件定義を進めると増えるはず
2. 期限は**こちらで割り振った案**で、関係者と合意していない
3. 「決める人」の多くが**笹尾さん**になっている。実際の決裁者は Q-25 が埋まるまで不明
5. **本台帳と他の文書で前提が食い違っている箇所がある**（2026-12-09 に `system-architect` が指摘）。
   [アーキテクチャ 全体像 §1.2](architecture/00-overview.md) は「マスタはデータハブ方式」「販売管理は Python / PostgreSQL」を
   **確定として**描いているが、本台帳では **Q-02 と Q-29 が未決**のまま。
   オーナー発言を根拠にしているが、**どちらかに揃える必要がある**
6. **Q-29 / Q-30 / Q-31 は 2026-12-08 に追加したもの**で、既存アプリの存在が判明したことによる。同様に**まだ出ていない前提**が他にもある可能性がある
4. 各問いの**難易度・調査工数を見積もっていない**
7. **起票していない候補が 5 件ある**（2026-12-15）。入門 [30 §4.2](basics/30-seisan-gyomu.md) と [31 §4.8](basics/31-seisan-kinou.md) で出た、生産管理の対象形態・製造業の顧客の内訳・実績の粒度と現場システムとの境界・外注と取適法・労務費の出し方。**本台帳の件数には入っていない**

---

## 関連

- [PJ 運営ガイド](pj-operation-guide.md)
- [システムインプリメント設計](system-implementation-design.md)
- [成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
