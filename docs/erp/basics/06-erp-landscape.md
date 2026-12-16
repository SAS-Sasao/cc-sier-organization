# 06 — 世の中の ERP と GrowthNow の差別化

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-06** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | A-3 |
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
| **Microsoft Dynamics 365（D365）** | **ブループリントが比較対象に挙げている製品**。下記 §2.1.1 |

**導入にコンサルが入るのが当たり前**の領域です。製品代より導入費のほうが大きくなることもあります。

#### 2.1.1 D365 Business Central の中身

Microsoft Learn（公式）には次のように書かれています。

> Business Central provides functionality for common business processes in
> **small and medium-sized companies**, mainly within **wholesale and professional services**.
> However, more complex processes, such as **assembly, manufacturing, service, and directed
> warehouse management** are also supported.

**中小企業向け**で、主たる対象は**卸売と専門サービス**。そのうえで**組立・製造・サービス・
指図式倉庫管理**にも対応している、という位置づけです。

公式に挙げられている業務領域は次のとおりです。

| 領域 | 内容（公式の記述より） |
|---|---|
| Finance | 支払・入金、資金繰り、収益の繰延、年度末決算、固定資産 |
| Financial Business Intelligence | 予算・勘定スケジュール・分析ビューによる業績把握 |
| Sales | 見積・受注・返品・得意先、直送 |
| Purchasing | 請求・発注・返品・仕入先 |
| Inventory | 品目登録・分類・在庫調整・**在庫原価計算** |
| Project Management | プロジェクト、資源スケジュール、予算、進捗、工数 |
| Fixed Assets | 固定資産、定期償却、保守費用 |
| Relationship Management | 営業活動の管理（CRM 相当） |
| **Human Resources** | **従業員の記録と、分析目的の欠勤登録** |
| Planning | 生産オペレーションの計画 |
| Assembly Management | 品目を組み合わせてキットにする |
| **Manufacturing** | 製造資源と能力、工程スケジュール、部品の引き当て、製造実行 |
| Warehouse Management | 入出荷の流れ |
| Service Management | サービスコール、サービスオーダー、修理部品 |
| Workflow | 承認を含む業務フロー |
| Exchanging Data Electronically | 電子文書の送受信、銀行ファイルの入出力、為替レート更新 |

> **注目すべきは Human Resources の記述です。** 「従業員の記録」と「欠勤登録」であり、
> **給与計算は含まれていません。** 勤怠管理の記載もありません。
> 日本の給与計算・年末調整は、海外製 ERP が標準では持たない領域です。
> これは §4.6 の差別化に効きます。

### 2.2 B — 国産統合型

GRANDIT / OBIC7 / Biz∫ / GLOVIA / SuperStream-NX / ProActive など。

**日本の商習慣と法令に最初から合っている**のが強みです。締め・手形・源泉・年末調整といった、
グローバル製品が苦手とする部分を標準で持ちます。

### 2.3 B' — 国産クラウド ERP（業種特化型）— **GEN**

**【追加 2026-12-08】** オーナーから公式サイトを教わり、内容を確認しました。

[GEN（ジェン）](https://www.gen-square.com/) は GEN株式会社のクラウド ERP です。
**ここが最も重要な比較相手になります。** 理由は §4.1 で述べます。

| 項目 | 内容（公式サイトより） |
|---|---|
| 中核の機能 | [販売管理](https://www.gen-square.com/) ／ 在庫管理 ／ [生産管理](https://www.gen-square.com/seisan/) |
| 対象 | 中小企業。**業種別に 9 エディション** |
| 価格 | **月額 23,500 円〜**（GEN TRADING の場合・税別・GMSP 除く）。ユーザー数に応じた課金 |
| 実績 | 「バックオフィス支援 20 年の知見」 |
| 補助金 | 「デジタル化・AI導入補助金2026」の対象ツール |

**業種別エディション（9 種）**

| エディション | 対象 |
|---|---|
| GEN FINSIGHT SUITE | 経営企画向け。**「データドリブン経営を目指す製造業のためのインテリジェント ERP」** |
| GEN CRAFTSMAN PRO | 本格的な製造業向け。精密なスケジューリング・工程設計・山崩し |
| GEN CRAFTSMAN | 工場向け |
| GEN PRODUCTS | メーカー向け |
| GEN TRADING | 商社向け |
| GEN WEAR | アパレル向け |
| GEN KITCHEN | 化粧品・食品向け |
| GEN PROJECTS | クリエイティブ向け |
| GEN SUBSCRIBE | サブスク向け |

**生産管理の実装内容**（[公式ページ](https://www.gen-square.com/seisan/)より）

| 機能 | 内容 |
|---|---|
| **MRP エンジン標準搭載** | 内示受注・確定受注を工程／仕入先／外製先ごとに振り分け、オーダーを自動生成。**製番管理とのハイブリッド運用も可能** |
| 進捗・工程管理 | どの部署からも最新の進捗にアクセスできる |
| **高度な原価管理** | 品目別原価に加え、**工場間接費・設備償却の按分（間接費配賦）**に対応 |
| QR／バーコード | ピッキングリスト等に印字。帳票は PDF・Excel 出力、直接メール送信 |
| 連携 | **会計／EDI／EC の取り込みがワンクリック**。フォーマット変換機能。オプションで WEB-EDI |
| **BOOST 機能群（ノーコード）** | **帳票編集・画面構成・項目追加・計算式の追加をノーコードで実装できる** |
| API | 公開済み。スプレッドシート連携あり |
| **GEN DISCOVERY** | サブスクの制約を超え、**専有環境を所有できるオーナー制度** |

### 2.4 C — 業務特化クラウド

| 領域 | 例 |
|---|---|
| 会計 | freee / マネーフォワード クラウド / 奉行クラウド |
| 人事・労務 | SmartHR / ジョブカン / GENERALIST |

**1 領域に絞って安く速く**が特徴です。統合はしておらず、必要なら API でつなぎます。

### 2.5 D — 業務アプリ基盤（ノーコード）

kintone / Microsoft Power Platform など。**ERP ではありません。**
顧客が自分で業務アプリを作る基盤で、ブループリントの「キントーン化」が指しているのはここです。

### 2.6 よくある誤解 — M365 は ERP ではない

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

### 4.0 3 製品の機能カバー範囲

<!-- diagram:y-04 -->

<svg viewBox="0 0 668 778" role="img" aria-label="D365 Business Central、GEN、GrowthNow の機能カバー範囲の比較表。22 領域について、公式に記載が確認できたもの、上位プランのみのもの、確認できていないもの、記載がないものを区別して示している。" style="width:100%;height:auto;min-width:min(100%,547px);max-width:668px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--text)">機能カバー範囲の比較</text>
  <text x="24" y="44" font-size="10" fill="var(--muted)">公式に記載が確認できたものだけ ✓ にしている。? は確認できていないという意味で、無いという意味ではない</text>
  <rect x="236" y="60" width="130" height="30" rx="7" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="301.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="301.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">Microsoft Learn</text>
  <rect x="372" y="60" width="130" height="30" rx="7" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="437.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GEN</text>
  <text x="437.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">公式サイト</text>
  <rect x="508" y="60" width="130" height="30" rx="7" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="573.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="573.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">ブループリント / 想定</text>
  <rect x="24" y="92" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="109" font-size="11" fill="var(--text)">会計・財務</text>
  <circle cx="301.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="134" font-size="11" fill="var(--text)">固定資産</text>
  <circle cx="301.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="142" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="159" font-size="11" fill="var(--text)">販売</text>
  <circle cx="301.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="184" font-size="11" fill="var(--text)">購買</text>
  <circle cx="301.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="192" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="209" font-size="11" fill="var(--text)">在庫</text>
  <circle cx="301.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="234" font-size="11" fill="var(--text)">倉庫管理</text>
  <circle cx="301.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="242" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="259" font-size="11" fill="var(--text)">生産・製造</text>
  <circle cx="301.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">P</text>
  <circle cx="437.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="284" font-size="11" fill="var(--text)">所要量計画（MRP）</text>
  <circle cx="301.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="292" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="309" font-size="11" fill="var(--text)">原価・間接費配賦</text>
  <circle cx="301.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="334" font-size="11" fill="var(--text)">プロジェクト管理</text>
  <circle cx="301.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <rect x="24" y="342" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="359" font-size="11" fill="var(--text)">人事（記録）</text>
  <circle cx="301.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="384" font-size="11" fill="var(--text)">勤怠</text>
  <circle cx="301.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="392" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="409" font-size="11" fill="var(--text)">給与計算</text>
  <circle cx="301.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="434" font-size="11" fill="var(--text)">経費精算</text>
  <circle cx="301.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="301.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="437.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="442" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="459" font-size="11" fill="var(--text)">CRM・顧客管理</text>
  <circle cx="301.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <text x="32" y="484" font-size="11" fill="var(--text)">組み込み分析</text>
  <circle cx="301.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="492" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="509" font-size="11" fill="var(--text)">ノーコード拡張</text>
  <circle cx="301.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.3"/>
  <text x="301.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">△</text>
  <circle cx="437.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="534" font-size="11" fill="var(--text)">API 公開</text>
  <circle cx="301.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="542" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="559" font-size="11" fill="var(--text)">ワークフロー・承認</text>
  <circle cx="301.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="584" font-size="11" fill="var(--text)">EDI・電子データ交換</text>
  <circle cx="301.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="592" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="609" font-size="11" fill="var(--text)">専有環境の選択</text>
  <circle cx="301.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="301.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="437.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="634" font-size="11" fill="var(--text)">業種別エディション</text>
  <circle cx="301.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="33" cy="658" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="33" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">✓</text>
  <text x="48" y="662" font-size="10" fill="var(--muted)">公式に記載あり</text>
  <circle cx="145" cy="658" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="145" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">P</text>
  <text x="160" y="662" font-size="10" fill="var(--muted)">上位プランのみ（BC は Premium）</text>
  <circle cx="348.6" cy="658" r="9" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.3"/>
  <text x="348.6" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">△</text>
  <text x="363.6" y="662" font-size="10" fill="var(--muted)">別製品で可（Power Platform）</text>
  <circle cx="33" cy="680" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="33" y="684" text-anchor="middle" font-size="10" font-weight="700" fill="var(--muted)">?</text>
  <text x="48" y="684" font-size="10" fill="var(--muted)">確認できていない</text>
  <circle cx="155" cy="680" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="155" y="684" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ng)">—</text>
  <text x="170" y="684" font-size="10" fill="var(--muted)">記載なし</text>
  <rect x="24" y="702" width="620" height="54" rx="10" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="40" y="722" font-size="11" font-weight="700" fill="var(--text)">読み取れること: D365 BC は範囲が最も広い。だが<tspan fill="var(--accent2)">勤怠と給与計算は持たない</tspan>（人事は記録が中心）</text>
  <text x="40" y="742" font-size="10.5" fill="var(--muted)">GEN も人事まわりは公式サイトで確認できなかった。GrowthNow の列は ? が多い — <tspan fill="var(--warn)">まだ決めていないということ</tspan></text>
</svg>

<!-- /diagram:y-04 -->

**? は「確認できていない」であって「無い」ではありません。** GEN は公式サイト 2 ページ、
GrowthNow はブループリントと想定しか根拠がないため、?（未確認）が多くなっています。

読み取れることは 3 つです。

| # | 読み取り |
|---|---|
| 1 | **D365 BC の範囲が最も広い。** 固定資産・プロジェクト・倉庫・CRM・ワークフローまで標準で持つ |
| 2 | **その D365 BC に、勤怠と給与計算が無い。** 人事は「記録」が中心（§2.1.1） |
| 3 | **GrowthNow の列は ? が多い。** 競合より劣っているのではなく、**まだ決めていない**ということ |

### 4.1 GEN がほぼ同じことを、既に実装している

ブループリントの主張を、§2 の各分類と突き合わせます。

| GrowthNow の主張 | A/B 統合型 | **GEN** | C 特化型 | D ノーコード | 差別化になるか |
|---|---|---|---|---|---|
| 全業務アプリを持つ | ✅ | ✅ | ❌ | ❌ | **ならない** |
| 全データを保有 | ✅ | ✅ | ❌ | ❌ | **ならない** |
| **データドリブン** | 🔶 | **✅ FINSIGHT SUITE が明示** | ❌ | ❌ | **ならない** |
| BI ツール不要 | 🔶 | 🔶 | ❌ | ❌ | 条件つき（§4.3） |
| コンサル不要 | ❌ | 🔶 | ✅ | ✅ | 条件つき（§4.4） |
| **顧客がノーコードで改修** | 🔶 | **✅ BOOST 機能群** | ❌ | ✅ | **ならない**（§4.5） |
| 販売・在庫・生産を持つ | ✅ | **✅** | ❌ | ❌ | **ならない** |
| @8,000 円 | ❌ | 要確認（§4.2） | ✅ | ✅ | **要検証** |

**GEN の存在によって、差別化の候補がほぼ潰れます。**

- 「データドリブン」は **GEN FINSIGHT SUITE が商品名のレベルで名乗っています**
- 「顧客が自由に改修」は **BOOST 機能群として既に実装されています**
- 販売管理・在庫管理・生産管理という**担当領域そのものが、GEN の中核機能**です
- マルチテナントの分離（Q-03）についても、**GEN DISCOVERY という専有環境の商品が既にあります**

> **これは「似た製品がある」という話ではありません。** GrowthNow が差別化として挙げている
> 項目の多くが、**同じ市場の既存製品に実装済み**だということです。
> 何で勝つのかを、ここから組み直す必要があります。

### 4.2 価格は差別化になる（唯一、数字で確認できた点）

<!-- diagram:y-02 -->

<svg viewBox="0 0 880 470" role="img" aria-label="価格と業務範囲のポジショニング図。縦軸が月額単価、横軸がカバーする業務範囲。Microsoft Dynamics 365 Business Central の 3 プランと、ブループリント記載の現状クラウドサービスおよび GrowthNow の目標価格をプロットしている。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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

**GEN の価格は月額 23,500 円〜**（GEN TRADING の場合・税別・GMSP 除く）です。
ただし **ユーザー単価なのか総額の下限なのかが読み取れませんでした**。
公式には「ユーザー数に応じた柔軟な課金」とあるため、**基本料金の下限**である可能性が高いものの、
**確認できていないので図にはプロットしていません**（§7-3）。

単位が総額の下限だとすると、ユーザー数が増えるほど 1 人あたり単価は下がります。
**@8,000 円との比較は、人数を置かないと成立しません。**

> **【2026-12-09】ブループリントの数字そのものが噛み合っていません。**
> 18 万 Lic × @400 円 × 12 か月 = **8.64 億円/年** で、記載の **6 億円**と 1.44 倍ずれます。
> 6 億から逆算すると単価は **278 円/月**です。**120 億（＝6 億 × 20 倍）の根拠がここに依存**しているため、
> 比較に使う前に確定が要ります（Q-15）。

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

### 4.5 「AI で顧客が改修」は、もう時間差ですらない

当初「ノーコード基盤が既にあるので時間差のみ」と書きましたが、**認識が甘すぎました**。

**GEN は BOOST 機能群として、帳票編集・画面構成・項目追加・計算式の追加をノーコードで
提供しています。** 汎用のノーコード基盤ではなく、**ERP の中に組み込まれた形**です。

つまり [05 全データ保有とマルチテナント](05-data-tenant.md) §4.3 で「差別化の深さを決める」と
書いた線引きは、**GEN が既に引いて商品にしている**ということです。

| | GEN の BOOST | GrowthNow が狙うもの |
|---|---|---|
| 帳票編集 | ✅ | — |
| 画面構成 | ✅ | — |
| 項目追加 | ✅ | — |
| 計算式追加 | ✅ | — |
| **AI による生成** | 公式サイトでは**確認できず** | ここだけが残る |

**残る差は「ノーコードか、AI か」だけです。** しかもこれは追随される側の差です。

### 4.6 競合が持っていないもの — ここしか残らない

§4.1〜4.5 を踏まえると、**GEN や統合型大手が持っていないもの**は次の 3 つだけです。

| # | 持っているもの | なぜ真似できないか |
|---|---|---|
| **1** | **既存の販売管理・生産管理アプリ** | 実際に動いている業務資産。**ただし GEN の生産管理と機能で比べられる**（§4.1） |
| **2** | **既存顧客 830 社・18 万ライセンス** | 導入実績と、乗り換えてもらう足がかり（ブループリント記載。Q-15 で要確認） |
| **3** | **日本の勤怠・給与計算まで 1 つで持つこと** | **D365 BC は持たない**（人事は記録が中心）。GEN も公式サイトでは確認できなかった |

**2 のほうが強い資産です。** 1 は GEN の MRP エンジン・原価配賦・BOOST と**正面から機能比較される**
ためで、既存アプリがそれらに劣っていれば資産になりません（Q-29 で中身を確認する必要があります）。

一方 2 は、**既に自社サービスを使っている顧客**であり、GEN にも大手にも無い接点です。

**3 が、機能面で唯一はっきりした差です。**

D365 BC を入れた会社は、勤怠と給与を別製品で揃え、連携を作ることになります。
GrowthNow は「**販売・生産から、勤怠・給与・会計まで 1 つで**」と言えます。

> **差別化の組み立て方としては、「全業務アプリ＋全データ保有」や「データドリブン」を
> 前面に出すのは避けたほうがよいと考えます。GEN が同じことを言っているためです。**
>
> 代わりに次の 3 つを軸にするほうが、競合が持っていない条件に立脚できます。
>
> 1. **既存 830 社への到達可能性**（GEN にも大手にも無い接点）
> 2. **安く届けられること**（@8,000 円）
> 3. **販売・生産から日本の勤怠・給与まで 1 つで持つこと**（D365 BC に無い）
>
> ただしこれは**こちらの判断であって、決定ではありません**（§7-8）。

### 4.7 差別化が崩れる条件

| 条件 | 何が起きるか |
|---|---|
| 大手が同価格帯を出す | §4.2 の価格差が消える |
| **GEN が @8,000 円帯を出す** | **価格という最後の差が消える**。GEN は補助金対象でもあり、実質負担はさらに下がりうる |
| 既存 830 社が GrowthNow へ移らない | §4.6-2 の資産が機能しない（Q-13） |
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
| GEN（ジェン） | GEN株式会社のクラウド ERP | **販売・在庫・生産が中核。担当領域と重なる** |
| BOOST 機能群 | GEN のノーコード拡張 | 帳票・画面・項目・計算式を顧客が変えられる |
| MRP | 資材所要量計画 | GEN は標準搭載。製番管理とのハイブリッドも |
| 間接費配賦 | 工場間接費・設備償却を品目へ割り振る | GEN は対応済み |
| 業務特化クラウド | 1 領域に絞った SaaS | C が該当。安く速いが統合しない |
| ライセンス単価 | ユーザーあたりの月額 | プランで大きく違う |

---

## 6. 出典

| 内容 | 出典 | 取得 |
|---|---|---|
| D365 BC の業務領域・機能範囲 | [Business functionality supported by Business Central（Microsoft Learn）](https://learn.microsoft.com/ja-jp/dynamics365/business-central/across-business-functionality) — **curl で取得**（4,441 字抽出） | 2026-12-08 |
| D365 Business Central の価格 3 点 | [Dynamics 365 Business Central の価格（Microsoft 日本）](https://www.microsoft.com/ja-jp/dynamics-365/products/business-central/pricing) | 2026-12-08 / curl / 9,473 字抽出 |
| D365(BC) @20,000 円・現状クラウド @400 円・GrowthNow @8,000 円・830 社・18 万 Lic | ブループリント「Growth Now 全体イメージ図」（2026.8.21）。**画像 PDF の目視読み取り** | 2026-12-07 |
| GEN の機能・価格・エディション | [クラウド生産管理システム GEN](https://www.gen-square.com/seisan/) / [GEN 公式トップ](https://www.gen-square.com/) — **curl で取得**（5,382 字 / 3,788 字抽出） | 2026-12-08 |
| その他の製品の分類・特徴 | **一次情報を取得していない**。モデルの知識に基づく記述 | — |

---

## 7. 未確認事項

1. **【解消 2026-12-08】** 「Gen」は GEN株式会社のクラウド ERP と判明し、§2.3 に追加しました。
   ただし **GrowthNow との関係（競合なのか、参考にしている製品なのか、連携先なのか）は
   確認していません**。本資料は競合として扱っています
2. **ブループリントの D365 @20,000 円と公式価格（¥11,994 / ¥16,491）の差を確認していません。**
   税込み・パートナー経由・旧価格のいずれかと思われますが、**根拠がありません**
3. **GEN の月額 23,500 円が、ユーザー単価か総額の下限かを確認していません。**
   そのため図にプロットしていません。**@8,000 円との比較は人数を置かないと成立しません**
4. **SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone の価格を確認していません。**
   そのため §4.2 の図には**プロットしていません**（推測で点を置かない方針）
5. **GEN の機能は公式サイトの記述を読んだだけで、実物を触っていません。**
   §4.1 の「実装済み」判定は、**公式の謳い文句を根拠にしています**
6. **GEN が AI による改修生成を持っているかを確認できていません**（公式サイトに記載が見当たらず）
7. **GEN 以外の製品の機能比較をしていません。** §2 の特徴はモデルの知識に基づく一般論です
8. **§4.6 の「既存 830 社を軸にすべき」は本資料の判断であって、決定ではありません。**
   事業戦略はオーナー・企画側が決めるものです
9. **既存顧客 830 社・18 万 Lic が何のサービスの顧客かを確認していません**（Q-15）。
   GrowthNow へ移行できる顧客なのかは不明です
10. **既存の販売管理・生産管理アプリが、GEN と機能で competitive かを確認していません**（Q-29）。
    §4.6-1 が資産になるかはここで決まります
11. **Y-04 の「?」は確認していないという意味**で、無いという意味ではありません。
    GEN は公式サイト 2 ページ、GrowthNow はブループリントと想定しか根拠がありません
12. **D365 BC の勤怠・給与は「公式の業務領域一覧に無い」ことを根拠にしています。**
    サードパーティのアドオンや、日本向けローカライズで提供されている可能性は**確認していません**
13. **競合が GrowthNow をどう評価するかは分かりません。** 本資料は自社側から見た整理です
