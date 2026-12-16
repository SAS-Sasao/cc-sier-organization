# 01 — ERP とは何か

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-01** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方） |
| 関連 | [ロードマップ](00-curriculum.md) / [会計の基本](02-kaikei.md) |

---

## 1. ひとことで

**会社の業務とお金の記録を 1 つの仕組みに載せ、「同じことを二度入力する」「部門ごとに数字が違う」をなくすための仕組み**です。

ERP は Enterprise Resource Planning の略ですが、**名前から意味を読み取ろうとしないほうがよい**です。
もともとは生産計画の用語で、今の使われ方（基幹業務システム一式）とはずれています。

---

## 2. 業務の視点

### 2.1 ERP がない会社で起きること

販売は販売管理ソフト、在庫は Excel、会計は会計ソフト、給与は給与ソフト。
それぞれが別々にデータを持つと、次が起きます。

| 症状 | 具体例 |
|---|---|
| **二重入力** | 受注を販売システムに入れ、同じ内容を会計にも手で入れる |
| **数字が合わない** | 営業が見る売上と、経理が締めた売上が違う |
| **月次が遅い** | 各システムから出力して突き合わせる作業に数日かかる |
| **聞かないと分からない** | 「この取引は入金済みか」が担当者に聞かないと分からない |

### 2.2 ERP が解くこと

**1 つの取引を 1 回だけ記録し、各部門がそれぞれの見方で同じデータを見る。**

<!-- diagram:b-01 -->

<svg viewBox="0 0 880 330" role="img" aria-label="ERP が解くこと。受注を 1 回だけ入力すると、営業・在庫・会計・経営がそれぞれの見方で同じデータを見る。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="300" y="22" width="280" height="68" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB1)"/>
  <circle cx="336" cy="56" r="19" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.59" stroke-linecap="round"><circle cx="336" cy="51.0524" r="4.0052"/><path d="M328.6964,64.4816 a7.303599999999999,6.832399999999999 0 0 1 14.607199999999999,0"/></g>
  <text x="366" y="50" font-size="15" font-weight="700" fill="var(--text)">受注を 1 回だけ入力</text>
  <text x="366" y="70" font-size="10.5" fill="var(--muted)">入力する人も、入力する場所も 1 つ</text>
  <line x1="440" y1="90" x2="440" y2="118" stroke="var(--muted)" stroke-width="1.8"/>
  <line x1="118" y1="118" x2="762" y2="118" stroke="var(--muted)" stroke-width="1.8"/>
  <line x1="118" y1="118" x2="118" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="22" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="118.0" cy="180" r="17" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.32" stroke-linecap="round"><circle cx="118.0" cy="175.5732" r="3.5836"/><path d="M111.4652,187.5888 a6.5348,6.113199999999999 0 0 1 13.0696,0"/></g>
  <text x="118" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">営業</text>
  <text x="118" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">受注残として見える</text>
  <line x1="333" y1="118" x2="333" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="237" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="332.66999999999996" cy="180" r="17" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.90"><ellipse cx="332.66999999999996" cy="174.73" rx="6.9563999999999995" ry="2.7403999999999997"/><path d="M325.7136,174.73 v10.54 a6.9563999999999995,2.7403999999999997 0 0 0 13.912799999999999,0 v-10.54"/><path d="M325.7136,180 a6.9563999999999995,2.7403999999999997 0 0 0 13.912799999999999,0"/></g>
  <text x="333" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">在庫</text>
  <text x="333" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">引当がかかる</text>
  <line x1="547" y1="118" x2="547" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="451" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="547.3399999999999" cy="180" r="17" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.90" stroke-linejoin="round"><path d="M541.8591999999999,171.568 h7.1672 l3.7943999999999996,3.7943999999999996 v13.0696 h-10.961599999999999 Z"/><path d="M544.3888,180.4216 h5.9024"/><path d="M544.3888,183.7944 h5.9024"/></g>
  <text x="547" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="547" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">売掛金が立つ</text>
  <line x1="762" y1="118" x2="762" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="666" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="762.01" cy="180" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90" stroke-linecap="round"><rect x="755.8968" y="173.8868" width="12.226399999999998" height="12.226399999999998" rx="1.8971999999999998"/><rect x="759.4804" y="177.4704" width="5.0592" height="5.0592" rx="0.8432"/><path d="M758.848,173.8868 V171.1464"/><path d="M758.848,186.1132 V188.8536"/><path d="M755.8968,176.838 H753.1564"/><path d="M768.1232,176.838 H770.8636"/><path d="M762.01,173.8868 V171.1464"/><path d="M762.01,186.1132 V188.8536"/><path d="M755.8968,180 H753.1564"/><path d="M768.1232,180 H770.8636"/><path d="M765.172,173.8868 V171.1464"/><path d="M765.172,186.1132 V188.8536"/><path d="M755.8968,183.162 H753.1564"/><path d="M768.1232,183.162 H770.8636"/></g>
  <text x="762" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">経営</text>
  <text x="762" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">売上見込みに反映</text>
  <rect x="80" y="258" width="720" height="40" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="440" y="275" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">見え方は部門ごとに違うが、元になっているデータは同じ 1 件</text>
  <text x="440" y="291" text-anchor="middle" font-size="10" fill="var(--muted)">これが無いと、二重入力・数字の不一致・月次の遅れが起きる</text>
</svg>

<!-- /diagram:b-01 -->

### 2.3 代表的なモジュール

| モジュール | 扱うもの |
|---|---|
| 会計（FI/GL） | 仕訳・総勘定元帳・決算 |
| 販売（SD） | 見積・受注・出荷・請求 |
| 購買（MM） | 発注・入荷・買掛 |
| 在庫 | 入出庫・棚卸 |
| 生産 | 部品表・所要量計算 |
| 人事（HCM） | 人事・給与・勤怠・評価 |

**GrowthNow が対象にするのは次です。**

| モジュール | 単体機能の状態 | 連携機能 | 笹尾さんの関わり |
|---|---|---|---|
| **HCM・GW**（人事・労務・評価・給与） | **ほぼ完成** | **未実装** | 連携先として理解が要る |
| **販売管理** | **ベータ版あり**（Python / PostgreSQL） | **未実装** | **メインで担当** |
| **生産管理** | **PoC レベル** | **未実装** | **メインで担当** |
| 店舗管理 | 未確認（Q-31） | 未実装 | 対象に含む |
| 会計 | 未着手 | 未実装 | 連携先として理解が要る |
| 勤怠管理 ／ 経費管理 ／ 明細発行 | 未着手 | 未実装 | 連携先として理解が要る |
| 購買 ／ 在庫 | 未確認（Q-31） | — | 不明 |

出どころ: ブループリント（モジュールの一覧）＋ **オーナー確認 2026-12-09**（成熟度）

> **ブループリントの ERP 箱に書かれているのは下半分だけです。** 担当の中心である
> 販売管理・生産管理は図に明記されておらず、オーナー確認で判明しました。
> **図だけを読むと範囲を取り違えます。**

> **「既存アプリのブラッシュアップ」の意味が、モジュールごとに違います。**
> HCM は仕上げ、販売管理は改良、**生産管理は実質これから作る**（PoC レベル）。
> 同じ扱いで工数を見積もると外します。

> **連携機能はどのモジュールでも未実装です。** HCM がほぼ完成していながら連携だけ残っている、
> という状態が、この案件の構図を端的に示しています。
> **残っている仕事の本体はモジュールではなく連携層**です
> （[アーキテクチャ 全体像 §2](../architecture/00-overview.md)）。

---

## 3. エンジニアの視点

### 3.1 「統合」の実体は 3 つ

「統合されている」は曖昧な言葉です。実装としては次の 3 つを指します。

| # | 何を共有するか | 共有しないとどうなるか |
|---|---|---|
| 1 | **マスタ**（取引先・商品・組織・従業員） | 同じ取引先が別 ID で二重登録される |
| 2 | **取引の記録**（最終的に仕訳へ落ちる） | 業務上の売上と会計上の売上がずれる |
| 3 | **参照整合**（削除・変更の伝播ルール） | 使われている取引先が消せてしまう |

**1 つの DB に入れることが統合ではありません。** 同じ DB でもマスタが二重なら統合されていません。

### 3.2 なぜ ERP は作るのが難しいのか

| 理由 | 具体的に何が制約になるか |
|---|---|
| **止められない** | 月次・給与計算には締切がある。障害が日程に直撃する |
| **消せない** | 会計記録は訂正しても**消さない**（監査証跡）。論理削除すら設計が要る |
| **法令が変わる** | 税率・制度改正が外から来る。改修が終わらない |
| **業務が会社ごとに違う** | 「標準で入る」業務が実は入らない。アドオンが増える |
| **間違いが金銭に直結する** | テストで落とすと決算が狂う |

> **「AI で速く作る」が最も効きにくいのがこの領域です。** 速く書けても、
> 正しさの担保（監査証跡・職務分離・締め処理）は速度では解決しません。

### 3.3 モノリスかモジュールか

| 方式 | 長所 | 短所 |
|---|---|---|
| 単一アプリ（モノリス） | 整合が取りやすい。結合が簡単 | 一部の変更が全体に波及。スケールしにくい |
| モジュール分割 | 独立して開発・配備できる | **モジュール間の整合が自前の責任になる** |

ERP で分割を選ぶ場合、**「仕訳が二重に立たない」「マスタが分裂しない」をどう保証するか**が
設計の本体になります。これは [05 全データ保有とマルチテナント](05-data-tenant.md) で扱います。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 「全業務アプリ＋全データを保有」は統合の極端版

ブループリントの中核主張は、業務アプリを GrowthNow に寄せ、**データが 1 箇所に揃う**ことです。
揃っているから BI もコンサルも要らない、という論理構成になっています。

これは §3.1 の「統合」を、**モジュール間だけでなく顧客の全業務に広げる**という主張です。

### 4.2 対立する要求が同居している

ブループリントには「ユーザー固有アドオン環境」も並んでいます。
**この 2 つは設計上まっすぐ衝突します。**

| | 求めること | 相手に与える影響 |
|---|---|---|
| 全データを保有 | 統一されたデータ構造 | アドオンの自由度を縛る |
| 個社アドオン | 自由にデータ構造を足せる | 統一構造を壊す |

→ **Q-01**（改修の線引き）と **Q-02**（データの持ち方）は**対で決める**必要があります。
片方だけ決めると、もう片方で破綻します。

### 4.3 対象モジュールは「持つ」。ただし既存アプリがある

**【更新 2026-12-08】** オーナー確認により、**販売管理・生産管理・店舗管理も対象**と判明しました。
うち**販売管理と生産管理は既存アプリが存在**し、**ブラッシュアップ**が担当範囲です。

これで §2.3 の疑問（持つのか持たないのか）は解けましたが、**別の論点が立ちます**。

| 論点 | 新規開発なら | 既存アプリのブラッシュアップなら |
|---|---|---|
| 要件定義のやり方 | To-Be だけ書く | **As-Is の把握が先に要る** |
| データモデル | 自由に設計できる | **既存の構造に引きずられる** |
| 「全データを保有」 | 最初から統合できる | **既存アプリのデータをどう取り込むかが課題** |
| 移行 | 不要 | **既存顧客のデータ移行が要る** |
| 工数 | 作る量で決まる | **現状を読む時間が加わる** |

**とくに 3 行目が重いです。** 既存の販売管理・生産管理が別のデータ構造を持っているなら、
「全業務アプリ＋全データを保有」という主張は、**既存アプリを作り直すか、統合層を挟むか**の
どちらかを選ばないと成立しません。

→ これは [05 全データ保有とマルチテナント](05-data-tenant.md) §4.1（Q-02 / Q-03）に
**既存アプリという条件が加わった**ということです。新しい未決として
**Q-29 / Q-30 / Q-31** を [未決事項台帳](../open-questions.md) に立てました。

### 4.4 会計への仕訳はどこから来るか

販売管理・生産管理を持つなら、**売上と原価の仕訳はそこから流れてきます**。

<!-- diagram:b-02 -->

<svg viewBox="0 0 880 352" role="img" aria-label="会計への仕訳の出どころ。販売管理の売上、生産管理の原価、経費管理の費用、勤怠と給与の人件費が会計の総勘定元帳へ集まり、試算表と決算書になる。販売と生産は既存アプリのため既存システム連携になる。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="24" font-size="11.5" font-weight="700" fill="var(--accent2)">仕訳の出どころ</text>
  <rect x="24" y="40" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="67" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linejoin="round"><path d="M48.8416,59.064 h6.7456000000000005 l3.5711999999999997,3.5711999999999997 v12.3008 h-10.3168 Z"/><path d="M51.2224,67.3968 h5.5552"/><path d="M51.2224,70.5712 h5.5552"/></g>
  <text x="80" y="64" font-size="13" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="80" y="81" font-size="9.5" fill="var(--muted)">売上計上</text>
  <rect x="188" y="57" width="72" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)"/>
  <text x="224.0" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">既存アプリ</text>
  <path d="M280,67 C340,67 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="106" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="133" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linecap="round"><rect x="48.2464" y="127.2464" width="11.5072" height="11.5072" rx="1.7855999999999999"/><rect x="51.6192" y="130.6192" width="4.7616" height="4.7616" rx="0.7936"/><path d="M51.024,127.2464 V124.66720000000001"/><path d="M51.024,138.7536 V141.3328"/><path d="M48.2464,130.024 H45.6672"/><path d="M59.7536,130.024 H62.3328"/><path d="M54,127.2464 V124.66720000000001"/><path d="M54,138.7536 V141.3328"/><path d="M48.2464,133 H45.6672"/><path d="M59.7536,133 H62.3328"/><path d="M56.976,127.2464 V124.66720000000001"/><path d="M56.976,138.7536 V141.3328"/><path d="M48.2464,135.976 H45.6672"/><path d="M59.7536,135.976 H62.3328"/></g>
  <text x="80" y="130" font-size="13" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="80" y="147" font-size="9.5" fill="var(--muted)">原価計上</text>
  <rect x="188" y="123" width="72" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)"/>
  <text x="224.0" y="137" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">既存アプリ</text>
  <path d="M280,133 C340,133 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="172" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="199" r="16" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.79" stroke-linejoin="round"><path d="M48.8416,191.064 h6.7456000000000005 l3.5711999999999997,3.5711999999999997 v12.3008 h-10.3168 Z"/><path d="M51.2224,199.3968 h5.5552"/><path d="M51.2224,202.5712 h5.5552"/></g>
  <text x="80" y="196" font-size="13" font-weight="700" fill="var(--text)">経費管理</text>
  <text x="80" y="213" font-size="9.5" fill="var(--muted)">費用計上</text>
  <rect x="202" y="189" width="58" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)"/>
  <text x="231.0" y="203" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">新規</text>
  <path d="M280,199 C340,199 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="238" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="265" r="16" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.18" stroke-linecap="round"><circle cx="54" cy="260.8336" r="3.3728000000000002"/><path d="M47.8496,272.1424 a6.1504,5.7536 0 0 1 12.3008,0"/></g>
  <text x="80" y="262" font-size="13" font-weight="700" fill="var(--text)">勤怠 → 給与</text>
  <text x="80" y="279" font-size="9.5" fill="var(--muted)">人件費</text>
  <rect x="202" y="255" width="58" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)"/>
  <text x="231.0" y="269" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">新規</text>
  <path d="M280,265 C340,265 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="404" y="150" width="212" height="80" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shlB2)"/>
  <circle cx="440" cy="190" r="20" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.23"><ellipse cx="440" cy="183.8" rx="8.184000000000001" ry="3.224"/><path d="M431.816,183.8 v12.4 a8.184000000000001,3.224 0 0 0 16.368000000000002,0 v-12.4"/><path d="M431.816,190 a8.184000000000001,3.224 0 0 0 16.368000000000002,0"/></g>
  <text x="470" y="184" font-size="15" font-weight="700" fill="var(--text)">会計（GL）</text>
  <text x="470" y="203" font-size="10" fill="var(--muted)">総勘定元帳</text>
  <text x="470" y="219" font-size="10" fill="var(--muted)">追記のみ・締めでロック</text>
  <line x1="620" y1="190" x2="656" y2="190" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB2)"/>
  <rect x="664" y="150" width="190" height="38" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="680" y="167" font-size="12" font-weight="700" fill="var(--text)">試算表</text>
  <text x="680" y="181" font-size="9.5" fill="var(--muted)">締めた結果</text>
  <rect x="664" y="196" width="190" height="38" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="680" y="213" font-size="12" font-weight="700" fill="var(--text)">決算書</text>
  <text x="680" y="227" font-size="9.5" fill="var(--muted)">年度の確定</text>
  <rect x="24" y="306" width="830" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="40" y="327" font-size="10.5" fill="var(--text)">販売管理・生産管理は既存アプリ。会計へ渡す仕訳の IF は「モジュール間」ではなく「既存システム連携」になる（Q-30）</text>
</svg>

<!-- /diagram:b-02 -->

既存アプリから仕訳を受け取る場合、**モジュール間 IF（外部 IF 一覧の A 系）が内部ではなく
既存システム連携**になります。外部 IF 一覧の見直しが必要です。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 伝票 | 1 件のトランザクション記録 | 「伝票」は紙を指すこともある |
| 計上する | 会計記録（仕訳）を作る | 「入力した」とは別。計上日が重要 |
| 締める | 対象期間を変更不可にする | 単なるフラグではなくロック処理 |
| マスタ | 参照される基準データ | 更新頻度が低いだけで、不変ではない |
| トランザクション | 日々発生する取引データ | DB の「トランザクション」とは別の意味 |
| モジュール | 業務領域ごとの機能のまとまり | デプロイ単位とは限らない |
| 基幹システム | 止まると業務が止まるシステム | ERP とほぼ同義で使われる |

> **「トランザクション」は業務用語と技術用語で意味が違います。** 会話が噛み合わない
> 典型なので、どちらの意味かを明示してください。

---

## 6. 出典

| 内容 | 出典 |
|---|---|
| GrowthNow の対象モジュール | ブループリント「Growth Now 全体イメージ図」（2026.8.21）。**画像 PDF を目視で読み取ったもの** |
| 対立する要求の指摘 | [プログラム計画 §3.1](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) |

**本トピックの ERP 一般論は、外部の一次情報を取得して書いたものではありません。**
モデルの知識に基づく説明であり、**教科書や規格と突き合わせていません**（§7-2）。

---

## 7. 未確認事項

1. **【さらに一部解消 2026-12-09】** 各モジュールの**成熟度**が判明した
   （HCM ほぼ完成 / 販売管理ベータ / 生産管理 PoC / 連携は全て未実装）。
   ただし **①既存コードの中身（スキーマ・規模・データ構造）、②統合するのか連携するのか（Q-37）、
   ③店舗管理に既存があるのか**は依然として未確認（Q-29 / Q-30 / Q-31 / Q-35）。
   **購買・在庫**についても言及がなく、対象かどうか分かっていない
2. **ERP 一般論の記述を一次情報と突き合わせていない。** モジュール分類や略称（FI/SD/MM）は
   製品（SAP 等）によって異なり、本資料は代表的な呼び方を挙げたにすぎない
3. §3.2「AI で速く作るが効きにくい」は**実測ではなく判断**。本案件での計測はしていない
4. §4.3 の「要件定義の量が倍近く変わる」は**見積もりであって試算していない**
5. GrowthNow が既存のどの製品と比較されるか（D365 以外）を**確認していない**
