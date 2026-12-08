# 06 — 世の中の ERP と GrowthNow の差別化

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| ドキュメント種別 | ERP 入門 |
| 対象 | 初学者（業務・エンジニア両方） |
| 根拠 | **Microsoft 公式の価格ページを curl で取得**（§6）。他社価格は未確認（§7） |
| 関連 | [ロードマップ](00-curriculum.md) / [ERP とは何か](01-erp-toha.md) |

---

## 1. ひとことで

**GrowthNow が戦う土俵には、すでに強い製品が並んでいます。**

だから差別化は「統合している」ことでは作れません。統合は大手がとっくにやっているためです。
**どこで勝つのかを、競合が持っていないものから定義する**必要があります。

---

## 2. 業務の視点 — ERP まわりの製品は 4 種類に分かれる

「ERP」と呼ばれる製品は 1 種類ではありません。**土俵が違うものを同じ表で比べると判断を誤ります。**

### 2.1 A — グローバル統合型

| 製品 | 特徴 |
|---|---|
| SAP S/4HANA | 大企業向けの代表格。業務を製品の型に合わせる前提が強い |
| Oracle Fusion / NetSuite | NetSuite は中堅向けクラウド |
| **Microsoft Dynamics 365（D365）** | **ブループリントが比較対象に挙げている製品** |

**導入にコンサルが入るのが当たり前**の領域です。製品代より導入費のほうが大きくなることもあります。

### 2.2 B — 国産統合型

GRANDIT / OBIC7 / Biz∫ / GLOVIA / SuperStream-NX / ProActive など。

**日本の商習慣と法令に最初から合っている**のが強みです。締め・手形・源泉・年末調整といった、
グローバル製品が苦手とする部分を標準で持ちます。

### 2.3 C — 業務特化クラウド

| 領域 | 例 |
|---|---|
| 会計 | freee / マネーフォワード クラウド / 奉行クラウド |
| 人事・労務 | SmartHR / ジョブカン / GENERALIST |

**1 領域に絞って安く速く**が特徴です。統合はしておらず、必要なら API でつなぎます。

### 2.4 D — 業務アプリ基盤（ノーコード）

kintone / Microsoft Power Platform など。**ERP ではありません。**
顧客が自分で業務アプリを作る基盤で、ブループリントの「キントーン化」が指しているのはここです。

### 2.5 よくある誤解 — M365 は ERP ではない

| | 中身 | ERP か |
|---|---|---|
| **Microsoft 365（M365）** | Office / Teams / SharePoint / Power Platform | **いいえ**。業務基盤であって ERP ではない |
| **Dynamics 365（D365）** | 財務・販売・在庫・製造・CRM | **はい**。ブループリントの比較対象 |

**名前が 1 文字違いで中身が別物です。** 社内の議論で混ざりやすいので、
「M365」と言われたら Office 側のことか D365 のことかを確認してください。

---

## 3. エンジニアの視点 — 比較すべき軸

機能の多さで比べても差が出ません。**作る側が気にすべき軸**は次です。

| 軸 | 何を見るか | GrowthNow に効く理由 |
|---|---|---|
| **拡張の方式** | アドオン / ノーコード / API のどれで広げるか | Q-01（改修の線引き）そのもの |
| **データの開放度** | 顧客が自分のデータに自由に触れるか | 「全データを保有」の価値はここで決まる |
| テナント方式 | 共有か分離か | Q-03 |
| **導入の重さ** | コンサルが要るか、自分で始められるか | 「コンサル不要」の主張が立つかどうか |
| 法令対応の供給 | ベンダーが改正に追随するか | 国産の強みが出る軸 |
| 単価 | ユーザーあたり月額 | §4.2 |

---

## 4. GrowthNow の差別化 — 主張を 1 つずつ検証する

### 4.1 「統合している」は差別化にならない

ブループリントの主張を、§2 の分類と突き合わせます。

| GrowthNow の主張 | 既にやっている相手 | 差別化になるか |
|---|---|---|
| 全業務アプリを持つ | A・B の統合型は全部やっている | **ならない** |
| 全データを保有 | 同上 | **ならない** |
| BI ツール不要 | 統合型も標準帳票は持つ | **条件つき**（§4.3） |
| コンサル不要 | C の業務特化クラウドは既にそう | **条件つき**（§4.4） |
| AI で顧客が改修 | D のノーコード基盤が近い。AI 生成は各社が追随中 | **時間差のみ**（§4.5） |
| @8,000 円 | — | **なる**（§4.2） |

**「全業務アプリ＋全データ保有」は、A・B と正面からぶつかる土俵です。**
そこで機能の多さを競うのは、後発として不利な戦い方になります。

### 4.2 価格は差別化になる（唯一、数字で確認できた点）

<!-- diagram:y-02 -->

<svg viewBox="0 0 880 470" role="img" aria-label="価格と業務範囲のポジショニング図。縦軸が月額単価、横軸がカバーする業務範囲。Microsoft Dynamics 365 Business Central の 3 プランと、ブループリント記載の現状クラウドサービスおよび GrowthNow の目標価格をプロットしている。" style="width:100%;height:auto;max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <line x1="92" y1="342" x2="840" y2="342" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="346" text-anchor="end" font-size="10" fill="var(--muted)">0</text>
  <line x1="92" y1="276" x2="840" y2="276" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="280" text-anchor="end" font-size="10" fill="var(--muted)">4,000</text>
  <line x1="92" y1="210" x2="840" y2="210" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="214" text-anchor="end" font-size="10" fill="var(--muted)">8,000</text>
  <line x1="92" y1="145" x2="840" y2="145" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="149" text-anchor="end" font-size="10" fill="var(--muted)">12,000</text>
  <line x1="92" y1="79" x2="840" y2="79" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="83" text-anchor="end" font-size="10" fill="var(--muted)">16,000</text>
  <line x1="92" y1="46" x2="92" y2="342" stroke="var(--border2)" stroke-width="1.6"/>
  <line x1="92" y1="342" x2="840" y2="342" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="30" y="28" font-size="11" font-weight="700" fill="var(--accent2)">月額（円 / ユーザー）</text>
  <text x="92" y="368" font-size="11" fill="var(--muted)">狭い</text>
  <text x="840" y="368" text-anchor="end" font-size="11" fill="var(--muted)">全業務</text>
  <text x="466.0" y="370" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">カバーする業務範囲 →</text>
  <rect x="750" y="71" width="82" height="140" fill="color-mix(in srgb,var(--accent2) 12%,transparent)" stroke="var(--accent2)" stroke-dasharray="4 4"/>
  <text x="791" y="141" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">約 1/2</text>
  <circle cx="197" cy="322" r="9" fill="var(--info)" opacity=".9"/>
  <circle cx="197" cy="322" r="15" fill="none" stroke="var(--info)" opacity=".45"/>
  <text x="219" y="290" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="219" y="305" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">Team Members</text>
  <text x="219" y="320" text-anchor="start" font-size="9.5" fill="var(--info)">¥1,199／参照・承認・限定更新</text>
  <circle cx="556" cy="145" r="9" fill="var(--accent)" opacity=".9"/>
  <circle cx="556" cy="145" r="15" fill="none" stroke="var(--accent)" opacity=".45"/>
  <text x="534" y="113" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="534" y="128" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">Essentials</text>
  <text x="534" y="143" text-anchor="end" font-size="9.5" fill="var(--accent)">¥11,994／財務・営業・業務管理</text>
  <circle cx="735" cy="71" r="9" fill="var(--accent)" opacity=".9"/>
  <circle cx="735" cy="71" r="15" fill="none" stroke="var(--accent)" opacity=".45"/>
  <text x="713" y="39" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="713" y="54" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">Premium</text>
  <text x="713" y="69" text-anchor="end" font-size="9.5" fill="var(--accent)">¥16,491／＋サービス管理・製造</text>
  <circle cx="122" cy="335" r="9" fill="var(--muted)" opacity=".9"/>
  <circle cx="122" cy="335" r="15" fill="none" stroke="var(--muted)" opacity=".45"/>
  <text x="144" y="351" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">現状クラウドサービス</text>
  <text x="144" y="366" text-anchor="start" font-size="9.5" fill="var(--muted)">¥400／範囲は未確認</text>
  <circle cx="803" cy="210" r="9" fill="var(--accent2)" opacity=".9"/>
  <circle cx="803" cy="210" r="15" fill="none" stroke="var(--accent2)" opacity=".45"/>
  <text x="781" y="226" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">GrowthNow（目標）</text>
  <text x="781" y="241" text-anchor="end" font-size="9.5" fill="var(--accent2)">¥8,000／全業務アプリ＋全データ</text>
  <rect x="24" y="384" width="832" height="68" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="40" y="404" font-size="10.5" fill="var(--text)"><tspan font-weight="700">D365 の 3 点</tspan>: Microsoft 公式（日本）の価格ページ。年払い・税別。2026-12-08 取得</text>
  <text x="40" y="422" font-size="10.5" fill="var(--text)"><tspan font-weight="700">現状クラウド / GrowthNow の 2 点</tspan>: ブループリント（画像 PDF の目視読み取り）。<tspan fill="var(--warn)">数値は Q-15 / D-03 で要確認</tspan></text>
  <text x="40" y="440" font-size="10" fill="var(--warn)">SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone は<tspan font-weight="700">価格を確認していないため非表示</tspan>。推測で点を置かない</text>
</svg>

<!-- /diagram:y-02 -->

Microsoft 公式（日本）の価格は次のとおりでした（2026-12-08 取得、年払い・税別）。

| プラン | 月額 | 含むもの |
|---|---|---|
| Business Central Team Members | **¥1,199** | 参照・承認・限定的な更新 |
| Business Central Essentials | **¥11,994** | 財務・営業・業務管理 |
| Business Central Premium | **¥16,491** | ＋ **サービス管理・製造** |

**GrowthNow の @8,000 円は、Premium の約 1/2、Essentials の約 2/3 です。** 価格差は実在します。

> **ブループリントの記載（D365(BC) @20,000 円/月）は公式価格より高めです。**
> 税込み・パートナー経由・古い情報のいずれかかもしれませんが、**確認していません**（§7-2）。
> **比較の根拠になる数字なので、どちらを使うかを決める必要があります。**

**製造を含むのは Premium だけ**という点も重要です。笹尾さんの担当である生産管理は、
**D365 では上位プランの機能**にあたります。ここが直接の比較相手です。

### 4.3 「BI ツール不要」が差別化になる条件

統合型も標準帳票は持っています。**帳票が出ることは差別化になりません。**

差が出るのは **指標の定義を誰が持つか**です。

| | 今の一般的な姿 | GrowthNow が狙えること |
|---|---|---|
| 指標の定義 | コンサルや情シスが都度決める | **製品に最初から入っている** |
| 使う人 | 分析が分かる人 | 現場の人 |

**「この数字は何を分母にしているか」を製品が答えられること**が差別化の中身です。
→ Q-06（12/26）はここを決める問いです。

### 4.4 「コンサル不要」が差別化になる条件

C の業務特化クラウドは、すでにコンサル無しで導入できます。
**「コンサル不要」単体では C と同じ**です。

GrowthNow が言えるのは「**全業務をカバーしていながら**コンサル不要」であり、
**A・B の統合範囲と、C の導入の軽さを両立する**という主張になります。

ただし次の衝突があります。

> コンサルを不要にするほど、ブループリントの収益源にある
> **「AX コンサルフィー」が減ります。** どちらを取るかは事業判断です（Q-14 と関係）。

### 4.5 「AI で顧客が改修」は時間差でしかない

ノーコード基盤（D）は既にあり、AI によるアプリ生成も各社が追随しています。
**ここは持続的な差別化になりにくい**領域です。

差別化として成立させるなら、**ERP のデータモデルを理解した上で改修できること**が条件になります。
汎用のノーコード基盤には、会計の締めも職務分離も人事マスタの履歴もありません。
[05 全データ保有とマルチテナント](05-data-tenant.md) §4.3 の線引き（Q-01）が、
そのまま差別化の深さを決めます。

### 4.6 競合が持っていないもの — ここが本命

§4.1〜4.5 を踏まえると、**競合が真似できないもの**は次の 2 つです。

| # | 持っているもの | なぜ真似できないか |
|---|---|---|
| **1** | **既存の販売管理・生産管理アプリ** | 実際に動いている業務資産。ゼロから作る相手は追いつくのに時間がかかる |
| **2** | **既存顧客 830 社・18 万ライセンス** | 導入実績と、乗り換えてもらう足がかり（ブループリント記載。Q-15 で要確認） |

**この 2 つはブループリントの「主張」ではなく「事実」です。** 主張は真似されますが、
既存の資産と顧客基盤は真似されません。

> **差別化の組み立て方としては、「全業務アプリ＋全データ保有」を前面に出すより、
> 「既存の販売・生産の資産を核に、全業務へ広げる」と言うほうが強いはずです。**
> ただしこれは**こちらの判断であって、決定ではありません**（§7-5）。

### 4.7 差別化が崩れる条件

| 条件 | 何が起きるか |
|---|---|
| 大手が同価格帯を出す | §4.2 の価格差が消える |
| 既存アプリの作り直しが必要になる | §4.6-1 の資産が資産でなくなる（Q-29 / Q-30） |
| 指標定義を製品に載せない | §4.3 が「ただの標準帳票」になる |
| アドオンを自由にしすぎる | 「全データ保有」が成立せず、§4.1 の主張自体が崩れる |

---

## 5. 用語（業務用語 ↔ 技術用語）

| 用語 | 意味 | 注意 |
|---|---|---|
| M365 | Microsoft 365（Office / Teams / Power Platform） | **ERP ではない** |
| D365 | Dynamics 365（ERP / CRM） | ブループリントの比較対象 |
| Business Central（BC） | D365 の中堅企業向け ERP | 製造は Premium のみ |
| ノーコード基盤 | 顧客が自分でアプリを作る土台 | kintone / Power Platform |
| 統合型 ERP | 全業務を 1 製品で覆う形 | A・B が該当 |
| 業務特化クラウド | 1 領域に絞った SaaS | C が該当。安く速いが統合しない |
| ライセンス単価 | ユーザーあたりの月額 | プランで大きく違う |

---

## 6. 出典

| 内容 | 出典 | 取得 |
|---|---|---|
| D365 Business Central の価格 3 点 | [Dynamics 365 Business Central の価格（Microsoft 日本）](https://www.microsoft.com/ja-jp/dynamics-365/products/business-central/pricing) | 2026-12-08 / curl / 9,473 字抽出 |
| D365(BC) @20,000 円・現状クラウド @400 円・GrowthNow @8,000 円・830 社・18 万 Lic | ブループリント「Growth Now 全体イメージ図」（2026.8.21）。**画像 PDF の目視読み取り** | 2026-12-07 |
| 各製品の分類・特徴（§2.1〜2.4） | **一次情報を取得していない**。モデルの知識に基づく記述 | — |

---

## 7. 未確認事項

1. **「Gen」が何を指すか特定できていません。** 依頼に挙がった名前ですが、候補として
   GENERALIST（人事システム）/ GRANDIT / その他 が考えられ、**どれか確認できていません**。
   §2 の分類にも含めていません。**教えていただければ追記します**
2. **ブループリントの D365 @20,000 円と公式価格（¥11,994 / ¥16,491）の差を確認していません。**
   税込み・パートナー経由・旧価格のいずれかと思われますが、**根拠がありません**
3. **SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone の価格を確認していません。**
   そのため §4.2 の図には**プロットしていません**（推測で点を置かない方針）
4. **各製品の機能比較をしていません。** §2 の特徴はモデルの知識に基づく一般論であり、
   **最新の製品仕様と突き合わせていません**
5. **§4.6 の「既存資産を核に据えるべき」は本資料の判断であって、決定ではありません。**
   事業戦略はオーナー・企画側が決めるものです
6. **既存顧客 830 社・18 万 Lic が何のサービスの顧客かを確認していません**（Q-15）。
   GrowthNow へ移行できる顧客なのかは不明です
7. **競合が GrowthNow をどう評価するかは分かりません。** 本資料は自社側から見た整理です
