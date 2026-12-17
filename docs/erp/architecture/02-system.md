# 02 — システム構成（正本・連携・データベース・レイヤー）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-02** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | E-1・E-2・G-3 |
| 対象 | 正本の所在、モジュール間の連携、データベース構成、レイヤー定義、既存アプリの組み込み方 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

---

> **本書は「マスタはデータ HUB 方式」を前提とする**（オーナー発言。未決事項台帳では **Q-02（「全データ保有」の持ち方）が未決**、12/19）。

## 1. この構成の核 — 「正本をどこに置くか」

| 問い | 答えるのは | 理由 |
|---|---|---|
| この得意先は全社でどの法人か | **データ HUB** | コード体系が各モジュールで違うため、対応表が要る |
| この受注を変更できるか | **販売管理** | 業務ルールを持つのは各モジュール |
| この売上は仕訳計上済みか | **会計** | 計上の確定は会計の責務 |

**共通マスタの正本はハブ、業務トランザクションの正本は各モジュール**。ハブは確定した結果のうち部門をまたいで要るものだけを集め、共通 ID で結ぶ。

<details>
<summary>詳細: ゴールデンマスタを「項目単位」で割り当てる</summary>

「得意先マスタはどのシステムが持つか」では粗すぎる。**項目ごとに決定権を割り当てる**と設計できる。

| データ | 確定する側 | ハブが保持・配信するもの |
|---|---|---|
| 取引先 | 営業・購買が申請 → マスタ管理が承認 | 全社取引先 ID、正式名称、法人番号、各モジュールのコード対応 |
| 商品・品目 | 採番はマスタ管理、製造仕様は生産管理 | 全社品目 ID、標準名称、基準単位、販売単位との換算 |
| 組織・従業員 | 所属・異動は人事、原価センタは会計 | 組織 ID、従業員 ID、**適用期間**、原価センタ対応 |
| 受注・出荷 | 販売管理 | 受注明細 ID、出荷明細 ID、数量、確定・取消の履歴 |
| 製造・在庫 | 生産管理が実績、在庫は入出庫側 | 製造指図 ID、完了数量、入出庫伝票 ID |
| 仕訳・会計期間 | 会計 | 仕訳 ID、計上日、金額、元伝票対応、計上ステータス |

**同一法人でも請求先・納入先・支払先は別に識別する。** 法人 ID ひとつにまとめると、請求や配送が正しく処理できなくなる。

</details>

---

## 2. 連携のしかた

**各モジュールはハブのテーブルを直接更新しない。** 公開 API とイベントだけを経由する（崩すと、モジュールの差し替えで連携が全部壊れる）。

| 経路 | 使う場面 |
|---|---|
| 同期 API | 採番、マスタ照会、権限確認 |
| 非同期イベント | 確定した業務イベント（受注確定・出荷確定・仕訳計上） |
| ファイル | 標準 API を持たない相手。件数・合計の照合を必ず入れる |

<details>
<summary>詳細: 伝票は「明細どうし」を結ぶ（分納があるため）</summary>

受注 100 個を 60 個と 40 個に分納し、出荷基準で売上計上する場合を考える。

| 順 | 起きること | ハブで追えること |
|---|---|---|
| ① | 販売管理が受注明細 SO-100/1（100 個）を確定 | 受注明細を識別できる |
| ② | 出荷明細 SH-201/1（60 個）を確定 | 受注 100 / 出荷済 60 / 未出荷 40 |
| ③ | 会計が計上し、仕訳 ID を返す | SH-201/1 から仕訳まで辿れる |
| ④ | 残り 40 を SH-202/1 で確定 | 出荷ごとの計上状況を個別に追える |

**受注ヘッダに仕訳 ID を 1 つ持たせる設計では、分納も合算計上も表現できない。**
「元の伝票種別・明細 ID」「先の伝票種別・明細 ID」「関係種別」を**行として**持つ。

</details>

<details>
<summary>詳細: 本番で先に決める 3 点</summary>

| # | 決めること | 中身 |
|---|---|---|
| 1 | **ハブが止まったとき何を続けるか** | 各モジュールに承認済みマスタのローカルコピーを持たせ、既存取引先の受注は継続可能にする。新規採番は復旧待ち。画面に最終反映時刻を出す |
| 2 | **再送しても二重計上しない** | 業務更新と送信イベントを**同じトランザクション**で保存する（Transactional Outbox）。受信側はイベント ID で重複排除。会計へは一意の外部参照番号を渡し、タイムアウト時はその番号で結果照会してから再送 |
| 3 | **現在値と取引当時の値を分ける** | 社名が変わっても過去の請求書は当時の宛名が要る。ハブは変更履歴と適用日を持ち、各モジュールは確定時の値を保存する |

2 を外すと、タイムアウトのたびに二重計上の調査が発生する。**後から入れるのは困難だ。**

</details>

### 2.1 連携で守る 5 つの規則

| # | 規則 | 破るとどうなる |
|---|---|---|
| **1** | **仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路のみ** | 同期 API で会計に直接書かせると、**二重仕訳と締め競合が同時に起きる** |
| 2 | マスタはハブが真。アプリ側で更新させない | 所有権が消えてハブでなくなる |
| **3** | **マスタ参照 API は基準日を必須引数にする** | 「今の所属を取る」API は**必ず誤用され**、履歴が崩れる |
| 4 | CDC は移行期限定（§5）。恒久化するなら「ハブは真ではない」と明記する | どちらが真か分からなくなる |
| 5 | 同じデータに 2 本の経路を作らない | 片方の障害が**検出されなくなる** |

---

## 3. データベース構成（提案）

`data-architect` の検討結果。**全体方針は「分析以外は PostgreSQL 1 系統に寄せる」**。

| 用途 | 第一候補 | 理由 |
|---|---|---|
| 基幹（販売・生産・会計） | **Aurora PostgreSQL** | 締め期間のロックを**DB 側にも置ける**（CONSTRAINT TRIGGER / `REVOKE UPDATE,DELETE` / `numeric` / RLS（行レベルセキュリティ。DB が行ごとに読み書きを制限する。[インフラ構成](03-infrastructure.md) §10） / EXCLUDE 制約）。MySQL は RLS と範囲型が無く落選 |
| マスタ管理ハブ | **同一クラスタ内の `hub` スキーマ** | 伝票登録と**同一トランザクション**でマスタ整合を検査できる。MDM 製品は単価に乗らない |
| 在庫（高頻度更新・引当） | **同じ PostgreSQL。ただし設計を変える** | 残高 UPDATE をやめ「**在庫移動の追記台帳 + 残高集約**」に。競合は製品でなく設計で消す |
| 分析 / DWH | **S3 + Iceberg（Bronze/Silver）+ Redshift Serverless（Gold）** | OSS 仕様で「データを引き取れる」と説明できる。監査が 1 クラウドに収まる |
| 検索・全文 | **PostgreSQL 内製**（`tsvector` + GIN / `pg_trgm`） | OpenSearch は必要になってから |
| キュー | **PostgreSQL のジョブテーブル** + `FOR UPDATE SKIP LOCKED` | テナント別の公平性制御は SQS の標準機能では表現しにくい |
| キャッシュ | **まず入れない** | 入れると「キャッシュとマスタ履歴の時点がずれる」事故を抱える |

> **製品を足す前に、設計で殴る。** @8,000 円/月では運用対象の数がそのまま粗利を削るためだ。
> ただし**分析だけは最初から外す**。会計は追記専用で法令上消せず単調増加するので、後から剥がすのが最も高くつく。

<details>
<summary>詳細: ハブからの配信方式は段階的に外す</summary>

**「読みは共有スキーマ、書きは API」から始める。**

| 配信方式の段階 | 方式 | いつ |
|---|---|---|
| 1 | 書き込みはハブサービス（MDM）経由 ／ 読み取りは各アプリが `hub` スキーマを**読み取り専用ロール**で直接参照 | 〜1 月 |
| 2 | **PostgreSQL 論理レプリケーション**で射影 | 別クラスタに分かれたら |
| 3 | Outbox + EventBridge | 非 PostgreSQL のモジュールが出たら |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| 各アプリが hub に直接書く | 所有権が消えて、ハブでなくなる |
| 全部を同期 API | 明細入力で N+1、かつ単一障害点になる |
| Debezium + Kafka | **マネージド Kafka の運用コストが @8,000 円/月に乗らない**（Q-34: イベント配信基盤に何を使うか） |

**配信遅延が会計を壊さないための押さえ**: 伝票の税率・科目・宛名は確定時にスナップショットで焼き込み、hub の版ラグ = 0 を**月次締めのゲート条件**にする。

</details>

<details>
<summary>詳細: Vercel にはデータウェアハウスが無い</summary>

Vercel を選ぶと DWH は必ず外部になり、データの所在が 2 箇所に割れる。問題は性能ではなく**監査証跡が 2 系統になること**だ。分離の単位（データ / 処理 / ファイル / ログ / バックアップ / 鍵）を 2 クラウドに割ると、「誰が何をしたか」を 1 本で説明できなくなる。

→ **データ層は AWS 一本**（D-12: 本番は AWS、PoC 段階は Vercel）。

</details>

---

## 4. レイヤー定義（7 層 + 入口バー + 横断 3 帯）

`system-architect` の提案。[アーキテクチャ全体像](00-overview.md) §1.2 は業務アプリ・2 つの HUB・分析の 3 区画で描いているが、**設計上の層としては 7 層**になる。

| 層 | 置くもの | 技術の当て先 |
|---|---|---|
| L1 | 利用者接点（チャネル） | Vercel を使うならここだけが素直 |
| **L2** | **拡張・自動化（ノーコード / AI）** | **本体の外側**に置く |
| **＝** | **API ゲートウェイ（同期の単一入口）** | 層ではなく**層間のバー** |
| L3 | 業務アプリケーション［既存 ｜ 新規］ | **Python / Java はここだけ** |
| L4 | **サービス HUB**（SoE。イベント / 仕訳 / マスタ配信 / 取込）。アプリどうしは直接つながずここを通す | 契約は**言語非依存**（HTTP/JSON + イベントスキーマ）。方式は未決（N21: サービス HUB の形） |
| L5 | データ基盤。**`hub` がデータ HUB**（SoR。「両方」で持つデータの正本〈D-13〉とアプリの業務ロジックの結果〈D-14・D-15〉。マスタもここに置くのは [データの置き場所と管理](05-data-future.md) §1.0 の解釈で、登録の場所は未決〈N26: マスタを登録・変更する場所〉）、取引の正本は各アプリのスキーマ | PostgreSQL（1 クラスタはインフラ構成の仮置き。置き場所は未決〈N27: データ HUB の置き場所と同期の間隔〉） |
| L6 | 分析・活用 | DWH（何にするかは未決 Q-32） |
| L7 | 実行基盤 | 本番は AWS、PoC 段階は Vercel（D-12）。コンテナの土台は Ubuntu と仮置き（オーナー方針） |

横断帯: **A 認証・認可・テナント** / **B 監査・記録・法令対応** / **C 運用（ジョブ・監視・課金・リリース）**

**図 A-19** システム構成のレイヤー。上から下へ、利用者 → 入口バー → 業務アプリ → サービス HUB → データ基盤と流れる。L2 の AI は Claude（D-11: 製品の中の AI も Claude に寄せる）。

<!-- diagram:a-19 -->

<svg viewBox="0 0 1468 802" role="img" aria-label="システム構成のレイヤー。上から L1 利用者接点（社員・店舗スタッフの画面、顧客企業の利用者の企業 SSO、外部システム・取引先）、L2 拡張・自動化（顧客改修機構、ノーコード設定、AI エージェントは Claude（D-11、経路は未決）。本体の外側）、入口バーの API ゲートウェイ（同期の単一入口。認証・監査・課金計測）、L3 業務アプリ（販売管理は既存ベータで Python、生産管理は既存 PoC で Java と仮置き、店舗管理は未確認、会計、HCM は既存、勤怠・経費・明細。群の分け方は仮で Q-39）、L4 サービス HUB（SoE、方式は N21。マスタ配信、イベントの Outbox、仕訳ゲートウェイ、取込。アプリどうしは直接つながずここを通す）、L5 データ基盤（Aurora PostgreSQL 1 クラスタに sales・production・hcm・accounting のスキーマと hub・integration・ext。hub がデータ HUB〈SoR〉で「両方」で持つデータの正本〈D-13〉とアプリの業務ロジックの結果〈D-14・D-15〉を持ち（マスタもここに置くのは データの置き場所と管理 §1.0 からの解釈、登録の場所は N26）、取引の正本は各アプリのスキーマ）、L6 分析・活用（S3 データレイク、Glue Data Catalog、Redshift Serverless）、L7 実行基盤（本番 AWS〈D-12〉。ECS on Fargate〈コンテナの土台は Ubuntu と仮置き〉、Lambda、EventBridge と SQS、S3・Secrets・KMS）。右に横断 3 帯（A 認証・認可・テナントは L1 で識別・入口で確定・L5 で RLS、B 監査・記録・法令、C 運用）。線は L1 と L2 から入口へ、入口から各アプリへ、アプリと自分のスキーマの読み書き、hub からマスタ配信、イベントから仕訳ゲートウェイを経て accounting へ、integration から S3 へのコピー。" style="width:100%;height:auto;min-width:min(100%,1203px);max-width:1468px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA190" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA191" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA192" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arA190s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--info)"/></marker>
  <filter id="shA19" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-19 システム構成のレイヤー — 7 層と入口バー、横断 3 帯。線は層の間を流れるもの（システム構成 §2 の規則）</text>
  <rect x="20" y="36" width="980" height="78" rx="2.34" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="30" y="44" width="140" height="62" rx="6.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.6"/><g transform="translate(90,51) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M2 3h20v13.5H2z"/><path d="M9.5 17.5h5V20h-5z"/><path d="M6 20.5h12V22H6z"/></g><text x="100" y="83.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L1 利用者接点</text><text x="100" y="97.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">チャネル</text>
  <rect x="200" y="50" width="170" height="50" rx="5" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(207,65) scale(0.833333,0.833333) translate(-0,-0)" fill="#3178c6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g><text x="234" y="71.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">社員・店舗スタッフ</text><text x="234" y="85.4" text-anchor="start" font-size="9.2" fill="var(--muted)">画面（TypeScript。枠組み未決）</text>
  <rect x="430" y="50" width="170" height="50" rx="5" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(437,65) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="464" y="71.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">顧客企業の利用者</text><text x="464" y="85.4" text-anchor="start" font-size="9.2" fill="var(--muted)">企業 SSO（SAML / OIDC）</text>
  <rect x="660" y="50" width="170" height="50" rx="5" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(667,65) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="694" y="71.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">外部システム・取引先</text><text x="694" y="85.4" text-anchor="start" font-size="9.2" fill="var(--muted)">API・ファイル連携</text>
  <rect x="20" y="124" width="980" height="78" rx="2.34" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <rect x="30" y="132" width="140" height="62" rx="6.2" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.6"/><g transform="translate(90,139) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="100" y="171.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L2 拡張・自動化</text><text x="100" y="185.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">本体の外側</text>
  <rect x="310" y="138" width="160" height="50" rx="5" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(317,153) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="344" y="159.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">顧客改修機構</text><text x="344" y="173.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Lambda。線引きは Q-01</text>
  <rect x="540" y="138" width="160" height="50" rx="5" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(547,153) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="574" y="159.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ノーコード設定</text><text x="574" y="173.4" text-anchor="start" font-size="9.2" fill="var(--muted)">顧客が足す項目（ext）</text>
  <rect x="770" y="138" width="160" height="50" rx="5" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(777,153) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="804" y="159.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">AI エージェント</text><text x="804" y="173.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Claude（D-11）。経路は未決</text>
  <rect x="20" y="212" width="980" height="44" rx="4.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2" filter="url(#shA19)"/><g transform="translate(27,224) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="60" y="230.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">＝ API ゲートウェイ（同期の単一入口）</text><text x="60" y="244.9" text-anchor="start" font-size="9.7" fill="var(--muted)">層ではなく層の間のバー。認証・監査・課金計測を必ず通す（ALB + Cognito）</text>
  <rect x="20" y="268" width="980" height="80" rx="2.4" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="30" y="276" width="140" height="64" rx="6.4" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(90,283) scale(0.833333,0.833333) translate(-0,-0)" fill="#3776ab"><path d="M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></g><text x="100" y="317.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L3 業務アプリ</text><text x="100" y="331.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Python / Java</text>
  <rect x="180" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA19)"/><text x="240" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">販売管理</text><text x="240" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">既存ベータ（Python）</text>
  <rect x="318" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA19)"/><text x="378" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">生産管理</text><text x="378" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">既存 PoC（Java と仮置き）</text>
  <rect x="456" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA19)"/><text x="516" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">店舗管理</text><text x="516" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">未確認（Q-31）</text>
  <rect x="594" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA19)"/><text x="654" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">HCM</text><text x="654" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">既存・ほぼ完成</text>
  <rect x="732" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA19)"/><text x="792" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">勤怠・経費・明細</text><text x="792" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">群は仮（Q-39）</text>
  <rect x="870" y="282" width="120" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA19)"/><text x="930" y="304.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">会計</text><text x="930" y="318.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">群分けは Q-39 未決</text>
  <rect x="20" y="358" width="980" height="78" rx="2.34" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="30" y="366" width="140" height="62" rx="6.2" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6"/><g transform="translate(90,373) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="100" y="405.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L4 サービス HUB</text><text x="100" y="419.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoE・方式 N21</text>
  <rect x="384" y="371" width="128" height="52" rx="5.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(391,387) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="418" y="387.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">マスタ配信</text><text x="418" y="400.4" text-anchor="start" font-size="8.7" fill="var(--muted)">配信方式の段階 1 は</text><text x="418" y="413.3" text-anchor="start" font-size="8.7" fill="var(--text)">hub を直接読む</text>
  <rect x="520" y="371" width="128" height="52" rx="5.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(527,387) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="554" y="394.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">イベント（Outbox）</text><text x="554" y="406.9" text-anchor="start" font-size="8.7" fill="var(--muted)">各アプリが確定取引を書く</text>
  <rect x="660" y="371" width="128" height="52" rx="5.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(667,387) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="694" y="387.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="694" y="400.4" text-anchor="start" font-size="8.7" fill="var(--muted)">規則 1: 仕訳は</text><text x="694" y="413.3" text-anchor="start" font-size="8.7" fill="var(--text)">ここ 1 経路</text>
  <rect x="796" y="371" width="128" height="52" rx="5.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(803,387) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="830" y="394.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取込</text><text x="830" y="406.9" text-anchor="start" font-size="8.7" fill="var(--muted)">ファイル・SFTP（Transfer Family）</text>
  <rect x="20" y="446" width="980" height="128" rx="3.84" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="30" y="454" width="140" height="112" rx="11.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(90,461) scale(0.833333,0.833333) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="100" y="529.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L5 データ基盤</text><text x="100" y="543.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">Aurora 1 クラスタ</text><text x="100" y="557.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">hub = データ HUB</text>
  <path d="M180,464 A60,6 0 0 1 300,464 V498 A60,6 0 0 1 180,498 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M180,464 A60,6 0 0 0 300,464" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="240" y="477.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">sales</text><text x="240" y="491.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売</text>
  <path d="M318,464 A60,6 0 0 1 438,464 V498 A60,6 0 0 1 318,498 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M318,464 A60,6 0 0 0 438,464" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="378" y="477.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">production</text><text x="378" y="491.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">生産</text>
  <path d="M594,464 A60,6 0 0 1 714,464 V498 A60,6 0 0 1 594,498 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M594,464 A60,6 0 0 0 714,464" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="654" y="477.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">hcm</text><text x="654" y="491.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HCM</text>
  <path d="M870,464 A60,6 0 0 1 990,464 V498 A60,6 0 0 1 870,498 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M870,464 A60,6 0 0 0 990,464" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="930" y="477.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">accounting</text><text x="930" y="491.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">書くのは仕訳 GW だけ</text>
  <text x="521" y="471.0" text-anchor="middle" font-size="9" fill="var(--muted)">店舗・購買・経費・明細の</text><text x="521" y="483.2" text-anchor="middle" font-size="8.2" fill="var(--muted)">スキーマは未割り当て</text><text x="521" y="495.5" text-anchor="middle" font-size="8.2" fill="var(--muted)">（インフラ構成 §4.1）</text>
  <path d="M220,522 A150,6 0 0 1 520,522 V558 A150,6 0 0 1 220,558 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="2"/><path d="M220,522 A150,6 0 0 0 520,522" fill="none" stroke="var(--info)" stroke-width="2"/><text x="370" y="536.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">hub（データ HUB・SoR）</text><text x="370" y="550.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">両方の正本（D-13）・アプリの業務ロジックの結果（D-14・15）</text>
  <path d="M560,522 A95,6 0 0 1 750,522 V558 A95,6 0 0 1 560,558 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M560,522 A95,6 0 0 0 750,522" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="655" y="536.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">integration</text><text x="655" y="550.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Outbox・ジョブ・取込の履歴</text>
  <path d="M790,522 A75,6 0 0 1 940,522 V558 A75,6 0 0 1 790,558 Z" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><path d="M790,522 A75,6 0 0 0 940,522" fill="none" stroke="var(--accent2)" stroke-width="1.3"/><text x="865" y="536.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ext</text><text x="865" y="550.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">顧客が足した項目</text>
  <rect x="20" y="584" width="980" height="74" rx="2.22" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <rect x="30" y="592" width="140" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.6"/><g transform="translate(90,599) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="100" y="627.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L6 分析・活用</text><text x="100" y="641.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">DWH は Q-32</text>
  <rect x="510" y="596" width="170" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(517,611) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="544" y="617.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3 データレイク</text><text x="544" y="631.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Iceberg</text>
  <rect x="694" y="596" width="170" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(701,611) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="728" y="611.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Glue Data Catalog</text><text x="728" y="624.6" text-anchor="start" font-size="9.2" fill="var(--muted)">意味の正本（データの</text><text x="728" y="638.2" text-anchor="start" font-size="9.2" fill="var(--text)">置き場所と管理）</text>
  <rect x="878" y="596" width="114" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA19)"/><text x="935" y="617.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Redshift Serverless</text><text x="935" y="631.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">組み込み BI（C-7）</text>
  <rect x="20" y="668" width="980" height="68" rx="2.04" fill="var(--bg2)" stroke="#ff9900" stroke-width="1.6"/>
  <rect x="30" y="676" width="140" height="52" rx="5.2" fill="var(--bg3)" stroke="#ff9900" stroke-width="1.6"/><g transform="translate(90,683) scale(0.833333,0.833333) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="100" y="705.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">L7 実行基盤</text><text x="100" y="719.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">本番 AWS（D-12）</text>
  <rect x="180" y="678" width="180" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(187,692) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="214" y="698.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ECS on Fargate</text><text x="214" y="712.4" text-anchor="start" font-size="9.2" fill="var(--muted)">アプリ・ハブ。土台 Ubuntu（仮）</text>
  <rect x="380" y="678" width="180" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(387,692) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="414" y="698.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Lambda</text><text x="414" y="712.4" text-anchor="start" font-size="9.2" fill="var(--muted)">改修機構</text>
  <rect x="580" y="678" width="180" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(587,692) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="614" y="698.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">EventBridge・SQS</text><text x="614" y="712.4" text-anchor="start" font-size="9.2" fill="var(--muted)">イベント</text>
  <rect x="780" y="678" width="180" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA19)"/><g transform="translate(787,692) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="814" y="698.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3・Secrets・KMS</text><text x="814" y="712.4" text-anchor="start" font-size="9.2" fill="var(--muted)">保存と鍵</text>
  <rect x="1012" y="36" width="140" height="700" rx="4.2" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="1018" y="42" width="128" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.3"/><g transform="translate(1073,49) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="1082" y="93.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <rect x="1018" y="116" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.3"/><text x="1082" y="136.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">① L1 で識別</text><text x="1082" y="148.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">利用者とテナント</text>
  <rect x="1018" y="220" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.3"/><text x="1082" y="240.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">② 入口で確定</text><text x="1082" y="252.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">API ゲートウェイ</text>
  <rect x="1018" y="454" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.3"/><text x="1082" y="474.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">③ L5 で強制</text><text x="1082" y="486.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">RLS（行レベル）</text>
  <rect x="1160" y="36" width="140" height="700" rx="4.2" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="1166" y="42" width="128" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.3"/><g transform="translate(1221,49) scale(0.75,0.75) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="1230" y="93.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <rect x="1166" y="276" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3"/><text x="1230" y="296.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">操作の記録</text><text x="1230" y="308.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">TR-73 候補</text>
  <rect x="1166" y="454" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3"/><text x="1230" y="474.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">訂正・削除の履歴</text><text x="1230" y="486.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">電帳法</text>
  <rect x="1166" y="636" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3"/><text x="1230" y="656.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">保存</text><text x="1230" y="668.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">Object Lock・CloudTrail</text>
  <rect x="1308" y="36" width="140" height="700" rx="4.2" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="1314" y="42" width="128" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><g transform="translate(1369,49) scale(0.75,0.75) translate(-0,-0)" fill="var(--ok)"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g><text x="1378" y="93.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">C 運用</text>
  <rect x="1314" y="366" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3"/><text x="1378" y="386.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">ジョブ</text><text x="1378" y="398.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">PG のジョブ表から</text>
  <rect x="1314" y="592" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3"/><text x="1378" y="612.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">課金計測</text><text x="1378" y="624.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">入口で数える</text>
  <rect x="1314" y="676" width="128" height="46" rx="4.6" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3"/><text x="1378" y="696.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">監視・リリース</text><text x="1378" y="708.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">CloudWatch・Actions</text>
  <text x="20" y="764.6" text-anchor="start" font-size="10" fill="var(--muted)">青 = 同期 API（点線は拡張から）　両向き = 自分のスキーマを読み書き　橙 = イベントと仕訳（システム構成の規則 1）　緑の点線 = 分析へのコピー　点線の箱 = 未確認・未決　｜　サービス HUB の作り方（案 A / B / 折衷）はデータの置き場所と管理の N21</text>
  <text x="20" y="788.6" text-anchor="start" font-size="10" fill="var(--muted)">取引の正本は各アプリのスキーマ、結果を hub に同期（D-14）。アプリどうしは直接つながず L4 を通す。L1〜L6 はすべて L7 の上で動く。本番は AWS、Vercel は PoC 段階で使う（D-12）</text>
  <path d="M285,100 L285,212" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M515,100 L515,212" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M745,100 L745,212" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M390,188 L390,212" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA190)"/>
  <path d="M620,188 L620,212" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA190)"/>
  <path d="M850,188 L850,212" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA190)"/>
  <path d="M240,256 L240,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M378,256 L378,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M516,256 L516,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M654,256 L654,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M792,256 L792,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M930,256 L930,282" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA190)"/>
  <path d="M240,334 L240,458" fill="none" stroke="var(--info)" stroke-width="1.4" marker-end="url(#arA190)" marker-start="url(#arA190s)"/>
  <path d="M378,334 L378,458" fill="none" stroke="var(--info)" stroke-width="1.4" marker-end="url(#arA190)" marker-start="url(#arA190s)"/>
  <path d="M654,334 L654,458" fill="none" stroke="var(--info)" stroke-width="1.4" marker-end="url(#arA190)" marker-start="url(#arA190s)"/>
  <path d="M930,334 L930,458" fill="none" stroke="var(--info)" stroke-width="1.4" marker-end="url(#arA190)" marker-start="url(#arA190s)"/>
  <path d="M446,516 L446,423" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA190)"/>
  <path d="M648,397 L660,397" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA192)"/>
  <path d="M724,423 L724,441 L900,441 L900,458" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA192)"/>
  <path d="M655,564 L655,596" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA191)"/>
</svg>

<!-- /diagram:a-19 -->

図から読み取ってほしいことは 3 つ。

1. **同期の呼び出しは必ず入口バーを通る**。L1 の画面も L2 の拡張も、業務アプリを直接呼ばない
2. **各アプリが読み書きするのは自分のスキーマだけ**。共通マスタは `hub` を読むだけで、会計 `accounting` に書けるのは仕訳ゲートウェイだけ（§2.1 規則 1・2）
3. **横断 3 帯は層ではなく、複数の層に実装点を持つ**。たとえばテナントは L1・入口・L5 の 3 か所で効く

サービス HUB 層を新しく置くか（在庫・引当などを共通のサービスにするか）は、[データの置き場所と管理](05-data-future.md) §1 の **サービス HUB 案 A（今のハブを広げる。図 A-16）** と **サービス HUB 案 B（サービス HUB 層を新設。図 A-17）** で比べている（N21: サービス HUB の形、N25: ハブが止まったときの引当・与信。1/8 までに判断）。

<details>
<summary>詳細: なぜこの切り方なのか（捨てた案つき）</summary>

| 判断 | 理由 |
|---|---|
| **拡張を L3 の外に置く** | 内側だと「全データ保有 ⇔ 個社アドオン」の衝突が**コードの中で起きる** |
| **分析をデータ層と分ける** | データ層の一部にすると、**指標定義を誰が持つか（Q-06）が図から消える** |
| **入口を層にしない** | L1 からも L2 からも通る単一入口にしないと、**認証・監査・課金計測を取りこぼす** |
| **横断を層にしない** | テナント分離は「L1 で識別 → 入口バーで確定 → **L5 で RLS 強制**」の 3 点が揃って成立する。1 層に押し込むと実装点の抜けに気づけない |

**言語は「販売管理・新規は Python、生産管理は Java」と仮置き**する（オーナー方針。生産管理が Java である可能性が高いため。実物は未確認）。
Python 統一は生産管理を作り直さない限り成り立たないため、**混在を前提に境界を L3 と L4 の間の 1 本に限り**、L4 の契約（HTTP/JSON とイベントスキーマ）を言語に依存させない（Python 統一か併存かは Q-38 で未決）。
Java 統一は既存の販売管理と別言語になり担当が分断されるため捨てる。

</details>

---

## 5. 既存アプリをどう組み込むか — 推奨は B2

| 観点 | A 作り直し | **B2 統合層で包む** | C そのまま連携 |
|---|---|---|---|
| マスタの一意性 | 保証 | **ハブが真。アプリは読む側へ** | **二重のまま** |
| 「全データ保有」 | 成立 | 成立 | **実質不成立** |
| D-07（既存アプリのブラッシュアップ）との整合 | **食い違う** | 整合 | 整合 |
| Q-29（既存アプリの中身）が未決のまま進めるか | **As-Is 分析が先に立ち締切と衝突** | 方針だけで概要設計へ進める | 進める |
| 本体更新の自由度 | 高 | 中 | **低** |

**B2 = ファサードを立て、マスタの所有権を先にハブへ移し、取引は CDC で寄せたうえで機能単位に順次ハブ側へ移す。**

<details>
<summary>詳細: 所有権の割り当てと、捨てた案の理由</summary>

**データの真の持ち主**

| 真の持ち主 | データ | 他のモジュール |
|---|---|---|
| **ハブ** | 取引先・商品・組織・従業員・勘定科目・税区分 | 読むだけ。更新はハブ API 経由 |
| 発生元モジュール | 受注・出荷・請求／製造指示・原価 | 正規化コピーをハブへ。仕訳はハブ経由で会計へ |
| **会計** | 仕訳・総勘定元帳 | ハブは参照のみ |
| **ハブの拡張格納域** | 拡張データ（顧客が足した項目） | **アプリ本体のテーブルに入れない** |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| A 作り直し | **D-07「ブラッシュアップ」と正面から食い違う。** Q-29（既存アプリの中身）が未決で As-Is 工数が出ず、1 月に対してリスクが取れない |
| B1（CDC を恒久構成に） | ハブとアプリ双方がデータを持ち続け、**「どちらが真か」が曖昧なまま固定**される |
| C そのまま連携 | 統合の 3 要素のうち **①マスタ共有と③参照整合が満たせない**。取引先が販売と会計で別物のまま残り、中核主張が崩れる |

</details>

---

## 6. 顧客改修機構はどこに置くか

**L2（本体の外側・入口バーの手前）＋ L5 の拡張データ格納域。**

| # | 原則 | 破ると |
|---|---|---|
| 1 | **メタデータ駆動**（定義はデータ。コード生成して本体に混ぜない） | 本体更新で顧客の生成物が壊れ、個社保守が無限化する（Q-17: 個社カスタムが本体を侵食しない構造） |
| 2 | **拡張データは専用格納域。本体テーブルの列を増やさない** | スキーマが顧客ごとに分裂し、横断分析が不可能になる |
| 3 | **本体 → 拡張は一方向依存** | 本体のリファクタが拡張に引っかかる |
| 4 | **実行は分離**（サンドボックス・タイムアウト・テナント別クォータ） | 1 社の重い拡張が他テナントの締めを待たせる |

> Q-01（顧客が自由に改修できる範囲）の線引きの推奨は **「既定の拡張枠まで」**（分析可能な範囲）で、任意項目・任意テーブルの追加は「申請・審査つき例外」とする案。売り文句のどちらを優先するかという経営判断だ。

---

## 7. 先に動かすべきこと

| # | やること | なぜ |
|---|---|---|
| 1 | **既存 DB の 6 項目を調べる**（Q-29: 既存アプリの中身 / Q-30: 統合か連携か） | `tenant_id` の有無 / 金額列に浮動小数を使っていないか / マスタに有効期間列があるか / 伝票を UPDATE・DELETE しているか / 制約の有無 / テーブル数とデータ量。**接続できれば数時間**。これなしに移行工数は 1 桁の精度でも出ない |
| 2 | **現状クラウドサービスの数字（Q-15）を確定させる** | テナント数とライセンス数は、パーティション設計とコスト試算の**入力**でもある |

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [インフラ構成](03-infrastructure.md)
- [未決事項台帳](../open-questions.md)
