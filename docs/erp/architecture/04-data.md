# 04 — データアーキテクチャ（ゴールデンマスタの整理）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-15（§3.3 に置き場所の見方と図 A-15 を追加） |
| ドキュメント種別 | アーキテクチャ（v0.1 叩き台） |
| 文書 ID | **AR-04** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・D-2・G-1・G-4 |
| 対象 | 汎化したデータモデルの枠組みと、MDM でゴールデンマスタとして扱うエンティティ／個別アプリだけで持つエンティティの仕分け |
| 決めたいこと | **Q-40「MDM にどこまで上げるか」（期限 12/19）**の判断材料。成果物 C-4（概念データモデル）の手前の整理 |
| 関連 | [全体像](00-overview.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) / [入門 03 マスタと履歴](../basics/03-master-rireki.md) |

> **本書は To-Be の叩き台です。** 既存アプリ（HCM・販売管理・生産管理）が**いまどのマスタを持っているかは見ていません**（Q-29 / Q-35）。
> また、[システム構成](02-system.md)と同じく「**マスタはデータハブ方式**」（Q-02 未決）を前提に置いています。

---

## 0. 先に結論

1. **63 のエンティティを、5 段 × 4 列の枠に並べました**（§2）。横は自社組織・取引先・品目に「横断」を足した 4 列、縦はリファレンス・リソース・関係・ビジネスルール・トランザクションの 5 段です
2. **仕分けは 4 区分にしました**（§3）。ゴールデンマスタ **23**、共通コード **14**、共通トランザクション **4**、個別アプリ **21**（ほか MDM の外 1）
3. **ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段はほとんど個別アプリに残ります。** 価格・部品表・給与規程のように 1 つのアプリの業務処理と一体のものは、MDM に上げると各アプリが身動きできなくなるためです
4. **判定の基準は「2 つ以上のアプリが、業務の処理中に同じ値を使うか」です。照会・表示や分析だけで使うものは数えません。** 分析は分析基盤（Q-32）で全社 ID を使って結べばよく、そのために MDM へ上げると上げすぎになります
5. **1 つのエンティティを縦に割ります**（§4）。品目なら、全社 ID と共通属性はハブ、販売属性は販売管理、部品表は生産管理に置き、全社 ID で結びます
6. アーキテクチャに当てはめると、**既存の 3 文書と食い違う点が 6 つ**見つかりました（§5.4）。とくに、全テナントで共通の税率・通貨を置く場所がまだありません

---

## 1. 整理の枠組み

### 1.1 縦軸 — データの「層」

| 層 | 何か | 例 | 変わり方 |
|---|---|---|---|
| **リファレンス** | 区分・コードの一覧。他のデータが「どれに当たるか」を指すための値 | 通貨、税区分、品目区分、役職 | ほとんど変わらない。法令や組織の決めごとで変わる |
| **リソース** | 業務の主語・目的語になる実体。1 件ずつ名前と識別子を持つ | 従業員、取引先、品目、倉庫 | 追加・変更がときどき起きる。**名寄せの対象** |
| **関係** | リソースどうしの結びつき。いつからいつまで、が付く | 所属（従業員 × 組織）、取引先の役割、品目 × 倉庫 | 異動・取引開始などで変わる |
| **ビジネスルール** | 業務の計算や判断に使う条件 | 取引条件、価格表、部品表、承認経路 | 業務の見直しで変わる。**アプリの処理と一体** |
| **トランザクション・残高** | 日々増える記録と、その結果としての状態 | 受注、在庫の移動、仕訳 | 毎日増える |

ご依頼の「リファレンス・リソース・ビジネスルール」に、**関係**と**トランザクション・残高**の 2 段を足しました。

- **関係を独立させた理由**: 「従業員がどの組織にいるか」は従業員の属性でも組織の属性でもなく、有効期間を持つ別のデータです。リソースの中に入れると、異動の履歴が持てません（[入門 03](../basics/03-master-rireki.md) §3.2）
- **トランザクションを入れた理由**: D-09 で「MDM にはトランザクションも含む（例: 在庫）」と決まっています。マスタだけの表にすると、在庫の置き場所（Q-40）が表から消えます
- **D-09 の読み方**: D-09 は「ERP と HCM が共有するものが MDM」と定めています。その例の在庫は ERP の中の 3 アプリ（販売・生産・店舗）が共有するものなので、本書は **ERP の中のアプリどうしで共有するもの（品目など）も MDM に含める**と解釈しました。**解釈であり、オーナーに確認していません**

### 1.2 横軸 — データの「主題」

| 主題 | 何の話か | 中心になるリソース |
|---|---|---|
| **自社組織** | 自分たちの会社の中のこと | 会社、組織（部門）、従業員、拠点、倉庫、店舗 |
| **取引先** | 外の会社・人とのこと | 取引先、取引先の拠点（請求先・納入先）、銀行口座 |
| **品目** | 売り買いし、作る物のこと | 品目、ロット |
| **横断** | 上の 3 つのどれにも属さないこと | 通貨、税率、カレンダー、勘定科目、コード対応表 |

**横断の列はこちらで足しました。** 税率や通貨は 3 つの主題すべてから使われ、どれか 1 つに入れると持ち主が分からなくなるためです。

### 1.3 もう 1 つの軸 — 誰の持ち物か（テナント）

GrowthNow は 1 つの製品を多くの会社（テナント）で使う形です。そのため、マスタには「製品が配るもの」と「顧客が持つもの」があります。

| 範囲 | 例 | 誰が更新するか |
|---|---|---|
| **製品（全テナント共通）** | 通貨、国、消費税率、祝日 | 製品の提供元。法令の改定などで、全テナントへ一度に配る |
| **製品が標準を配り、テナントが足す** | 単位、品目区分、勘定科目の体系 | 標準は提供元、追加は顧客 |
| **テナント** | 取引先、品目、従業員、組織 | 顧客 |

**ゴールデンマスタはテナントごとに作ります。** 名寄せはテナントの中だけで行い、テナントをまたいで「同じ取引先だ」と結ぶことはしません（顧客のデータを他社の処理に使わないため。**推奨で、Q-03 / Q-36 に依存**）。

**「製品が標準を配り、テナントが足す」コードは 2 か所に分けて置きます**（推奨）。標準は製品共通の置き場所（§5.4 の食い違い 1。案 a なら `ref`）に置き、テナントが足した分だけをハブに置きます。テナントを作るときに標準をハブへ写すことはしません（写すと、標準の改定を全テナントへ配り直すことになるため）。§3.3 の「置き場所（正本）」の列で「製品共通 + ハブ」と書いたものがこれに当たります。

---

## 2. 汎化したデータモデル

### 2.1 全体の配置

<!-- diagram:a-04 -->

<svg viewBox="0 0 1244 532" role="img" aria-label="汎化したデータモデルの全体配置を ER 風に描いた図。横は自社組織・取引先・品目・横断の 4 列、縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 段。63 のエンティティのうち 57 件を 35 の箱にまとめ、参照の向きを矢印で示した（鳥の足が多の側）。会社と取引先はどちらも法人を指す（推奨案 N2）。組織・拠点は会社を、所属は従業員と組織を、組織×原価センタは組織と原価センタを、担当者は取引先を、取引口座は会社と取引先を、取引条件は取引口座を指す。品目×拠点は品目と拠点を、換算・在庫ルールは品目を、在庫の移動は品目×拠点を、引当は在庫を指す。伝票の連結は各アプリの伝票と在庫を結ぶ。ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段は多くが個別アプリに残る。" style="width:100%;height:auto;min-width:min(100%,1020px);max-width:1244px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">全社 ID を持つリソース（上）を、関係・ルール・伝票（下）が指す。ゴールデンマスタはリソースと関係の段に集まる</text>
  <rect x="119" y="38" width="366" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="302.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">自社組織</text>
  <rect x="491" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="612.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">取引先</text>
  <rect x="739" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="860.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">品目</text>
  <rect x="987" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="1108.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">横断</text>
  <rect x="14" y="74" width="1218" height="52" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="104.0" font-size="11" font-weight="700" fill="var(--text)">リファレンス</text>
  <rect x="14" y="132" width="1218" height="124" rx="8" fill="none" stroke="var(--border)"/>
  <text x="22" y="198.0" font-size="11" font-weight="700" fill="var(--text)">リソース</text>
  <rect x="14" y="262" width="1218" height="62" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="297.0" font-size="11" font-weight="700" fill="var(--text)">関係</text>
  <rect x="14" y="330" width="1218" height="62" rx="8" fill="none" stroke="var(--border)"/>
  <text x="22" y="358.0" font-size="10.5" font-weight="700" fill="var(--text)">ビジネス</text><text x="22" y="372.0" font-size="10.5" font-weight="700" fill="var(--text)">ルール</text>
  <rect x="14" y="398" width="1218" height="62" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="426.0" font-size="10.5" font-weight="700" fill="var(--text)">トランザク</text><text x="22" y="440.0" font-size="10.5" font-weight="700" fill="var(--text)">ション・残高</text>
  <line x1="480" y1="70" x2="480" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <line x1="728" y1="70" x2="728" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <line x1="976" y1="70" x2="976" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <path d="M348,163 L370,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M496,163 L474,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M224,163 L246,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="233.0" y1="163.0" x2="224.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="233.0" y1="163.0" x2="224.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="233.0" y1="163.0" x2="224.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M290,206 L290,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="290.0" y1="197.0" x2="295.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="290.0" y1="197.0" x2="290.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="290.0" y1="197.0" x2="285.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M174,274 L174,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="174.0" y1="265.0" x2="179.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="174.0" y1="265.0" x2="174.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="174.0" y1="265.0" x2="169.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M124,300 L108,300 L108,172 L122,172" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="115.0" y1="300.0" x2="124.0" y2="295.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="300.0" x2="124.0" y2="300.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="300.0" x2="124.0" y2="305.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M546,274 L546,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="546.0" y1="265.0" x2="551.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="546.0" y1="265.0" x2="546.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="546.0" y1="265.0" x2="541.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M496,300 L484,300 L484,194 L330,194 L330,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="487.0" y1="300.0" x2="496.0" y2="295.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="487.0" y1="300.0" x2="496.0" y2="300.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="487.0" y1="300.0" x2="496.0" y2="305.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M620,163 L598,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="611.0" y1="163.0" x2="620.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="163.0" x2="620.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="163.0" x2="620.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M620,225 L574,225 L574,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="611.0" y1="225.0" x2="620.0" y2="220.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="225.0" x2="620.0" y2="225.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="225.0" x2="620.0" y2="230.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M546,342 L546,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M670,342 L670,296 L598,296" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="670.0" y1="333.0" x2="675.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="670.0" y1="333.0" x2="670.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="670.0" y1="333.0" x2="665.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M596,420 L608,420 L608,306 L598,306" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="605.0" y1="420.0" x2="596.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="605.0" y1="420.0" x2="596.0" y2="420.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="605.0" y1="420.0" x2="596.0" y2="415.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M794,144 L794,122" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="794.0" y1="135.0" x2="799.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="135.0" x2="794.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="135.0" x2="789.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M868,163 L846,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="859.0" y1="163.0" x2="868.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="163.0" x2="868.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="163.0" x2="868.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M794,274 L794,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="794.0" y1="265.0" x2="799.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="265.0" x2="794.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="265.0" x2="789.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M760,274 L760,254 L320,254 L320,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="760.0" y1="265.0" x2="765.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="760.0" y1="265.0" x2="760.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="760.0" y1="265.0" x2="755.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M900,274 L900,228 L832,228 L832,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="900.0" y1="265.0" x2="905.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="900.0" y1="265.0" x2="900.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="900.0" y1="265.0" x2="895.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M744,361 L732,361 L732,172 L742,172" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="735.0" y1="361.0" x2="744.0" y2="356.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="735.0" y1="361.0" x2="744.0" y2="361.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="735.0" y1="361.0" x2="744.0" y2="366.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M422,274 L422,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="422.0" y1="265.0" x2="427.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="422.0" y1="265.0" x2="422.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="422.0" y1="265.0" x2="417.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M372,293 L236,293 L236,178 L226,178" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="363.0" y1="293.0" x2="372.0" y2="288.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="363.0" y1="293.0" x2="372.0" y2="293.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="363.0" y1="293.0" x2="372.0" y2="298.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M844,420 L856,420 L856,300 L846,300" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="853.0" y1="420.0" x2="844.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="853.0" y1="420.0" x2="844.0" y2="420.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="853.0" y1="420.0" x2="844.0" y2="415.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M868,438 L846,438" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="859.0" y1="438.0" x2="868.0" y2="433.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="438.0" x2="868.0" y2="438.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="438.0" x2="868.0" y2="443.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M1042,448 L1042,456 L560,456 L560,450" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="1042.0" y1="457.0" x2="1037.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1042.0" y1="457.0" x2="1042.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1042.0" y1="457.0" x2="1047.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M800,456 L800,450" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M1166,342 L1166,122" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="1166.0" y1="333.0" x2="1171.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1166.0" y1="333.0" x2="1166.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1166.0" y1="333.0" x2="1161.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M1216,429 L1228,429 L1228,101 L1218,101" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="434.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="429.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="424.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M150,144 C150,122 198,122 198,142" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><text x="174" y="118" text-anchor="middle" font-size="8.8" fill="var(--muted)">親子 O12</text>
  <path d="M506,182 C506,204 530,204 530,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><text x="518" y="214" text-anchor="middle" font-size="8.8" fill="var(--muted)">P8</text>
  <rect x="248" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="298.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">役職・組織種別</text><text x="298.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">O1・O2</text>
  <rect x="372" y="82" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="422.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">雇用区分</text><text x="422.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">O3（HCM）</text>
  <rect x="496" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="546.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先区分・締め</text><text x="546.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">P1・P2</text>
  <rect x="744" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="794.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目区分・分類</text><text x="794.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">I1・I2</text>
  <rect x="992" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1042.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">通貨・税・単位・暦</text><text x="1042.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">X1〜X5</text>
  <rect x="1116" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1166.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">勘定科目</text><text x="1166.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">X6</text>
  <rect x="124" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">組織</text><text x="174.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">O6</text>
  <rect x="248" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="298.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">会社</text><text x="298.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">O4</text>
  <rect x="372" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="5 3"/><text x="422.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">法人</text><text x="422.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">共通の台帳（N2）</text>
  <rect x="496" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先</text><text x="546.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">P3</text>
  <rect x="620" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="670.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先の拠点・口座</text><text x="670.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">P4・P5</text>
  <rect x="744" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目</text><text x="794.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">I3</text>
  <rect x="868" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="918.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">ロット・シリアル</text><text x="918.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">I4</text>
  <rect x="124" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">従業員</text><text x="174.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O7</text>
  <rect x="248" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="298.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">拠点・倉庫・店舗</text><text x="298.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O5・O8・O9</text>
  <rect x="372" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="422.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">原価センタ</text><text x="422.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O10</text>
  <rect x="620" y="206" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="670.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">取引先の担当者</text><text x="670.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">P6</text>
  <rect x="124" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">所属</text><text x="174.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">O13 ×組織×役職</text>
  <rect x="372" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="422.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">組織×原価センタ</text><text x="422.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">O14</text>
  <rect x="496" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引口座・役割</text><text x="546.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">P9 会社×取引先・P7</text>
  <rect x="744" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目×拠点</text><text x="794.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">I5（仮）</text>
  <rect x="868" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="918.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">代替・後継</text><text x="918.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">I6</text>
  <rect x="992" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="1042.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">コード対応表</text><text x="1042.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">X7 全社 ID↔各アプリ</text>
  <rect x="124" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="174.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">承認・人事の規程</text><text x="174.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">O15〜O17 ※</text>
  <rect x="496" y="342" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引条件</text><text x="546.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">P11 付帯</text>
  <rect x="620" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="670.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">与信・価格・単価</text><text x="670.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">P12〜P14</text>
  <rect x="744" y="342" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">換算・在庫ルール</text><text x="794.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">I8・I9 付帯</text>
  <rect x="868" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="918.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">部品表・価格・補充</text><text x="918.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">I10〜I12</text>
  <rect x="992" y="342" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1042.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">採番・端数処理</text><text x="1042.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">X9・X10</text>
  <rect x="1116" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="1166.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">仕訳の決め方</text><text x="1166.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">X11</text>
  <rect x="124" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="174.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">勤怠・給与・評価</text><text x="174.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">O18</text>
  <rect x="496" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="546.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">各アプリの伝票</text><text x="546.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">P15・P16・I15・I16</text>
  <rect x="744" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="794.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">在庫の移動・残高</text><text x="794.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">I13（仮）</text>
  <rect x="868" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="918.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">引当</text><text x="918.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">I14 ※</text>
  <rect x="992" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="1042.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">伝票の連結</text><text x="1042.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">X8</text>
  <rect x="1116" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="1166.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">仕訳・元帳</text><text x="1166.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">X12</text>
  <rect x="20" y="476" width="20" height="14" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="27" y="486.6" font-size="10" font-weight="700" fill="var(--text)"></text>
  <text x="46" y="487" font-size="10.5" fill="var(--text)">ゴールデンマスタ（ハブ）</text>
  <rect x="190" y="476" width="20" height="14" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="197" y="486.6" font-size="10" font-weight="400" fill="var(--text)"></text>
  <text x="216" y="487" font-size="10.5" fill="var(--text)">共通コード</text>
  <rect x="360" y="476" width="20" height="14" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="367" y="486.6" font-size="10" font-weight="700" fill="var(--text)"></text>
  <text x="386" y="487" font-size="10.5" fill="var(--text)">共通トランザクション（仮）</text>
  <rect x="530" y="476" width="20" height="14" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="537" y="486.6" font-size="10" font-weight="400" fill="var(--muted)"></text>
  <text x="556" y="487" font-size="10.5" fill="var(--text)">個別アプリ</text>
  <line x1="700" y1="483" x2="740" y2="483" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="709.0" y1="483.0" x2="700.0" y2="488.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="709.0" y1="483.0" x2="700.0" y2="483.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="709.0" y1="483.0" x2="700.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><text x="748" y="487" font-size="10.5" fill="var(--text)">参照（鳥の足 = 多、矢印の先 = 1）</text>
  <line x1="960" y1="483" x2="994" y2="483" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><text x="1002" y="487" font-size="10.5" fill="var(--text)">個別アプリからの参照（主なもの）</text>
  <text x="20" y="510" font-size="10" fill="var(--muted)">63 件のうち 57 件を 35 箱に汎化（ID は §3.3）。O12・P8 は自己参照の線、O11・P10・I7（個別）は省略、X13 は MDM の外。法人は推奨案で未決（N2）。※ 要判断。個別アプリの多くは全社 ID でハブを指すが、矢印は主なものだけ描いた</text>
</svg>

<!-- /diagram:a-04 -->

**図の読み方**: 63 件のうち 57 件を 35 個の箱にまとめ、推奨案の「法人」を 1 箱足しました（ID は §3.3）。O12（組織の階層）と P8（取引先どうし）は自己参照の線で示し、O11・P10・I7（個別）は省略、X13 は MDM の外です。箱と §3.3 の 63 件は ID で照合しました。矢印は「指す向き」で、矢印の先が参照される側（1）、鳥の足の側が参照する側（多）です。個別アプリのデータの多くは全社 ID でハブを指しますが、線が増えすぎるため主なものだけ描きました。**法人**の箱は §2.3 の推奨案 B で、決まっていません（N2）。

### 2.2 4 列に共通する型

主題が違っても、ゴールデンマスタは同じ型で作れます。

<!-- diagram:a-05 -->

<svg viewBox="0 0 1100 488" role="img" aria-label="ゴールデンマスタの共通の型。品目を例に、hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。名称や税区分などの属性は有効期間つきの版として足していき、版は ID 台帳を指す。版は区分を共通コードのコード値で持つ。関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。コード対応表は各アプリのコードと全社 ID を結ぶ。販売・生産・拡張の各スキーマは、アプリだけが使う属性を持ち、版ではなく ID 台帳を外部キーで指す。ハブには品目 1 件に付く付帯ルール（単位換算・在庫の管理ルール）だけを置き、価格表や部品表は各アプリの専用の表にする。" style="width:100%;height:auto;min-width:min(100%,902px);max-width:1100px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="16" y="44" width="1068" height="262" rx="12" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="30" y="64" font-size="11.5" font-weight="700" fill="var(--accent)">hub スキーマ — ゴールデンマスタ（品目の例）</text>
  <rect x="16" y="326" width="1068" height="146" rx="12" fill="none" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="30" y="346" font-size="11.5" font-weight="700" fill="var(--text)">各アプリのスキーマ — アプリだけが使う属性</text>
  <text x="20" y="28" font-size="12.5" font-weight="700" fill="var(--accent2)">変わらない ID 台帳を中心に置き、変わるもの（版・関係）と区分（共通コード）を外に出す</text>
  <rect x="40" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="140.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">コード対応表</text><text x="140.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">販売の商品コード ↔ 全社 ID</text><text x="140.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">移行期は必須</text>
  <rect x="310" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="410.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">ID 台帳</text><text x="410.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">全社品目 ID・作った日・廃止した日</text><text x="410.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">中身は変えない</text>
  <rect x="602" y="80" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="596" y="86" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="590" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="690.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">版</text><text x="690.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">名称・基準単位・税区分・JAN</text><text x="690.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">有効期間 4/1〜（版を足していく）</text>
  <rect x="860" y="92" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1" filter="url(#shA5)"/><text x="960.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">共通コード</text><text x="960.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">品目区分・単位・税区分</text><text x="960.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">区分の名前が変わっても版は直さない</text>
  <path d="M240,127 H306" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="273" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">対応</text>
  <path d="M590,127 H514" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="552" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">ID を持つ</text>
  <path d="M790,127 H856" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="823" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">コード値</text>
  <rect x="590" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="690.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">関係</text><text x="690.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">ID・ID・種類・有効期間</text><text x="690.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">品目 × 拠点、代替品など</text>
  <rect x="860" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="960.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">別の ID 台帳</text><text x="960.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">拠点・組織・取引先</text><text x="960.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">同じ型で作る</text>
  <path d="M590,241 H490 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M790,241 H856" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <rect x="40" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="140.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">付帯ルール</text><text x="140.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">単位換算・在庫の管理ルール</text><text x="140.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">1 件に付く値だけハブ（§3.2）</text>
  <rect x="40" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="190.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">販売（sales）</text><text x="190.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">販売単位・標準売価・販売の可否</text><text x="190.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <rect x="390" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="540.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">生産（production）</text><text x="540.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">部品表・工順・リードタイム</text><text x="540.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <rect x="760" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="910.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">拡張（ext）</text><text x="910.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">顧客が足した項目</text><text x="910.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <path d="M330,372 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M410,372 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M790,372 V318 H455 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="322" y="296" text-anchor="end" font-size="9.5" fill="var(--muted)">ID 台帳を指す（版は指さない）</text>
</svg>

<!-- /diagram:a-05 -->

| 部品 | 中身 | なぜ分けるか |
|---|---|---|
| **ID 台帳** | 全社 ID と、作った日・廃止した日だけを持つ。**中身は変えない** | 他のテーブルが外部キーで指す先を、変わらないものにするため |
| **版** | 名称・住所・区分などの属性と、有効期間 | 社名変更や組織改編のたびに新しい版を足し、過去の版は残す |
| **関係** | 2 つの ID と、関係の種類と、有効期間 | 所属・役割・品目 × 倉庫を同じ形で持てる |
| **区分への参照** | 共通コード（リファレンス）のコード値 | 区分の名前が変わっても、データ側を直さずに済む |
| **アプリの属性** | 各アプリのスキーマに置き、全社 ID で ID 台帳を指す | アプリ固有の項目を増やしても、ハブを変えずに済む |

**ビジネスルールは汎化しません。** 価格表・部品表・取引条件を「対象・条件・値」のような汎用の表 1 つにまとめる設計もありますが、採りません（§6.3）。

### 2.3 自社組織と取引先を「法人」で揃える

自社の会社も取引先も、どちらも**法人**です。グループ会社どうしの取引では、同じ会社が「自社の会社」でも「取引先」でもあります。

| 案 | 中身 | 判断 |
|---|---|---|
| A 主題ごとに別の台帳 | 自社の会社と取引先を別々に持つ | グループ会社間の取引で、同じ法人を 2 回登録することになる |
| **B 法人だけ共通の台帳にする** | 法人（法人番号・正式名称・所在地）を 1 つの台帳に持ち、自社の会社・取引先はそれを指す | **推奨**。インボイス登録番号の確認も 1 か所で済む |
| C 当事者（人と組織）をすべて 1 つに | 従業員・取引先の担当者も含めて「当事者」に統合する | 採らない。従業員の個人情報と取引先のデータが同じ台帳に混ざり、権限の切り分けが難しくなる |

**B は推奨案で、決まっていません**（§7 の候補 N2）。

---

## 3. 仕分け — ゴールデンマスタか、個別アプリか

### 3.1 4 つの区分

| 区分 | 何か | 正本の置き場所 | 更新のしかた |
|---|---|---|---|
| **ゴールデンマスタ** | 2 つ以上のアプリが同じ値を使い、**同じものだと識別する必要がある**リソースと関係。および、その 1 件ごとに付く値で、アプリ間でずれると結果が食い違うもの（**付帯ルール**。§3.2） | ハブ（`hub` スキーマ） | ハブの API 経由。取引先・品目は申請と承認を通す |
| **共通コード** | 2 つ以上のアプリが使う区分・コードの一覧と、テナントに 1 つずつの設定値（端数処理・採番など）。名寄せは要らない | 製品共通はハブの外（§5.4 の食い違い 1）、テナント設定はハブ | 製品共通は提供元のリリース、テナント設定は管理画面 |
| **共通トランザクション** | **2 つ以上のアプリが書く**取引・残高 | ハブ（**仮置き。Q-40**） | 各アプリがハブの API で記録する |
| **個別アプリ** | 1 つのアプリの業務処理と一体のもの | そのアプリのスキーマ | そのアプリだけが更新する。**移行後は全社 ID を必ず持つ**（移行期の既存アプリはコード対応表 X7 で結ぶ。§6.2） |

### 3.2 判定のしかた

<!-- diagram:a-06 -->

<svg viewBox="0 0 1010 478" role="img" aria-label="ゴールデンマスタか個別アプリかの判定の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ（照会だけ・分析だけ・アプリごとに別の値は数えない）。使う場合、日々増える記録なら、2 つ以上のアプリが書くときは共通トランザクション、書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、名寄せが要るか、ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。必要がなく、法令や標準で決まるなら製品共通の共通コード、決まらないならテナント設定の共通コード。属性ごとに同じ問いを当てる。" style="width:100%;height:auto;min-width:min(100%,828px);max-width:1010px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="28" font-size="12.5" font-weight="700" fill="var(--accent2)">最初の問いで「照会だけ・分析だけ」と「アプリごとに別の値」は数えない。数えると、ほとんどのデータがハブに上がる</text>
  <rect x="30" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="120" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">2 つ以上のアプリが</text><text x="120" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">処理中に同じ値を使うか</text>
  <rect x="280" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="370" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">日々増える記録か</text><text x="370" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">受注・在庫の移動など</text>
  <rect x="530" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="620" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">名寄せが要るか</text><text x="620" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">またはその 1 件に付く値か</text>
  <rect x="780" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="870" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">法令や標準で</text><text x="870" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">決まるか</text>
  <rect x="280" y="196" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="370" y="226" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">2 つ以上のアプリが</text><text x="370" y="246" text-anchor="middle" font-size="9.5" fill="var(--muted)">書くか（増減させるか）</text>
  <path d="M210,95 H276" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="222" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M460,95 H526" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="472" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M710,95 H776" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="722" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M370,130 V192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="378" y="166" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <rect x="30" y="340" width="180" height="66" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="120" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">個別アプリ</text><text x="120" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">そのアプリのスキーマ（全社 ID は持つ）</text>
  <rect x="280" y="340" width="180" height="66" rx="10" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="370" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="370" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ（仮。Q-40）例: 在庫</text>
  <rect x="530" y="340" width="180" height="66" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="620" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ゴールデンマスタ</text><text x="620" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ。申請と承認で更新</text>
  <rect x="780" y="196" width="180" height="66" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="870" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通コード（製品共通）</text><text x="870" y="243" text-anchor="middle" font-size="9.5" fill="var(--muted)">提供元が全テナントへ配る</text>
  <rect x="780" y="340" width="180" height="66" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="870" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通コード（テナント設定）</text><text x="870" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ。顧客が管理画面で設定</text>
  <path d="M90,130 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="98" y="240" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M280,231 H160 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="266" y="224" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <text x="168" y="300" font-size="9" fill="var(--muted)">ハブには伝票の連結だけ</text>
  <path d="M370,266 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="378" y="306" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M620,130 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="628" y="240" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M870,130 V192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="878" y="166" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M960,95 H988 V373 H964" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="992" y="240" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <rect x="20" y="424" width="970" height="38" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="447" font-size="10.5" fill="var(--text)">1 つのエンティティを丸ごと仕分けるのではない。<tspan font-weight="700">属性ごとに同じ問いを当てる</tspan>（品目なら、税区分はゴールデン・部品表は個別。§4）</text>
</svg>

<!-- /diagram:a-06 -->

| 問い | なぜこの問いか |
|---|---|
| **2 つ以上のアプリが、業務の処理中に同じ値を使うか** | 1 つのアプリしか使わないなら、ハブに置く理由が無い。**照会・表示だけ、分析だけで使うものは数えない**（照会は持ち主のアプリの API で読めばよく、分析は分析基盤で全社 ID を使って結べる）。**アプリごとに別の値を持つものも数えない** |
| 日々増える記録か | マスタとトランザクションで、置き方も更新の頻度も違う |
| 2 つ以上のアプリが書くか | 在庫のように複数のアプリが増減させるものは、どれか 1 つの中に置けない（D-09） |
| 同じものだと識別する必要があるか。またはその 1 件ごとに付く値か | 取引先・品目・従業員は、アプリごとにコードが違っても「同じ相手」と分かる必要がある。品目の単位換算のように**ゴールデンマスタの 1 件に付く値**も、同じ値で計算しないと食い違うので一緒に置く。区分のコード表やテナントに 1 つの設定値は、分かれば足りる |
| 法令や標準で決まるか | 決まるなら製品が全テナントへ配る。決まらないなら顧客の設定 |

**2 つ以上のアプリが関わるのに、個別にしたもの（7 件）**

| # | エンティティ | 関わるアプリ | 個別にした理由 |
|---|---|---|---|
| O15 | 承認経路 | 全アプリ | **要判断**。共通の承認の仕組みを作るかで変わる（§7.2 の N3） |
| P6 | 取引先の担当者 | 販売・購買 | 営業の窓口と購買の窓口は別の人で、**同じ値を使わない** |
| P12 | 与信限度 | 販売（会計は照会） | 決めて判定に使うのは販売だけ。会計は**照会するだけ**なので販売の API で読む |
| P14 | 仕入・外注の単価と条件 | 購買・生産 | 購買が対象なら購買が持ち、生産は照会するだけ。対象外なら生産だけが使う（**Q-31 次第**） |
| I7 | 取引先の品番 | 販売・購買 | 得意先品番は販売、仕入先品番は購買が持ち、**値が別** |
| I10 | 販売価格・価格表 | 販売・店舗 | 販売の価格表と店舗の売価は**別の値**（§4.1） |
| I12 | 生産・補充の条件 | 生産・店舗 | 生産の条件（リードタイム・ロット）と店舗の補充の条件は**別の値** |

**ルールの段で、ゴールデンにしたもの（3 件）**

| # | エンティティ | 付く先 | ゴールデンにした理由 |
|---|---|---|---|
| P11 | 取引条件 | 取引口座（P9） | 販売の請求と会計の債権で締め日・支払日がずれると、入金の予定が合わなくなる（**推奨。§7.2 の N4**） |
| I8 | 単位換算 | 品目（I3） | 販売で 1 箱と数えたものを在庫で何個と数えるかがずれると、在庫が合わなくなる |
| I9 | 在庫の管理ルール | 品目（I3） | 在庫を共通に置く場合（仮）、ロット・期限の扱いは在庫と一体 |

**同じルールの段でも、X9 採番の規則と X10 税の端数処理は共通コード（テナント設定）にしました。** 1 件ごとに付く値ではなく、テナントに 1 つの設定だからです。

### 3.3 どこで何を管理するか — エンティティ一覧（63 件）

**「ハブ」と「ゴールデンマスタ」は別の軸です。**

- **ハブは置き場所です。** `hub` スキーマと、それを持つハブサービスのことで、全アプリが共有する 1 か所です（[インフラ構成](03-infrastructure.md) §4.1）
- **ゴールデンマスタは、ハブに入れるものの 1 種類です。** 取引先・品目・従業員のように、アプリごとにコードが違っても「同じもの」と分かる必要があるデータを、名寄せして 1 件にしたものです
- **ハブにはほかに 2 種類が入ります。** 共通コード（テナント設定）と、共通トランザクション（在庫のように 2 つ以上のアプリが書く記録）です

下の表の列で言うと、**「置き場所」が「どこで」、「区分」が「何として」**です。まず置き場所ごとに見てください。

<!-- diagram:a-15 -->

<svg viewBox="0 0 1360 600" role="img" aria-label="どこで何を管理するか。置き場所は 4 つ。製品共通には法令・標準で決まるコード（通貨・国・税率・祝日）と、標準を配って顧客が足すコードの標準部分。ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件（自社組織・取引先・品目・コード対応表）、共通コード（テナント設定）、共通トランザクション（在庫の移動と残高・伝票の連結など）が入る。各アプリのスキーマには個別の 21 件（販売・購買・生産・店舗・HCM・会計）。ハブの外は認証基盤の利用者・権限。各アプリはハブの API で書き、ハブの値は読み取り専用で読む。" style="width:100%;height:auto;min-width:min(100%,1115px);max-width:1360px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA150" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA151" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA15" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">ハブは「置き場所」、ゴールデンマスタは「ハブに入れるものの 1 種類」。ハブにはほかに共通コードと共通トランザクションが入る</text>
  <rect x="20" y="36" width="210" height="516" rx="6.3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="32" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">製品共通</text>
  <text x="32" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">全テナント共通。当社が配る</text>
  <rect x="250" y="36" width="470" height="516" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="262" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--info)">ハブ（hub スキーマ・ハブサービス）</text>
  <text x="262" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">全アプリが共有する 1 か所</text>
  <rect x="840" y="36" width="360" height="516" rx="10.8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="852" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">各アプリのスキーマ（個別）</text>
  <text x="852" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">そのアプリだけが書く</text>
  <rect x="1220" y="36" width="120" height="516" rx="3.6" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1230" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">ハブの外</text>
  <rect x="32" y="88" width="186" height="120" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="125" y="123.2" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">法令・標準で決まる</text><text x="125" y="137.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">通貨 X1</text><text x="125" y="151.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">国・地域 X2</text><text x="125" y="166.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">税区分・税率 X4</text><text x="125" y="180.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">祝日 X5</text>
  <rect x="32" y="226" width="186" height="160" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="125" y="266.9" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">標準を配り、顧客が足す</text><text x="125" y="281.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">組織の種別 O2</text><text x="125" y="295.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先の区分 P1</text><text x="125" y="309.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">締め・支払の区分 P2</text><text x="125" y="324.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目区分 I1</text><text x="125" y="338.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">単位 X3</text><text x="125" y="352.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">勘定科目 X6</text>
  <text x="32" y="411.4" text-anchor="start" font-size="9.5" fill="var(--muted)">置き場所は未決（N1）</text>
  <text x="32" y="427.4" text-anchor="start" font-size="9.5" fill="var(--muted)">tenant_id を持たない</text>
  <rect x="262" y="84" width="446" height="278" rx="8.34" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="274" y="101.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">ゴールデンマスタ（23 件）— 名寄せして 1 件にする</text>
  <rect x="274" y="112" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="377" y="138.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">自社組織</text><text x="377" y="152.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">会社 O4・事業所 O5</text><text x="377" y="166.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">組織 O6・階層 O12</text><text x="377" y="180.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">従業員 O7・所属 O13</text><text x="377" y="195.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">倉庫 O8・店舗 O9</text><text x="377" y="209.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">原価センタ O10・O14</text>
  <rect x="492" y="112" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="595" y="138.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">取引先</text><text x="595" y="152.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先 P3・拠点 P4</text><text x="595" y="166.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">銀行口座 P5</text><text x="595" y="180.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">役割 P7・関係 P8</text><text x="595" y="195.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引口座 P9</text><text x="595" y="209.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引条件 P11（付帯）</text>
  <rect x="274" y="236" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="377" y="262.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">品目</text><text x="377" y="276.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目 I3</text><text x="377" y="290.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目 × 拠点 I5</text><text x="377" y="304.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">代替品・後継品 I6</text><text x="377" y="319.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">単位換算 I8（付帯）</text><text x="377" y="333.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の管理ルール I9（付帯）</text>
  <rect x="492" y="236" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="595" y="283.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">横断</text><text x="595" y="297.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">コード対応表 X7</text><text x="595" y="312.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">（各アプリのコード ↔ 全社 ID）</text>
  <rect x="262" y="374" width="446" height="76" rx="7.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="485" y="401.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通コード（テナント設定）</text><text x="485" y="415.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">役職 O1・品目分類 I2・採番 X9・端数処理 X10・稼働日 X5</text><text x="485" y="430.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">製品標準に顧客が足した分（O2・P1・P2・I1・X3・X6）</text>
  <rect x="262" y="462" width="446" height="76" rx="7.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA15)"/><text x="485" y="489.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通トランザクション — 2 つ以上のアプリが書く</text><text x="485" y="503.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の移動と残高 I13・伝票の連結 X8</text><text x="485" y="518.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">ロット・シリアル I4（仮）・引当 I14（未定）</text>
  <rect x="852" y="88" width="336" height="112" rx="11.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="119.2" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">販売・購買</text><text x="1020" y="133.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">担当者 P6・担当営業 P10・与信 P12</text><text x="1020" y="147.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">価格・値引 P13・価格表 I10</text><text x="1020" y="162.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先品番 I7・仕入単価 P14（生産も）</text><text x="1020" y="176.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">受注・出荷・請求 P15・発注・受入 P16</text>
  <rect x="852" y="210" width="336" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="236.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">生産</text><text x="1020" y="250.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">設備・作業区 O11・部品表・工順 I11</text><text x="1020" y="265.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">補充の条件 I12（店舗も）・製造指図・実績 I15</text>
  <rect x="852" y="294" width="336" height="56" rx="5.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="318.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">店舗</text><text x="1020" y="332.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">POS の売上 I16・店舗の売価（I10）</text>
  <rect x="852" y="360" width="336" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="386.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">HCM</text><text x="1020" y="400.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">雇用区分 O3・勤務体系 O16</text><text x="1020" y="415.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">給与・評価の規程 O17・勤怠・給与の記録 O18</text>
  <rect x="852" y="444" width="336" height="56" rx="5.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="468.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">会計</text><text x="1020" y="482.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">仕訳の決め方 X11・仕訳・元帳 X12（Q-39）</text>
  <text x="852" y="520.4" text-anchor="start" font-size="9.5" fill="var(--muted)">承認経路 O15 は各アプリが持つ（要判断）</text>
  <rect x="1230" y="88" width="100" height="70" rx="7" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1280" y="119.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">認証基盤</text><text x="1280" y="133.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">利用者・権限 X13</text>
  <text x="726" y="158.9" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">書く: ハブの API</text>
  <text x="726" y="173.9" text-anchor="start" font-size="9.5" fill="var(--warn)">取引先・品目は</text>
  <text x="726" y="188.9" text-anchor="start" font-size="9.5" fill="var(--warn)">申請 → 承認</text>
  <text x="722" y="43.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--muted)">読む: 読み取り専用</text>
  <text x="20" y="578.6" text-anchor="start" font-size="10" fill="var(--muted)">青 = ゴールデンマスタ（アプリごとにコードが違っても同じものと分かる必要がある）　白 = 共通コード（区分の一覧と設定値。名寄せは要らない）　橙 = 共通トランザクション　灰 = 個別（1 つのアプリだけ）</text>
  <path d="M852,140 L780,140 L780,97 L694,97" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA151)"/>
  <path d="M682,51 L852,51" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arA150)"/>
  <path d="M218,376 L240,376 L240,412 L262,412" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA150)"/>
</svg>

<!-- /diagram:a-15 -->

| 置き場所 | 入るもの（区分） | 件数 | 誰が・どう書くか | 誰が読むか |
|---|---|---|---|---|
| 製品共通 | 共通コード（法令・標準で決まる） | 3 件（X1・X2・X4）と X5 の祝日 | 当社がリリースで配る | 全アプリ |
| 製品共通 + ハブ | 共通コード（標準を配り、顧客が足す） | 6 件（O2・P1・P2・I1・X3・X6） | 標準は当社。足した分は顧客が管理画面で | 全アプリ |
| **ハブ** | **ゴールデンマスタ** | **23 件** | マスタ管理・人事・経理などが**ハブの API で**。取引先・品目は申請 → 承認 | 全アプリ（読み取り専用） |
| **ハブ** | 共通コード（テナント設定） | 4 件（O1・I2・X9・X10）と X5 の稼働日 | 顧客が管理画面で | 全アプリ |
| **ハブ** | 共通トランザクション | 3 件（I13・X8・I4 は仮）。I14 は置き場所が未定 | 各アプリがハブの API で記録する | 販売・生産・店舗 |
| 各アプリ | 個別 | 21 件 | そのアプリだけ | そのアプリ。他のアプリは API・イベントで受け取る |
| ハブの外 | MDM の外 | 1 件（X13） | 管理者が認証基盤で | 全アプリ |

**見分け方の目安:**
「2 つ以上のアプリが同じ値を使う」だけならハブに置く候補です。そのうち「同じものだと突き合わせる必要がある」のがゴールデンマスタ、「区分の一覧や設定値で、分かれば足りる」のが共通コードです（判定の手順は §3.2）。

「使うアプリ」は To-Be の想定です。購買・在庫が対象か（Q-31）、会計が GrowthNow の中にあるか（Q-39）は決まっていません。
各表は、置き場所 → 区分の順に読めるよう列を並べています。

#### 自社組織（18 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  O1 | 役職・職位・等級 | ハブ | 共通コード | リファレンス | 人事 | HCM、全アプリ（承認） | 有効期間 | テナント  |
|  O2 | 組織の種別（本部・部・課） | 製品共通 + ハブ | 共通コード | リファレンス | 人事 | 全アプリ | — | 製品標準 + テナント  |
|  O3 | 雇用区分・勤務形態 | HCM | 個別 | リファレンス | 人事 | HCM | 有効期間 | テナント  |
|  O4 | 会社（自社の法人） | ハブ | ゴールデン | リソース | 経営企画・経理 | 全アプリ | 有効期間 | テナント  |
|  O5 | 事業所・拠点 | ハブ | ゴールデン | リソース | 総務 | 全アプリ | 有効期間 | テナント  |
|  O6 | 組織（部門） | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O7 | 従業員 | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 | テナント  |
|  O8 | 倉庫・保管場所 | ハブ | ゴールデン | リソース | 物流・各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  O9 | 店舗 | ハブ（運営の属性は店舗管理） | ゴールデン | リソース | 店舗運営 | 店舗・販売 | 有効期間 | テナント  |
|  O10 | 原価センタ | ハブ | ゴールデン | リソース | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O11 | 設備・作業区 | 生産 | 個別 | リソース | 生産技術 | 生産 | 有効期間 | テナント  |
|  O12 | 組織の階層 | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O13 | 所属（従業員 × 組織 × 役職） | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O14 | 組織 × 原価センタ | ハブ | ゴールデン | 関係 | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O15 | 承認経路 | 各アプリ | 個別（**要判断**） | ルール | 各部門 | 全アプリ | 有効期間 | テナント  |
|  O16 | 勤務体系・就業規則 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O17 | 給与・評価の規程 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O18 | 勤怠・給与・評価の記録 | HCM | 個別 | トランザクション | — | HCM（人件費の仕訳は会計へ） | — | テナント  |

#### 取引先（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  P1 | 取引先の区分・業種 | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 販売・購買 | — | 製品標準 + テナント  |
|  P2 | 締め・支払の区分（月末締め翌月末払いなど） | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 販売・購買・会計 | — | 製品標準 + テナント  |
|  P3 | 取引先（法人・個人事業主） | ハブ | ゴールデン | リソース | 営業・購買が申請 → マスタ管理が承認 | 販売・購買・生産・会計 | 有効期間 | テナント  |
|  P4 | 取引先の拠点（請求先・納入先・支払先） | ハブ | ゴールデン | リソース | 同上 | 販売・購買・会計 | 有効期間 | テナント  |
|  P5 | 取引先の銀行口座 | ハブ | ゴールデン | リソース | 経理 | 会計・購買・販売（入金の消込） | 有効期間 | テナント  |
|  P6 | 取引先の担当者 | 販売・購買 | 個別 | リソース | 営業・購買 | 販売・購買 | — | テナント  |
|  P7 | 取引先の役割（得意先・仕入先・外注先など） | ハブ | ゴールデン | 関係 | P3 と同じ | 全アプリ | 有効期間 | テナント  |
|  P8 | 取引先どうしの関係（請求先・親会社） | ハブ | ゴールデン | 関係 | P3 と同じ | 販売・購買・会計 | 有効期間 | テナント  |
|  P9 | 自社の会社 × 取引先（取引口座） | ハブ | ゴールデン | 関係 | 営業・購買 + 経理 | 販売・購買・会計 | 有効期間 | テナント  |
|  P10 | 得意先 × 担当営業 | 販売 | 個別 | 関係 | 営業 | 販売 | 有効期間 | テナント  |
|  P11 | 取引条件（締め・支払・支払方法） | ハブ | ゴールデン（付帯。取引口座に付く。**推奨。N4**） | ルール | 営業・購買が決め、経理が承認 | 販売・購買・会計 | 有効期間 | テナント  |
|  P12 | 与信限度 | 販売 | 個別 | ルール | 営業・経理 | 販売（会計は読むだけ） | 有効期間 | テナント  |
|  P13 | 得意先別の価格・値引 | 販売 | 個別 | ルール | 営業 | 販売 | 有効期間 | テナント  |
|  P14 | 仕入・外注の単価と条件 | 購買（Q-31）・生産 | 個別 | ルール | 購買 | 購買・生産 | 有効期間 | テナント  |
|  P15 | 受注・出荷・請求 | 販売 | 個別 | トランザクション | — | 販売（ハブには伝票の連結だけ） | — | テナント  |
|  P16 | 発注・受入 | 購買（Q-31） | 個別 | トランザクション | — | 購買 | — | テナント  |

#### 品目（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  I1 | 品目区分（製品・部品・原材料・商品・サービス） | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 全アプリ | — | 製品標準 + テナント  |
|  I2 | 品目分類（カテゴリの階層） | ハブ | 共通コード | リファレンス | マスタ管理 | 販売・店舗・生産 | 有効期間 | テナント  |
|  I3 | 品目（全社品目 ID・名称・基準単位・税区分・JAN） | ハブ | ゴールデン | リソース | マスタ管理が採番 | 全アプリ | 有効期間 | テナント  |
|  I4 | ロット・シリアル | ハブ（**仮**） | 共通トランザクション（受入・製造のたびに増え、在庫の移動と同じ記録に付くため） | リソース | 受入・製造 | 販売・生産・店舗 | — | テナント  |
|  I5 | 品目 × 拠点（扱うか・在庫を管理するか） | ハブ | ゴールデン（**仮**） | 関係 | 各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I6 | 代替品・後継品 | ハブ | ゴールデン | 関係 | 営業・生産 | 販売・生産 | 有効期間 | テナント  |
|  I7 | 取引先の品番（得意先品番・仕入先品番） | 販売・購買 | 個別 | 関係 | 営業・購買 | 販売・購買 | 有効期間 | テナント  |
|  I8 | 単位換算（1 箱 = 12 個） | ハブ | ゴールデン（付帯） | ルール | マスタ管理 | 全アプリ | 有効期間 | テナント  |
|  I9 | 在庫の管理ルール（ロット管理・期限管理・引当の順） | ハブ | ゴールデン（付帯。**仮**） | ルール | 物流 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I10 | 販売価格・価格表 | 販売（店舗の売価は店舗管理） | 個別 | ルール | 営業 | 販売・店舗 | 有効期間 | テナント  |
|  I11 | 部品表・工順 | 生産 | 個別 | ルール | 設計・生産技術 | 生産 | 版 + 有効期間 | テナント  |
|  I12 | 生産・補充の条件（リードタイム・ロット・安全在庫・内外製） | 生産・店舗 | 個別 | ルール | 生産管理・店舗 | 生産・店舗 | 有効期間 | テナント  |
|  I13 | 在庫の移動と残高 | ハブ | 共通トランザクション（**仮。Q-40**） | トランザクション | — | 販売・生産・店舗 | 追記のみ | テナント  |
|  I14 | 引当 | 未定 | 共通トランザクション（**要判断**） | トランザクション | — | 販売・生産・店舗 | — | テナント  |
|  I15 | 製造指図・実績 | 生産 | 個別 | トランザクション | — | 生産（原価は会計へ） | — | テナント  |
|  I16 | POS の売上 | 店舗 | 個別 | トランザクション | — | 店舗 | — | テナント  |

#### 横断（13 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  X1 | 通貨 | 製品共通の置き場所（§5.4） | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X2 | 国・地域 | 製品共通の置き場所 | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X3 | 単位（個・kg・箱） | 製品共通 + ハブ | 共通コード | リファレンス | 製品が標準、顧客が追加 | 全アプリ | — | 製品標準 + テナント  |
|  X4 | 税区分・税率 | 製品共通の置き場所 | 共通コード | リファレンス | 製品（法令） | 販売・購買・店舗・会計 | **有効期間が必須** | 製品  |
|  X5 | カレンダー（祝日・稼働日） | 祝日は製品共通、稼働日はハブ | 共通コード | リファレンス | 祝日は製品、稼働日は各拠点 | 全アプリ | 年ごと | 製品 + テナント  |
|  X6 | 勘定科目 | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 会計・仕訳ゲートウェイ・経費 | 有効期間 | 製品標準 + テナント  |
|  X7 | コード対応表（各アプリのコード ↔ 全社 ID） | ハブ | ゴールデン | 関係 | マスタ管理 | 全アプリ（**移行期は必須**） | 有効期間 | テナント  |
|  X8 | 伝票の連結（元の伝票 ↔ 先の伝票） | ハブ | 共通トランザクション | トランザクション | — | 全アプリ | 追記のみ | テナント  |
|  X9 | 採番の規則 | ハブ | 共通コード（テナント設定） | ルール | マスタ管理 | 全アプリ | — | テナント  |
|  X10 | 税の端数処理 | ハブ | 共通コード | ルール | 経理 | 販売・購買・店舗・会計 | 有効期間 | テナント  |
|  X11 | 仕訳の決め方（どの取引をどの科目へ） | 会計・仕訳ゲートウェイ | 個別 | ルール | 経理 | 会計 | 有効期間 | テナント  |
|  X12 | 仕訳・元帳 | 会計（Q-39） | 個別 | トランザクション | — | 会計 | 追記のみ | テナント  |
|  X13 | 利用者・権限 | 認証基盤 | **MDM の外**（横断帯 A 認証・認可） | — | 管理者 | 全アプリ | — | テナント  |

### 3.4 集計

| 区分 | 自社組織 | 取引先 | 品目 | 横断 | 計 |
|---|---|---|---|---|---|
| ゴールデンマスタ | 10 | 7 | 5 | 1 | **23** |
| 共通コード | 2 | 2 | 2 | 8 | **14** |
| 共通トランザクション | 0 | 0 | 3 | 1 | **4** |
| 個別アプリ | 6 | 7 | 6 | 2 | **21** |
| MDM の外 | 0 | 0 | 0 | 1 | **1** |
| 計 | 18 | 16 | 16 | 13 | **63** |

| 層 | ゴールデン | 共通コード | 共通トランザクション | 個別 | MDM の外 |
|---|---|---|---|---|---|
| リファレンス | 0 | 12 | 0 | 1 | 0 |
| リソース | 11 | 0 | 1 | 2 | 0 |
| 関係 | 9 | 0 | 0 | 2 | 0 |
| ビジネスルール | 3 | 2 | 0 | 10 | 0 |
| トランザクション・残高 | 0 | 0 | 3 | 6 | 0 |
| （層なし） | 0 | 0 | 0 | 0 | 1 |

**ゴールデンマスタはリソースと関係に集まり、ルールは 15 件中 10 件が個別です。** ルールのうちゴールデンにしたのは、取引条件（P11）・単位換算（I8）・在庫の管理ルール（I9）の 3 件です。いずれもゴールデンマスタの 1 件（取引口座・品目）に付く値で、2 つ以上のアプリが同じ値で計算しないと結果が食い違います（§3.2）。

---

## 4. 1 つのエンティティを縦に割る

**「品目マスタはどこに置くか」では粗すぎます。** 1 つのエンティティの属性を、決める人と使うアプリで割り振ります（[システム構成](02-system.md) §1 の「項目単位で割り当てる」を具体化したもの）。

### 4.1 品目

| 属性 | 置き場所 | 決める | 理由 |
|---|---|---|---|
| 全社品目 ID、正式名称、基準単位、品目区分、税区分、JAN | **ハブ** | マスタ管理 | 全アプリが同じ値で使う。税区分がずれると請求と仕入で税額が食い違う |
| 単位換算、在庫の管理ルール、品目 × 拠点 | **ハブ** | マスタ管理・物流 | 在庫をハブに置く場合（仮）、在庫の数え方と一体 |
| 販売単位、標準売価、販売の可否 | 販売（`sales`） | 営業 | 販売の処理だけが使う |
| 部品表、工順、リードタイム、ロットサイズ、内外製の区分 | 生産（`production`） | 設計・生産技術・生産管理 | 所要量計算と一体 |
| 売場、棚、店舗での売価 | 店舗 | 店舗運営 | 店舗の運営だけが使う |
| 顧客が足した項目 | 拡張（`ext`） | 顧客 | 本体のテーブルに列を足さない（[システム構成](02-system.md) §6） |

### 4.2 取引先

| 属性 | 置き場所 | 決める |
|---|---|---|
| 全社取引先 ID、法人番号、正式名称、所在地、インボイスの登録番号 | **ハブ** | 営業・購買が申請 → マスタ管理が承認 |
| 役割（得意先・仕入先・外注先）、請求先・納入先・支払先、取引口座、取引条件、銀行口座 | **ハブ** | 営業・購買・経理 |
| 与信限度、得意先別の価格、担当営業、担当者 | 販売 | 営業 |
| 仕入単価、外注の条件（取適法の明示事項） | 購買（Q-31）・生産 | 購買 |

### 4.3 従業員

| 属性 | 置き場所 | 決める |
|---|---|---|
| 全社従業員 ID、氏名、所属（組織・役職・有効期間）、入社日・退職日 | **ハブ** | 人事 |
| 原価センタとの対応 | **ハブ** | 経理 |
| 給与・評価・勤怠・家族・口座など | HCM | 人事 |

**給与や評価をハブに上げない理由**: 使うのは HCM だけで、しかも個人情報として最も厳しく扱うデータです。ハブに上げると、ハブを読む全アプリの権限設計に影響します。

---

## 5. アーキテクチャに当てはめる

### 5.1 スキーマとの対応

[インフラ構成](03-infrastructure.md) §4.1 のスキーマ割り当てに、本書の区分を当てはめると次のようになります。

| 区分 | スキーマ | 読み方 | 書き方 |
|---|---|---|---|
| ゴールデンマスタ | `hub` | 各アプリが読み取り専用のロールで直接読む（段階 1。**配信方式は Q-33 で未決**。02 §3 の段階案に従った） | ハブの API 経由。取引先・品目は申請と承認 |
| 共通コード（テナント設定） | `hub` | 同上 | 管理画面からハブの API 経由 |
| 共通コード（製品共通） | **未定**（§5.4 の食い違い 1） | 全テナントが読む | 製品のリリースでのみ更新 |
| 共通トランザクション | `hub`（仮。Q-40） | 同上 | 各アプリがハブの API で記録 |
| 個別アプリ | `sales` / `production` / `hcm` / `accounting` ほか | そのアプリだけ | そのアプリだけ |
| 顧客の拡張項目 | `ext` | 拡張機構 | 拡張機構 |

**同じ DB の中なので、アプリのテーブルからハブの ID 台帳へ外部キーを張れます。** 版のテーブルではなく ID 台帳を指すのは、版が有効期間ごとに増えて一意にならないためです（§2.2）。
ただし、アプリが別のクラスタに分かれる段階（[システム構成](02-system.md) §3 の配信方式 段階 2、論理レプリケーションで射影する）では、外部キーはハブ本体ではなく**射影した写し**に張ることになります。そのときの整合の取り方は検討していません（§9）。

### 5.2 読み書きの経路

| 経路 | 本書での扱い | 根拠 |
|---|---|---|
| ゴールデンマスタの照会 | **基準日を必ず付ける**。ハブは「ある日時点の版」を返すビューまたは関数を用意する | [システム構成](02-system.md) §2.1 規則 3 |
| 直接読む経路で基準日を強制する方法 | **未定**。ビューを経由させても、ロールが表を読めれば迂回できる | [インフラ構成](03-infrastructure.md) §2 の 4 |
| ゴールデンマスタの登録・変更 | ハブの API だけ。取引先・品目は申請 → 承認を通す | [システム構成](02-system.md) §1 |
| 変更の通知 | **段階 1 では通知しない**（Q-33 未決）（各アプリが `hub` スキーマを直接読むので要らない）。Outbox → EventBridge は段階 3（PostgreSQL 以外のアプリが出たとき）。**マスタ変更のイベントは、03 §2 の 6 の「確定した事実」にまだ入っていない** | [システム構成](02-system.md) §3 の配信方式 |
| 伝票を確定したとき | 宛名・住所・税率・品名・単価は**確定時の値を伝票に写す**（スナップショット） | [システム構成](02-system.md) §2 の 3、[入門 03](../basics/03-master-rireki.md) §3.3 |

### 5.3 履歴の持ち方（Q-05）

| 対象 | 持ち方 | 理由 |
|---|---|---|
| ゴールデンマスタ全般 | 有効期間（いつからいつまで） | 過去の伝票を当時の値で説明するため |
| 組織・組織の階層・所属 | **有効期間 + 記録した日時**（遡及訂正に備える） | 4/1 付の異動を 6/15 に登録する、といった訂正で、部門別の損益が過去に遡って変わるため（[入門 03](../basics/03-master-rireki.md) §2.3） |
| 税率 | 有効期間（必須） | 法令の改定日で切り替わる |
| 共通トランザクション | 追記のみ。訂正も新しい記録として足す | 在庫と会計の数字を後から説明できるようにするため |

**どこまでを「有効期間 + 記録した日時」にするかは Q-05 の判断です。** 上の表は推奨で、決まっていません。

### 5.4 既存の文書と食い違う点

本書を書くために 00〜03 を読み合わせたところ、次の 6 点が揃っていませんでした。**本書では 00〜03 を直していません。**

| # | 食い違い | 本書の扱い | 揃えるには |
|---|---|---|---|
| 1 | [インフラ構成](03-infrastructure.md) §4.1 は「**全テーブルに `tenant_id`**」としている。しかし税率・通貨・祝日のような**全テナント共通のコード**はどのテナントにも属さない | 置き場所を**未定**とし、案を 2 つ挙げた（下の表） | 候補 N1 を決めて、03 §4.1 にスキーマを足す |
| 2 | [システム構成](02-system.md) §5 は「受注・出荷・請求／製造指示・原価は**正規化コピーをハブへ**」とし、§1 の詳細表はハブが受注明細 ID・数量・確定と取消の履歴、製造指図 ID・完了数量、**仕訳 ID・計上日・金額・計上ステータス**まで持つとする。[インフラ構成](03-infrastructure.md) §4.1 のハブは「伝票どうしの連結」と在庫だけ | 03 に合わせ、**ハブには伝票の連結（ID・数量・関係）だけ**を置いた（P15・I15・X8） | Q-40 で決め、02 の §1 と §5 の両方を直す |
| 3 | （Q-33 の段階 1 を前提にした指摘）[システム構成](02-system.md) §2 の 1 は「ハブが止まっても続けられるよう、各アプリに承認済みマスタの**ローカルコピー**を持たせる」。一方、段階 1 は**同じ DB の `hub` スキーマを直接読む** | 段階 1 ではハブのサービスが止まっても DB が動いていれば読めるので、**ローカルコピーは要らない**と判断した。止まるのは登録・変更だけ | 02 §2 の 1 を「段階 2 以降」と限定する。**02 の「本番で先に決める 3 点」を覆すので、§7.2 の N6 として判断を仰ぐ** |
| 4 | [全体像](00-overview.md) の図は `mdm` / `ods`、02・03 は `hub` と呼んでいる | 本書は `hub` に合わせた | [インフラ構成](03-infrastructure.md) §11 の 20 と同じ。**2026-12-16 に A-01 を `hub` に揃えて対応済み** |
| 5 | [システム構成](02-system.md) §5 は「勘定科目・税区分の真の持ち主はハブ」。本書では税区分・税率を**製品共通**とした | 税率は法令で決まり全テナント共通なので、テナントの中のハブとは分けた。勘定科目は製品が標準の体系を配り、テナントが足す（製品共通 + ハブ。X6・§1.3） | 食い違い 1 と一緒に決める |
| 6 | 顧客が足した項目の置き場所が、[システム構成](02-system.md) §5 では「**ハブの拡張格納域**」、[インフラ構成](03-infrastructure.md) §4.1 では独立した **`ext` スキーマ**（持ち主は拡張機構） | 03 に合わせ `ext` とした（§4.1・図 A-05） | Q-01 と合わせて決め、02 §5 を直す |

食い違い 1 の案:

| 案 | 中身 | 長所 | 短所 |
|---|---|---|---|
| **a 製品共通用のスキーマを別に置く** | 例えば `ref`。`tenant_id` を持たず、全テナントが読み取り専用で読む | 行レベルセキュリティに例外を作らない。税率の改定を 1 回の更新で全テナントへ配れる | スキーマが 1 つ増える。03 §4.1 の「全テーブルに `tenant_id`」の例外になる |
| b ハブの中に置き、`tenant_id` を空にする | 行レベルセキュリティに「空なら全員が読める」規則を足す | スキーマが増えない | **セキュリティの規則に例外が入る。** 規則を誤ると、他社のデータが読める事故につながる |

**推奨は a です**（決まっていません）。

### 5.5 既存アプリとの関係（B2）

[システム構成](02-system.md) §5 の推奨 B2（統合層で包み、マスタの所有権を先にハブへ移す）を取る場合、ゴールデンマスタ 23 件の扱いは次のようになります。

| 今の持ち主（想定） | ゴールデンマスタ | 移すときに起きること |
|---|---|---|
| HCM（ほぼ完成） | 組織・組織の階層・所属・従業員（O6・O7・O12・O13） | **HCM がいま正本を持っていると想定される。** 人事の画面は HCM のまま残し、保存先をハブに変える形になる。HCM の改修が要る（Q-37 の「所有権をハブへ移す合意」） |
| 販売管理（ベータ版） | 取引先・取引先の拠点・品目（P3・P4・I3） | 販売管理の得意先・商品のコードを、コード対応表（X7）で全社 ID に結ぶ |
| 生産管理（PoC） | 品目・倉庫（I3・O8） | これから作るので、最初からハブの全社 ID を使える |
| どこにも無い | 会社・原価センタ・取引口座・取引条件ほか | 新しく作る |

**「想定」と書いた箇所はすべて、既存アプリの中身を見ていません**（Q-29 / Q-35）。

### 5.6 分析基盤との関係（Q-32）

**ゴールデンマスタの全社 ID が、分析の共通の軸になります。** 分析基盤は、ハブから品目・取引先・組織の版を取り込み、各アプリのトランザクションと全社 ID で結びます。

逆に言えば、**分析で横断して見たいだけのデータは、MDM に上げなくても分析基盤で結べます。** §3.2 の判定で「分析だけで使うものは数えない」としたのはこのためです。

---

## 6. 選択肢と、採らなかった案

### 6.1 MDM にどこまで上げるか（Q-40 の本体）

| 案 | ハブに置くもの | 長所 | 短所 | 判断 |
|---|---|---|---|---|
| 最小（ID と対応だけ） | 全社 ID とコード対応表だけ。名称や属性は各アプリ | 既存アプリの改修が最も少ない | **名称や税区分がアプリごとにずれたまま残る。** D-09（在庫を共通化）を満たせない | 採らない |
| **中（本書の案）** | ゴールデンマスタ 23 件の共通属性、共通コード、在庫と伝票の連結 | 統合の 3 要素（マスタ共有・伝票の連結・参照の整合）を満たし、アプリ固有の属性はアプリに残る | 在庫をハブに置くと、引当（I14）がどのサービスの仕事か決める必要がある | **推奨** |
| 最大（アプリの属性まで） | 品目の販売属性・生産属性、価格、部品表まで | 1 か所を見ればすべて分かる | ハブの変更がすべてのアプリに波及し、**各アプリが身動きできなくなる**（Q-40 の「上げすぎ」） | 採らない |

### 6.2 MDM の方式

一般に、MDM には「ID の対応だけを持つ」型から「すべての登録を MDM で行う」型まで、いくつかの方式があるとされます（**出典は未取得**。§9）。本書の案はそのうちの 2 つに当たります。

| 時期 | 方式 | 中身 |
|---|---|---|
| 移行期（B2） | **共存に近い形**: マスタの所有権は先にハブへ移す（[システム構成](02-system.md) §5）。既存アプリは自分のコードを持ち続け、コード対応表（X7）で全社 ID に結ぶ | 登録・変更はハブ経由に切り替える。既存アプリの画面からの登録をどう回すかは Q-37 |
| 移行後 | **集中**: 登録・変更はハブだけ。アプリは読む | [システム構成](02-system.md) §2.1 規則 2「マスタはハブが真」 |

### 6.3 ビジネスルールを汎用の表にするか

| 案 | 中身 | 判断 |
|---|---|---|
| 汎用の表 | 「対象・条件・値・有効期間」の 1 つの表に、価格も取引条件も部品表も入れる | **採らない。** 型と制約が DB で守れない（単価も員数も同じ文字列の列になる）。所要量計算のような重い処理が遅くなる。AI に作業させるとき、表の構造から意味が読み取れない |
| **ルールごとの専用の表** | 価格表・部品表・取引条件をそれぞれの表にする | **推奨**。汎化するのはリソースと関係だけ（§2.2） |

---

## 7. 未決と、この文書が出す論点

### 7.1 依存する未決

| 未決 | 本書のどこに効くか |
|---|---|
| **Q-40** MDM にどこまで上げるか（12/19） | **本書全体**。§6.1 の「中」が推奨案 |
| Q-02 全データ保有の持ち方（12/19） | ハブ方式を前提にした。崩れると §3 の正本の列がすべて変わる |
| Q-05 人事マスタの履歴（12/19） | §5.3 |
| Q-01 顧客改修の線引き（12/19） | §4 の「顧客が足した項目」 |
| Q-03 / Q-36 テナント分離（12/19） | §1.3、§5.4 の食い違い 1 |
| Q-29 / Q-35 既存アプリの中身（12/19） | §5.5 の「想定」すべて |
| Q-33 配信方式（12/19） | §5.1・§5.2・§5.4 の 3。すべて段階 1（`hub` を直接読む）を前提にした |
| Q-37 既存アプリの組み込み方（12/19） | §5.5。B2 は**マスタの所有権をハブへ移す合意**が前提 |
| Q-31 購買・在庫は対象か（12/12、期限超過） | P14・P16・I4・I13・I14 |
| Q-39 会計は GrowthNow の中か（12/12、期限超過） | X6・X11・X12、O10・O14 |
| Q-32 分析基盤（1/9） | §5.6 |

### 7.2 起票していない候補

**未決事項台帳には起票していません。** 起票するかはオーナーの判断です。

| 候補 | 問い | 決まらないと | 決める人（案） | 期限（案） |
|---|---|---|---|---|
| N1 | 全テナント共通のコード（税率・通貨・祝日）を、どのスキーマに置くか | 03 §4.1 の「全テーブルに `tenant_id`」と矛盾したまま。税率の改定の配り方が決まらない | アーキ | 12/19（Q-40 と同時） |
| N2 | 自社の会社と取引先を、**法人の共通台帳**で揃えるか | グループ会社間の取引で、同じ法人を 2 回登録することになる | アーキ + 業務 | 12/26 |
| N3 | 承認経路（O15）を共通の仕組みにするか、各アプリに持たせるか | アプリごとに承認の作りがばらばらになる | 企画 + アーキ | 1/9 |
| N4 | 取引条件（P11）をハブに置くか | 販売の請求と会計の債権で、締め日・支払日がずれうる | 業務 + アーキ | 12/26 |
| N5 | 在庫をハブに置く場合、引当（I14）はどのサービスが行うか | 受注と在庫の整合を誰が守るかが決まらない | アーキ | 12/19（Q-40 と同時） |
| N6 | 段階 1（同じ DB の `hub` を直接読む）でも、各アプリにマスタのローカルコピーを持たせるか | 02 §2 の 1 と本書 §5.4 の 3 が食い違ったまま。ハブや DB が止まったときに何を続けられるかが決まらない | アーキ | 12/26 |

---

## 8. 用語

| 用語 | 本書での意味 |
|---|---|
| ゴールデンマスタ | テナントの中で「これが正しい」とする 1 件。全社 ID を持ち、ハブが正本。その 1 件に付く付帯ルール（取引条件・単位換算など。§3.1）も含める |
| MDM | マスタデータ管理。GrowthNow では、ERP と HCM が共有するデータ基盤の名前でもある（D-09） |
| ハブ | MDM の実体。`hub` スキーマとハブのサービス |
| 全社 ID | ゴールデンマスタの識別子。アプリごとのコードとは別に持つ |
| 名寄せ | 別々に登録された同じ相手を、1 つの全社 ID にまとめること |
| ID 台帳 / 版 | 変わらない識別子の表 / 有効期間つきの属性の表（§2.2） |
| 共通コード | 区分・コードの一覧。名寄せは要らない |
| 共通トランザクション | 2 つ以上のアプリが書く取引・残高（在庫など） |
| 正本 | そのデータの正しい値を持つ場所。ほかの場所の値は写し |

---

## 9. このドキュメントで確認していないこと

1. **既存アプリがいまどのマスタを、どのコード体系で持っているかを見ていない**（Q-29 / Q-35）。§3 の「正本」と §5.5 の「今の持ち主」は To-Be と想定
2. **63 件のエンティティの洗い出しは、こちらの整理**で、業務一覧（成果物 B-2）や既存アプリの画面と突き合わせていない。抜けがありうる（例: 経費、明細発行、プロジェクト、資産）
3. **「使うアプリ」の列は想定**。とくに店舗管理は既存アプリの有無も分かっていない（Q-31）
4. **ハブ方式（Q-02）、MDM に上げる範囲（Q-40）、履歴の持ち方（Q-05）、配信方式（Q-33）は未決**で、本書はすべて仮置き
5. §6.2 の MDM の方式の分類は**モデルの知識によるもので、出典を取得していない**
6. §5.1 の「同じ DB の中で外部キーを張れる」は、行レベルセキュリティを掛けた表どうしで外部キーの検査がどう振る舞うかを**確認していない**。別クラスタに分かれた段階（射影した写しに外部キーを張る）での整合の取り方も検討していない
7. §5.2 の「基準日を強制する方法」は未定のまま
8. §5.4 の食い違い 3（段階 1 ではローカルコピーは要らない）は、DB 自体が止まる場合と、読み取り専用のロールでの接続数を考えていない
9. 取引条件（P11）・単位換算（I8）・在庫の管理ルール（I9）をゴールデンにしたのは、2 つ以上のアプリが同じ値で計算するという想定による。逆に §3.2 で個別にした 7 件の「値が別」「照会するだけ」も想定。**どちらも実際の業務で確かめていない**
10. 個人情報の扱い（従業員・取引先の担当者・銀行口座）について、法令や社内規程と照らし合わせていない
11. 性能（ハブを全アプリが読むときの負荷）と費用は見積もっていない
12. 本書の 4 つの図（A-04 / A-05 / A-06 / A-15）はこちらの整理で、決まったものではない
13. **D-09 を「ERP の中のアプリどうしの共有も MDM に含む」と読んだのは本書の解釈**で、オーナーに確認していない（§1.1）

---

## 関連

- [全体像](00-overview.md) — 製品構成（ERP / HCM / MDM）
- [システム構成](02-system.md) — 正本・連携の規則・既存アプリの組み込み方
- [インフラ構成](03-infrastructure.md) — スキーマの割り当て
- [未決事項台帳](../open-questions.md) — Q-40 ほか
- [入門 03 マスタと履歴](../basics/03-master-rireki.md)
- [成果物一覧](../requirements-deliverables.md) — C-4 概念データモデル
- [05 データ管理の将来像](05-data-future.md) — 本書の仕分けを、カタログ（意味の台帳）にどう載せるか
