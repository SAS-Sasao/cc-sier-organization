# 07 — 共通トランザクションとサービス HUB・データ HUB（取引の洗い出し、同期 API、取引テーブルの汎化）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| ドキュメント種別 | アーキテクチャ（**比較の素案。方式は未決**） |
| 文書 ID | **AR-07** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・E-1・G-3 |
| 対象 | 複数のアプリにまたがる取引（トランザクション）を、共通化するものと個別アプリに残すものに分ける。リアルタイムが要る共通はサービス HUB、正式なデータはデータ HUB に置く構成と、同期 API の技術、取引テーブルの汎化の素案 |
| 更新 | 2026-12-16 夜: 持つ場所の 3 区分（サービス HUB だけ・両方・データ HUB だけ）、図 A-23 の組み直し、N26〜N29 を追加。2026-12-16 夕: オーナーのイメージ（サービス HUB = アプリ同士を直接つながずに共通を整理する中継点、データ HUB = 唯一の正式データ）を §5.0 に。同期 API の技術を §5.6、7W2H を項目（カラム）の整理に改め、取引テーブルの汎化を §6 に追加 |
| 関連 | [全体像](00-overview.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [データアーキテクチャ](04-data.md) / [AI 駆動開発の将来像](06-ai-driven-future.md) / [事前整理の計画](../pre-project-plan.md) / [未決事項台帳](../open-questions.md) |

---

## 0. 先に結論

1. **取引を 23 件洗い出しました**（§3）。**7W2H は取引の一覧表の列ではなく、取引テーブルの項目（カラム）を整理する枠に使います**（§1.2・§6。オーナー指定 2026-12-16 夕）。How much はお金、How はそれ以外の「どのくらい」（数量・時間）です
2. **仕分けの結果は、共通 6・共通の候補 3・個別 14 です**（個別のうち 1 件は他のアプリに出ない）。共通の 6 件は、[04](04-data.md) の共通トランザクション 4 件（在庫の移動・引当・ロット・伝票の連結）、在庫を**読む**側として分けた在庫の照会、[02](02-system.md) で同期 API にしていた採番です。**共通の候補 3 件のうち、与信と承認は 04 では個別**（P12 与信限度は販売、O15 承認経路は要判断で 04 の N3）でした。取引として見直すと複数のアプリが処理の途中で使うため、共通の候補に挙げ直しました。操作の記録は 04 の 63 件にありません
3. **リアルタイムかどうかは、許容する遅れの時間で線を引きます**（オーナー指定）。案として「即時（操作の応答の中・目安 1 秒）／分／時間／日次以降」の 4 段に分け、**即時の 7 件だけを同期 API** にします（§2）。線の位置は案で、決めていただく論点です（N20）
4. **オーナーのイメージ（12/16 夕〜夜）では、HUB は 2 つです**（§5.0・図 A-23）。データは「サービス HUB だけ」「両方」「データ HUB だけ」の 3 区分に分かれる想定です。
   - **サービス HUB**（SoE 側。SoE は筆者の解釈）: 各アプリは自分のデータを持つ。ただしアプリ同士を直接（P2P）つなぐとスパゲッティになるので、**複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**をここで整理し、アプリ同士はここを通してつなぐ。オーナーの言葉は「SCM 系の共通項目とトランザクション系の共通項目」で、どの取引を当てるかは筆者の当てはめ（§5.0）。即時の同期 API（§2）もここで受ける
   - **データ HUB**（SoR 側。同じく筆者の解釈）: マスタも取引も含めて、時間または日次で同期した**唯一の正式データ**
   
   以下の 2 案（§5.1〜§5.5）はこのイメージより前の整理です。**サービス HUB の作り方（1 つにまとめるか、サービスに分けるか）の比較**として読み替えます（§5.0）。
   案 A は今のマスタ管理ハブを広げる、案 B は共通ごとにサービスに分けて API の入口を置く。**規模・整合性・未決への依存では A、障害の影響の分け方・外部公開・変更のしやすさでは B が有利**です。**費用は試算していません**（動かすものの数からは A が小さい見込み）
5. **推すのは「A で始め、B に切り出せる形にしておく」折衷案です**（§5.4）。ただし**決めるのはオーナー**で、ご指定どおり**費用の試算（[事前整理の計画](../pre-project-plan.md) P3）の後**に決めていただく段取りです。全体図 A-01・A-03 の描き直しはその後にします（§7）
6. **同期 API の技術は、HTTPS + JSON（REST・契約は OpenAPI）と利用者の JWT を推します**（§5.6・図 A-21）。入口（自前・API Gateway・ALB）と実装の枠組みは未決です
7. **取引テーブルは「上ほど汎化、下ほど個別」の 3 段で揃えます**（§6・図 A-22）。汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く案を推します
8. **どちらの案でも、ハブ（入口）が止まると引当・与信を使う受注が止まります。** [02](02-system.md) §2 の「ハブが止まっても既存取引先の受注は続けられる」とどう両立させるかは、まだ決めていません（§5.5 の N25）

---

## 1. 何を整理するか

### 1.1 言葉の定義

| 言葉 | 本書での意味 |
|---|---|
| **共通トランザクション** | 2 つ以上のアプリが**書く**、または処理の途中で**最新の値を読む**取引。正本をどれか 1 つのアプリに置けない。**[04](04-data.md) §3.1 の定義（2 つ以上のアプリが書く）を広げています。** 04 §3.2 は照会だけのものを数えていませんが、本書は在庫の照会（TR-01）のように、処理の途中で最新の値が無いと進めないものも入れました |
| 個別トランザクション | 正本が発生元のアプリにある取引。他のアプリには、確定したあとで知らせる（§5.0 のデータ HUB との関係は N29 で決める） |
| **サービス HUB** | アプリ同士を直接つながずに済ませるための**中継点**（ハブ＆スポーク）。**複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**を整理して持ち、同期 API とアプリ間のイベントの通り道を受ける。ここまでが**オーナーのイメージ（12/16 夕）**。中身を在庫・引当・ロット・与信・採番・承認としたのは**筆者の当てはめ**（§5.0） |
| **データ HUB** | **唯一の正式データ**（SoR）。マスタも取引も、各アプリとサービス HUB から**時間または日次で同期**して持つ。**オーナーのイメージ 12/16 夕**。[02](02-system.md) §4 の L5「共通データ基盤（データハブ）」に当たると読む（未確認） |
| SoE / SoR | System of Engagement（利用者とのやりとりの系）/ System of Record（正式な記録の系）。オーナーの「SOE 系」をこう解釈した（未確認） |
| 同期 API | 呼んだ側が結果を待つ呼び出し。在庫の引当のように、答えが無いと操作が先に進めないもの |
| イベント | 確定した事実を後から知らせる仕組み。送る側は待たない（[02](02-system.md) §2） |

### 1.2 7W2H — 取引テーブルの項目（カラム）を整理する枠

**オーナー指定（2026-12-16 夕）**: 7W2H は取引の一覧表の列ではなく、**取引テーブルが持つ項目（カラム）の整理**に使います。
**How much はお金（金額）、How はそれ以外の「どのくらい」（数量・時間・件数）**と分けます。

| 項目 | 何の列か | 列の例 | 汎化した列（§6 の取引ヘッダ・明細） |
|---|---|---|---|
| Who | 誰が・誰と | 起票者・承認者・取引先・担当 | 当事者と役割（ヘッダ） |
| What | 何の | 品目・サービス・取引の種類 | 品目（明細）・種類（ヘッダ） |
| When | いつ | 発生日時・計上日・納期・基準日 | 日付の組（ヘッダ） |
| Where | どこで | 拠点・倉庫・店舗・チャネル | 場所（ヘッダ） |
| Why | なぜ | 取引の区分・理由・元の取引 | 事由と元の取引（ヘッダ。連結は X8） |
| **FromWhere** | どこから | 移動元の場所・支払元の口座・売り手 | 移動元（明細） |
| **ToWhere** | どこへ | 移動先の場所・入金先の口座・買い手 | 移動先（明細） |
| **How** | **どのくらい（お金以外）** | 数量・単位・時間（勤怠）・件数 | 量と単位（明細） |
| **How much** | **いくら（お金）** | 単価・金額・税・通貨 | 金額の組（明細） |

§3 の取引の一覧は、この枠を使わず「起こす人・対象・きっかけ・場所・目的・発生元・連携先・頻度」の言葉で書きます。

---

## 2. 時間で線を引く（案）

<!-- diagram:a-18 -->

<svg viewBox="0 0 1320 574" role="img" aria-label="取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）は在庫の照会・引当・移動・ロット、与信（候補）、採番、承認の受付（候補）で、同期 API。分は受注の確定・出荷の確定・伝票の連結・操作の記録（候補）でイベント。時間は請求・発注・受入・POS の売上・仕訳・入金・経費でイベント（会計へは仕訳ゲートウェイの 1 経路）。日次以降は製造原価・所要量計算・勤怠の締め・給与で、定時の処理・ファイルまたは締めのイベント。与信と承認は 04 では個別（P12）・要判断（N3）、操作の記録は 04 に無い候補。線 1〜3 の位置は案。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA180" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA181" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shA18" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--info)">どれだけ遅れてよいかで線を引く。操作の中で他アプリの最新の値が要るもの（即時）だけを同期 API にする</text>
  <rect x="20" y="36" width="330" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/><text x="185" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">即時</text><text x="185" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">操作の応答の中（目安 1 秒）</text>
  <rect x="360" y="36" width="300" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="510" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">分</text><text x="510" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">数分のうちに他で見えればよい</text>
  <rect x="670" y="36" width="300" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="820" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">時間</text><text x="820" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">当日のうちに</text>
  <rect x="980" y="36" width="320" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1140" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">日次以降</text><text x="1140" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">締め・計画の単位</text>
  <text x="350" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 1（案）</text>
  <text x="660" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 2（案）</text>
  <text x="970" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 3（案）</text>
  <rect x="30" y="110" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-01 在庫の照会</text><text x="185" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売・店舗・生産 → ハブ</text>
  <rect x="30" y="156" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-02 在庫の引当</text><text x="185" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">二重に約束しない</text>
  <rect x="30" y="202" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-03 在庫の移動</text><text x="185" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">出荷・受入・製造・販売</text>
  <rect x="30" y="248" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-04 ロット・シリアル</text><text x="185" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">移動と同じ記録に付く</text>
  <rect x="30" y="294" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="185" y="310.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-13 与信の確認・消費</text><text x="185" y="324.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">候補（04 では個別 P12）</text>
  <rect x="30" y="340" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="356.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-71 採番</text><text x="185" y="370.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">全社 ID・伝票番号</text>
  <rect x="30" y="386" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="185" y="402.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-72 承認の受付</text><text x="185" y="416.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">候補（04 では要判断 N3）</text>
  <rect x="370" y="110" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-10 受注の確定</text><text x="510" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 生産・連結</text>
  <rect x="370" y="156" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-11 出荷の確定</text><text x="510" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 会計・連結</text>
  <rect x="370" y="202" width="280" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-70 伝票の連結</text><text x="510" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">確定イベントから作る</text>
  <rect x="370" y="248" width="280" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="510" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-73 操作の記録</text><text x="510" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">共通の候補（04 に無い）</text>
  <rect x="680" y="110" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-12 請求</text><text x="820" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 会計</text>
  <rect x="680" y="156" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-20 発注</text><text x="820" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">購買 → 連結・会計</text>
  <rect x="680" y="202" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-21 受入</text><text x="820" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">購買 → 会計</text>
  <rect x="680" y="248" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-40 POS の売上</text><text x="820" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">店舗 → 会計（集計）</text>
  <rect x="680" y="294" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="310.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-60 仕訳の計上</text><text x="820" y="324.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">仕訳ゲートウェイ → 会計</text>
  <rect x="680" y="340" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="356.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-61 入金・消込</text><text x="820" y="370.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">会計 → 販売・与信</text>
  <rect x="680" y="386" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="402.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-62 経費精算</text><text x="820" y="416.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">経費 → 会計</text>
  <rect x="990" y="110" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-30 製造の実績（原価）</text><text x="1140" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">生産 → 会計</text>
  <rect x="990" y="156" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-31 所要量計算の結果</text><text x="1140" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">生産 → 購買</text>
  <rect x="990" y="202" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-50 勤怠の締め</text><text x="1140" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HCM の中（勤怠 → 給与）</text>
  <rect x="990" y="248" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-51 給与の確定</text><text x="1140" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HCM → 会計</text>
  <rect x="20" y="472" width="330" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/><text x="185" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">同期 API（参照・更新）</text><text x="185" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">サービス HUB／ハブが受ける</text>
  <rect x="360" y="472" width="300" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="510" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベント（確定のあと）</text><text x="510" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Outbox で送り、受け側で重複を除く</text>
  <rect x="670" y="472" width="300" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="820" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベント</text><text x="820" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">会計へは仕訳ゲートウェイの 1 経路（02 規則 1）</text>
  <rect x="980" y="472" width="320" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="1140" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">定時の処理・ファイル／締めのイベント</text><text x="1140" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">件数と合計を照合する</text>
  <text x="20" y="461.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">方式</text>
  <rect x="20" y="538" width="274" height="24" rx="2.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="157" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">共通（ハブ／サービス HUB が正本）</text>
  <rect x="310" y="538" width="274" height="24" rx="2.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="447" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">共通の候補（04 では個別・要判断、または無い）</text>
  <rect x="600" y="538" width="274" height="24" rx="2.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="737" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">個別（正本は発生元のアプリ）</text>
  <text x="900" y="553.4" text-anchor="start" font-size="9.5" fill="var(--muted)">個別のみ（他アプリに出ない）: TR-52 評価。線の位置と各取引の置き場所は案（N20）</text>
  <path d="M185,426 L185,472" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA180)"/>
  <path d="M510,288 L510,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
  <path d="M820,426 L820,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
  <path d="M1140,288 L1140,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
</svg>

<!-- /diagram:a-18 -->

| 段 | 許容する遅れ | 例 | 方式 |
|---|---|---|---|
| **即時** | **操作の応答の中**（目安 1 秒）。他のアプリの最新の値が無いと、操作が先に進めないか、二重に約束してしまう | 在庫の引当、与信の確認、採番 | **同期 API**（サービス HUB が受ける） |
| 分 | 数分のうちに他で見えればよい | 受注の確定を生産が見る、伝票の連結 | イベント（確定のあと。Outbox で送る） |
| 時間 | 当日のうちに | 請求・仕訳・入金 | イベント（会計へは仕訳ゲートウェイの 1 経路。[02](02-system.md) §2.1 規則 1） |
| 日次以降 | 締め・計画の単位 | 勤怠の締め、給与、製造原価、所要量計算 | 定時の処理・ファイル（件数と合計を照合）、または締めのイベント（会計へは仕訳ゲートウェイ経由） |

**線は 3 本です。** 線 1（即時と分の間）が「同期 API にするかどうか」を分け、線 2・線 3 は使うイベントの種類と監視のしかたを分けます。

> **「1 秒」「数分」は案です。** 画面の応答として待てる長さを目安にしたもので、業務側の要求として確かめていません（N20）。
> **線 1 を緩める（「数分」も同期 API にする）と、同期 API の数と、ハブが止まったときに止まる操作が増えます。**

---

## 3. 取引の一覧

アプリの範囲は [00](00-overview.md) §3 の製品構成（ERP = 販売・生産・店舗、HCM、両者が共有する MDM）に、**未決の購買（Q-31）と会計・経費（Q-39）を仮に入れた**ものです。

### 3.1 起こす人・対象・きっかけ・場所・目的

| ID | 取引 | 起こす人 | 対象 | きっかけ | 場所 | 目的 |
|---|---|---|---|---|---|---|
| TR-01 | 在庫の照会 | 営業・店舗スタッフ・生産計画 | 品目 × 場所の利用できる数（在庫 − 引当） | 受注入力・接客・計画のたび | 本社・店舗・EC（想定） | 約束できる数を知る |
| TR-02 | 在庫の引当 | 営業・店舗スタッフ・生産計画 | 受注・取り置き・製造指図に在庫を割り当てる | 受注・指図の確定時 | 本社・店舗・工場 | 同じ在庫を二重に約束しない |
| TR-03 | 在庫の移動 | 倉庫・店舗・製造現場 | 入庫・出庫・移動・棚卸の差異 | 出荷・受入・製造・販売・棚卸のたび | 倉庫・店舗・工場 | 残高を 1 つに保つ |
| TR-04 | ロット・シリアルの記録 | 倉庫・製造現場 | 受入・製造で付く番号と、どの移動に付いたか | 受入・製造のたび | 倉庫・工場 | 回収・品質問題で辿る |
| TR-10 | 受注の確定 | 営業・顧客（EC） | 受注明細 | 受注のたび | 本社・EC | 売る約束を記録する |
| TR-11 | 出荷の確定 | 倉庫 | 出荷明細 | 出荷のたび | 倉庫 | 売上計上の起点 |
| TR-12 | 請求 | 経理・営業事務 | 請求書・売掛 | 締め日 | 本社 | 代金を受け取る |
| TR-13 | 与信の確認・消費 | 営業 | 取引先ごとの与信枠の残り | 受注のたび（入金で戻る） | 本社 | 枠を超えて売らない |
| TR-20 | 発注 | 購買担当 | 発注明細 | 所要・補充のたび | 本社 | 仕入先に頼む |
| TR-21 | 受入 | 倉庫 | 受入明細 | 入荷のたび | 倉庫 | 受け取りと検収 |
| TR-30 | 製造の実績（原価） | 製造現場 | 指図ごとの完成数・使った部材 | 工程の完了のたび（原価は締め） | 工場 | 原価と在庫を確定する |
| TR-31 | 所要量計算の結果 | 生産計画 | 発注・製造の提案 | 日次・週次 | 本社 | 足りない部材を先に手当てする |
| TR-40 | POS の売上 | 店舗スタッフ・顧客 | レシートの明細 | レジのたび | 店舗 | 店舗の売上を記録する |
| TR-50 | 勤怠の締め | 従業員・労務担当 | 勤務実績・残業・休暇 | 月次の締め | 全拠点 | 給与を計算する |
| TR-51 | 給与の確定 | 労務担当 | 給与・法定福利費 | 月次 | 本社 | 人件費を会計に載せる |
| TR-52 | 評価 | 上長・人事 | 評価結果 | 期ごと | 全拠点 | 処遇を決める |
| TR-60 | 仕訳の計上 | 会計（自動）・経理 | 仕訳 | 各アプリの確定を受けて | 本社 | 帳簿をつける |
| TR-61 | 入金・消込 | 経理 | 入金と請求の突き合わせ | 入金のたび | 本社 | 売掛を消す |
| TR-62 | 経費精算 | 従業員 | 経費の申請・精算 | 随時 | 全拠点 | 立替を払う |
| TR-70 | 伝票の連結 | 自動 | 元の伝票 ↔ 先の伝票 | 確定イベントのたび | — | 受注から仕訳まで辿る |
| TR-71 | 採番 | 自動 | 全社 ID・伝票番号 | 登録のたび | — | 番号を重複させない |
| TR-72 | 承認の受付 | 申請者・承認者 | 申請と承認経路（組織から決まる） | 申請のたび | 全拠点 | 職務分離・統制 |
| TR-73 | 操作の記録 | 自動 | 誰が・いつ・何をしたか | 操作のたび | — | 監査・電子帳簿保存法の訂正削除履歴 |

### 3.2 発生元・連携先・頻度と判定

| ID | 発生元 | 連携先 | 記録と連携のしかた | 頻度 | 許容する遅れ | 区分 | 方式 |
|---|---|---|---|---|---|---|---|
| TR-01 | 販売・店舗・生産 | ハブ（在庫） | 参照 | 多い（書き込みより多い） | **即時** | 共通（04 の I13 を読む） | **同期 API（参照）**。02 §3 の段階 1 では `hub` スキーマの直接読みでもよい（どちらにするかは Q-33） |
| TR-02 | 販売・店舗・生産 | ハブ（在庫） | 更新 | 多い。人気の品目に同時に集中 | **即時** | 共通（I14。置き場所は 04 の N5 で未決。本書はハブに置く前提） | **同期 API（更新）** |
| TR-03 | 販売・購買・生産・店舗 | ハブ（在庫） | 追記のみ（[04](04-data.md) §5.3） | 多い | **即時** | 共通（I13） | **同期 API（記録）** |
| TR-04 | 購買・生産 | ハブ（在庫） | 追記（TR-03 と同じ記録に付ける） | 中 | **即時** | 共通（I4・仮） | **同期 API（記録）** |
| TR-10 | 販売 | 生産（計画）・ハブ（連結） | 販売に記録し、確定をイベントで出す | 多い | 分 | 個別（P15） | イベント |
| TR-11 | 販売 | 会計・ハブ（連結）。在庫は TR-03 | 同上 | 多い | 分 | 個別（P15） | イベント |
| TR-12 | 販売 | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別（P15） | イベント |
| TR-13 | 販売（使う）・会計（入金で戻す。TR-61） | ハブ（与信） | 使うときは同期で更新、戻すときは入金のイベント | 中 | **即時**（使うとき） | **共通の候補**（04 では P12 与信限度が個別・販売） | **同期 API（更新）** |
| TR-20 | 購買 | ハブ（連結）・会計 | 購買に記録し、確定をイベントで出す | 中 | 時間 | 個別（P16） | イベント |
| TR-21 | 購買 | 会計。在庫は TR-03 | 同上 | 中 | 時間 | 個別（P16） | イベント |
| TR-30 | 生産 | 会計。引当・在庫は TR-02・TR-03 | 原価は締めでイベント | 中 | 日次以降 | 個別（I15） | イベント（締め） |
| TR-31 | 生産 | 購買 | 定時の処理で渡す | 少（まとめて） | 日次以降 | 個別 | 定時の処理 |
| TR-40 | 店舗 | 会計（集計）。在庫は TR-03 | 店舗に記録し、集計をイベントで出す | 多い | 時間 | 個別（I16） | イベント |
| TR-50 | HCM（勤怠） | HCM（給与） | 締めで渡す | 中 | 日次以降 | 個別（O18。HCM の中） | 定時の処理 |
| TR-51 | HCM | 会計 | 仕訳ゲートウェイ経由 | 少 | 日次以降 | 個別（O18） | イベント |
| TR-52 | HCM | 出ない | HCM の中 | 少 | — | 個別のみ | — |
| TR-60 | 仕訳ゲートウェイ | 会計 | イベントを受けて記録（[02](02-system.md) §2.1 規則 1） | 多い | 時間 | 個別（X12） | イベント |
| TR-61 | 会計 | 販売（請求の状態）・ハブ（与信を戻す） | 確定をイベントで出す | 中 | 時間 | 個別 | イベント |
| TR-62 | 経費（Q-39） | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別 | イベント |
| TR-70 | 全アプリ | ハブ（連結） | 確定イベントから作る（追記のみ） | 多い | 分 | 共通（X8） | イベント |
| TR-71 | 全アプリ | ハブ | 更新 | 多い | **即時** | 共通（[02](02-system.md) §2） | **同期 API** |
| TR-72 | 全アプリ | ハブ（承認） | 更新 | 中 | **即時**（受付） | **共通の候補**（04 では O15 承認経路が要判断。N3） | **同期 API** |
| TR-73 | 全アプリ | ハブ（記録） | 追記 | 多い | 分 | **共通の候補（04 に無い）** | イベント |

> **「頻度」の多い／中／少は、業務の性質からの想定です。** テナントあたりの件数・ピーク時の同時実行数は確かめていません。同期 API の性能の要求は、この数で決まります。

---

## 4. 仕分けの結果

| 区分 | 件数 | ID | 方式 |
|---|---|---|---|
| **共通** | **6** | TR-01〜04、TR-70、TR-71 | 即時の 5 件は同期 API、TR-70 はイベント |
| **共通の候補** | **3** | TR-13 与信、TR-72 承認、TR-73 操作の記録 | 即時の 2 件は同期 API、TR-73 はイベント |
| 個別（連携あり） | 13 | TR-10〜12、TR-20・21、TR-30・31、TR-40、TR-50・51、TR-60〜62 | イベント 11、定時の処理 2 |
| 個別のみ | 1 | TR-52 | — |
| **計** | **23** | | **同期 API 7 / イベント 13 / 定時の処理 2 / なし 1** |

**04 との違い**

| 04 での扱い | 本書での扱い | 理由 |
|---|---|---|
| 共通トランザクション 4 件（I4・I13・I14・X8） | そのまま共通（TR-02〜04、TR-70）。I13 を「読む」側を TR-01 として分けた | 参照と更新で、API の性質（性能・止まったときの影響）が違うため |
| 採番は 02 §2 の同期 API | 共通（TR-71） | 04 の表はエンティティの一覧で、採番は取引の側で拾った |
| P12 与信限度は個別（販売。会計は読むだけ） | **与信の消費（使った額）を共通の候補に**（TR-13） | 限度額（ルール）は販売が決めるが、使った額は受注（販売）で増え、入金（会計）で減る。**会計が「読むだけ」という 04 の判定と食い違う**ため、限度と消費を分けて持つかを N22 で決める |
| O15 承認経路は個別（要判断。N3） | 承認の受付を共通の候補に（TR-72） | 04 の N3（共通の承認の仕組みを作るか）と同じ問い。**N3 で決める**（本書では新しい論点を立てない） |
| — | 操作の記録を共通の候補に（TR-73） | 04 の 63 件に無い。監査と電子帳簿保存法の訂正削除履歴で、全アプリが書く（N22） |

**会計へ渡す取引はすべてイベントです。** 仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路という [02](02-system.md) §2.1 規則 1 を変えていません。

---

## 5. サービス HUB とデータ HUB

### 5.0 オーナーのイメージ（2026-12-16 夕）— 2 つの HUB

**図 A-23** サービス HUB とデータ HUB

<!-- diagram:a-23 -->

<svg viewBox="0 0 1400 914" role="img" aria-label="サービス HUB とデータ HUB のオーナーのイメージ。利用者と外部は業務アプリ（販売・生産・店舗・購買・HCM・会計と経費）を使い、各アプリは自分のデータを持つ（正本の扱いは N29）が、アプリ同士は直接つながない。サービス HUB は複数のアプリが使い、アプリごとに持つと絡まる共通を整理する中継点で、筆者の当てはめでは SCM の共通（在庫の照会・引当・在庫の移動・ロット）と取引の共通（与信・採番・承認の受付）、アプリ間の中継を持ち、同期 API で呼ばれる。会計・経費は同期 API を呼ばず、仕訳ゲートウェイからイベントで仕訳を受ける。確定した取引とサービス HUB の結果は、イベントと定時の同期で時間または日次にデータ HUB へ送られる。データ HUB はマスタ（MDM）・トランザクション・伝票の連結・履歴を持つ唯一の正式データで、マスタを各アプリへ配信し、分析・AI・BI が読む。下段は持つ場所の 3 区分の案で、サービス HUB だけ（採番の連番・冪等キー・流量と認可の状態・中継の送り状態）、両方（在庫の数・引当・ロット・与信の残り・承認の途中。いまの値はサービス HUB、正式はデータ HUB）、データ HUB だけ（マスタのゴールデン・個別アプリの確定取引・伝票の連結・操作の記録・履歴・残高の集計）。右上は 6 アプリを直接つなぐと 15 本、サービス HUB を通すと 6 本という比較。SoE と SoR はオーナーの言葉からの解釈。" style="width:100%;height:auto;min-width:min(100%,1148px);max-width:1400px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA230" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9534f"/></marker>
  <marker id="arA231" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA232" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA233" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA234" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA23" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-23 サービス HUB とデータ HUB（オーナーのイメージ 2026-12-16）— アプリ同士は直接つながずサービス HUB で整理し、正式なデータはデータ HUB に 1 つ</text>
  <rect x="20" y="36" width="130" height="56" rx="5.6" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/><g transform="translate(74,43) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="85" y="68.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">利用者・外部</text><text x="85" y="82.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoE のチャネル</text>
  <rect x="170" y="40" width="296" height="48" rx="4.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(177,54) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="204" y="60.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">社員・店舗・倉庫</text><text x="204" y="74.4" text-anchor="start" font-size="9.2" fill="var(--muted)">画面（TypeScript）</text>
  <rect x="486" y="40" width="296" height="48" rx="4.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(493,54) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="520" y="60.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">顧客</text><text x="520" y="74.4" text-anchor="start" font-size="9.2" fill="var(--muted)">EC・店頭</text>
  <rect x="802" y="40" width="296" height="48" rx="4.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(809,54) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="836" y="60.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">外部</text><text x="836" y="74.4" text-anchor="start" font-size="9.2" fill="var(--muted)">アドオン・他社の API</text>
  <rect x="20" y="112" width="130" height="92" rx="9.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8"/><g transform="translate(74,119) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="85" y="180.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">業務アプリ</text><text x="85" y="194.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引が起きる場所</text>
  <rect x="170" y="112" width="930" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="180" y="127.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ — それぞれ自分のデータを持つ（正本の扱いは N29）。アプリ同士は直接つながない</text>
  <rect x="180" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA23)"/><text x="251.667" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">販売</text><text x="251.667" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Python</text>
  <rect x="333.333" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA23)"/><text x="405" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">生産</text><text x="405" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Java（仮置き）</text>
  <rect x="486.667" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA23)"/><text x="558.333" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">店舗</text><text x="558.333" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Q-31</text>
  <rect x="640" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA23)"/><text x="711.667" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">購買</text><text x="711.667" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Q-31</text>
  <rect x="793.333" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA23)"/><text x="865" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">HCM</text><text x="865" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">既存</text>
  <rect x="946.667" y="138" width="143.333" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA23)"/><text x="1018.33" y="161.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">会計・経費</text><text x="1018.33" y="175.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Q-39・イベントで受ける</text>
  <rect x="20" y="244" width="130" height="206" rx="12" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.8"/><g transform="translate(74,251) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="85" y="412.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">サービス HUB</text><text x="85" y="426.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoE 側</text><text x="85" y="440.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">共通の整理と中継</text>
  <rect x="170" y="244" width="930" height="206" rx="6.18" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="180" y="260.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--accent2)">サービス HUB — 複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通を整理する。アプリ同士はここを通してつなぐ</text>
  <text x="257.667" y="226.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">同期 API（A-21）</text>
  <rect x="180" y="272" width="470" height="88" rx="2.64" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="188" y="285.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">SoE・SCM の共通（在庫まわり）</text>
  <rect x="188" y="296" width="107" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(195,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="222" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">在庫の照会</text><text x="222" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-01</text>
  <rect x="303" y="296" width="107" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(310,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="337" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">引当</text><text x="337" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-02</text>
  <rect x="418" y="296" width="107" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(425,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="452" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">在庫の移動</text><text x="452" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-03</text>
  <rect x="533" y="296" width="107" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(540,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 5.5C3 3.6 7 2.5 12 2.5s9 1.1 9 3l-2.3 14.6c-.3 1.3-3.2 2.2-6.7 2.2s-6.4-.9-6.7-2.2z"/></g><text x="567" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ロット</text><text x="567" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-04</text>
  <rect x="662" y="272" width="428" height="88" rx="2.64" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="670" y="285.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取引の共通</text>
  <rect x="670" y="296" width="138" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA23)"/><g transform="translate(677,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="704" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">与信</text><text x="704" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-13・候補</text>
  <rect x="816" y="296" width="138" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(823,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="850" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">採番</text><text x="850" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-71</text>
  <rect x="962" y="296" width="138" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA23)"/><g transform="translate(969,313) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="996" y="320.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">承認の受付</text><text x="996" y="332.9" text-anchor="start" font-size="8.7" fill="var(--muted)">TR-72・候補</text>
  <rect x="180" y="368" width="910" height="44" rx="4.4" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(187,380) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="214" y="387.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">アプリ間の中継</text><text x="214" y="399.9" text-anchor="start" font-size="8.7" fill="var(--muted)">同期 API の入口（A-21）と、アプリ → アプリのイベントの通り道。P2P でつながないための線の集約点</text>
  <text x="180" y="436.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">アプリの確定した取引と、サービス HUB の結果（引当・移動など）はデータ HUB へ</text>
  <rect x="20" y="486" width="130" height="70" rx="7" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/><g transform="translate(74,493) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="85" y="518.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">同期</text><text x="85" y="532.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">時間・日次</text><text x="85" y="546.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">（分の遅れは別）</text>
  <rect x="170" y="486" width="930" height="70" rx="7" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(177,511) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="204" y="511.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">確定した取引とマスタの変更を送る</text><text x="204" y="524.6" text-anchor="start" font-size="9.2" fill="var(--muted)">イベント（Outbox）と定時の同期。間隔は N27（時間・日次）。会計へは仕訳ゲートウェイの 1 経路（02 規則 1）</text><text x="204" y="538.2" text-anchor="start" font-size="9.2" fill="var(--muted)">伝票の連結 TR-70・操作の記録 TR-73 は分の遅れ（置き場所は §5.0）</text>
  <text x="1035" y="232.2" text-anchor="middle" font-size="9" font-weight="700" fill="var(--warn)">仕訳（仕訳ゲートウェイ）</text>
  <rect x="20" y="592" width="130" height="134" rx="12" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/><g transform="translate(74,599) scale(0.916667,0.916667) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="85" y="688.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">データ HUB</text><text x="85" y="702.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoR</text><text x="85" y="716.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">唯一の正式データ</text>
  <rect x="170" y="592" width="930" height="134" rx="4.02" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="180" y="608.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--ok)">データ HUB — マスタも取引も、時間または日次で同期した「正式なデータ」を 1 つだけ持つ</text>
  <rect x="180" y="622" width="220" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(187,645) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="214" y="645.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">マスタ（MDM）</text><text x="214" y="658.4" text-anchor="start" font-size="8.7" fill="var(--muted)">ゴールデン 23・共通コード 14</text><text x="214" y="671.3" text-anchor="start" font-size="8.7" fill="var(--muted)">登録の場所は N26</text>
  <rect x="410" y="622" width="220" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(417,645) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="444" y="645.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">トランザクション</text><text x="444" y="658.4" text-anchor="start" font-size="8.7" fill="var(--muted)">全アプリの確定取引と</text><text x="444" y="671.3" text-anchor="start" font-size="8.7" fill="var(--muted)">サービス HUB の結果</text>
  <rect x="640" y="622" width="220" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(647,645) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="674" y="645.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">伝票の連結</text><text x="674" y="658.4" text-anchor="start" font-size="8.7" fill="var(--muted)">元の取引 ↔ 先の取引</text><text x="674" y="671.3" text-anchor="start" font-size="8.7" fill="var(--muted)">（X8）</text>
  <rect x="870" y="622" width="220" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(877,645) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="904" y="645.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">履歴</text><text x="904" y="658.4" text-anchor="start" font-size="8.7" fill="var(--muted)">追記のみ・基準日で引ける</text><text x="904" y="671.3" text-anchor="start" font-size="8.7" fill="var(--muted)">訂正・削除の記録</text>
  <text x="180" y="712.4" text-anchor="start" font-size="9.5" fill="var(--ok)">置き場所（同じ Aurora の別スキーマか、別の DB か）は N27</text>
  <text x="20" y="472.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--ok)">マスタの配信（読むだけ）</text>
  <rect x="1130" y="304" width="250" height="70" rx="7" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA23)"/><text x="1255" y="329.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SoE（つながりの系）</text><text x="1255" y="342.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">利用者の操作に応える側</text><text x="1255" y="356.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">速さ・止まらないこと</text>
  <text x="1255" y="47.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">6 アプリをつなぐ線の数</text>
  <ellipse cx="1190" cy="82" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1150.16" cy="105" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1150.16" cy="151" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1190" cy="174" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1229.84" cy="151" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1229.84" cy="105" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <text x="1190" y="197.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">直接（P2P）: 15 本</text>
  <ellipse cx="1320" cy="82" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1280.16" cy="105" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1280.16" cy="151" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1320" cy="174" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1359.84" cy="151" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1359.84" cy="105" rx="7" ry="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/>
  <ellipse cx="1320" cy="128" rx="11" ry="11" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="2"/>
  <text x="1320" y="197.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">サービス HUB: 6 本</text>
  <rect x="1130" y="598" width="250" height="62" rx="6.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><text x="1255" y="619.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SoR（記録の系）</text><text x="1255" y="632.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">正式な記録を持つ側</text><text x="1255" y="646.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">正しさ・1 つであること</text>
  <rect x="1130" y="668" width="250" height="52" rx="5.2" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(1137,684) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1164" y="690.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">分析・AI・BI</text><text x="1164" y="704.4" text-anchor="start" font-size="9.2" fill="var(--muted)">データ HUB を読む（L6）</text>
  <rect x="20" y="750" width="130" height="104" rx="10.4" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.8"/><g transform="translate(74,757) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="85" y="830.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">持つ場所</text><text x="85" y="844.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">3 区分（案）</text>
  <rect x="170" y="750" width="392" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="2" filter="url(#shA23)"/><text x="182" y="786.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">サービス HUB だけ</text><text x="182" y="799.0" text-anchor="start" font-size="8.7" fill="var(--muted)">採番の連番・冪等キー・流量と認可の状態</text><text x="182" y="811.9" text-anchor="start" font-size="8.7" fill="var(--muted)">イベントの中継の送り状態（Outbox）</text><text x="182" y="824.8" text-anchor="start" font-size="8.7" fill="var(--muted)">業務の記録ではない、動かすための状態</text>
  <rect x="574" y="750" width="392" height="104" rx="10.4" fill="color-mix(in srgb,#5b6ea8 18%,var(--bg2))" stroke="#5b6ea8" stroke-width="2" filter="url(#shA23)"/><text x="586" y="786.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">両方（いまの値はサービス HUB、正式はデータ HUB）</text><text x="586" y="799.0" text-anchor="start" font-size="8.7" fill="var(--muted)">在庫の数・引当・ロット・与信の残り・承認の途中</text><text x="586" y="811.9" text-anchor="start" font-size="8.7" fill="var(--muted)">即時に読み書きし、確定分を時間・日次で同期</text><text x="586" y="824.8" text-anchor="start" font-size="8.7" fill="var(--muted)">食い違ったときの正と突き合わせは N28</text>
  <rect x="978" y="750" width="392" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shA23)"/><text x="990" y="786.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">データ HUB だけ</text><text x="990" y="799.0" text-anchor="start" font-size="8.7" fill="var(--muted)">マスタのゴールデン・個別アプリの確定取引</text><text x="990" y="811.9" text-anchor="start" font-size="8.7" fill="var(--muted)">伝票の連結・操作の記録・履歴・残高の集計</text><text x="990" y="824.8" text-anchor="start" font-size="8.7" fill="var(--muted)">即時には要らない正式な記録</text>
  <text x="20" y="878.6" text-anchor="start" font-size="10" fill="var(--muted)">青の太線 = 同期 API（即時）　橙 = 確定した取引の同期（イベント・定時）と仕訳　緑の点線 = マスタの配信　点線の箱 = 候補・未決</text>
  <text x="20" y="898.6" text-anchor="start" font-size="10" fill="var(--muted)">3 区分はオーナーの想定。各区分の中身と共通の中身（在庫・引当など）は筆者の当てはめ。SoE / SoR は「SOE 系」からの解釈（未確認）。線の数は n(n−1)/2 と n の比較</text>
  <path d="M318,88 L318,116" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA234)"/>
  <path d="M634,88 L634,116" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA234)"/>
  <path d="M950,88 L950,116" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA234)"/>
  <path d="M251.667,192 L251.667,248" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA232)"/>
  <path d="M405,192 L405,248" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA232)"/>
  <path d="M558.333,192 L558.333,248" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA232)"/>
  <path d="M711.667,192 L711.667,248" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA232)"/>
  <path d="M865,192 L865,248" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA232)"/>
  <path d="M390,442 L390,486" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA234)"/>
  <path d="M1100,521 L1114,521 L1114,165 L1090,165" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA234)"/>
  <path d="M635,556 L635,596" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA234)"/>
  <path d="M180,605 L160,605 L160,124 L180,124" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA233)"/>
  <path d="M1190,82 L1150.16,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,82 L1150.16,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,82 L1190,174" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,82 L1229.84,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,82 L1229.84,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,105 L1150.16,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,105 L1190,174" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,105 L1229.84,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,105 L1229.84,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,151 L1190,174" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,151 L1229.84,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1150.16,151 L1229.84,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,174 L1229.84,151" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1190,174 L1229.84,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1229.84,151 L1229.84,105" fill="none" stroke="#d9534f" stroke-width="1.1"/>
  <path d="M1320,82 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1280.16,105 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1280.16,151 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1320,174 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1359.84,151 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1359.84,105 L1320,128" fill="none" stroke="var(--accent2)" stroke-width="1.4"/>
  <path d="M1090,692 L1130,692" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA233)"/>
</svg>

<!-- /diagram:a-23 -->

| | サービス HUB | データ HUB |
|---|---|---|
| ねらい | アプリ同士を**直接（P2P）つながない**。つなぐとスパゲッティになる | 正式なデータを**1 つ**にする |
| 系（筆者の解釈） | SoE（利用者の操作に応える側。速さ・止まらないこと） | SoR（正式な記録の側。正しさ・1 つであること） |
| 持つもの | 複数のアプリが使い、アプリごとに持つと**項目が増える・複雑になる・食い違う**共通（オーナー: 「SCM 系の共通項目とトランザクション系の共通項目」）。**筆者の当てはめ**: SCM の共通 = 在庫の照会・引当・在庫の移動・ロット、取引の共通 = 与信・採番・承認の受付 | **マスタ（MDM のゴールデン）と取引の両方**。全アプリの確定した取引と、サービス HUB の結果 |
| アプリとの関係 | アプリは自分のデータを持ったまま、共通の部分だけをサービス HUB に聞く・書く | アプリとサービス HUB から、**時間または日次で同期**して受け取る。マスタは配信する |
| 時間 | 即時（同期 API。§2 の線 1）と、アプリ間のイベントの中継 | 時間・日次（間隔は N27） |
| 技術 | 同期 API は §5.6・図 A-21 | Aurora PostgreSQL の想定（筆者の仮置き。03 の DB に合わせた）。同じ DB の別スキーマか、別の DB かは N27 |

**どちらの HUB で持つか — 3 区分**（オーナーの想定 12/16 夜。各区分に何を入れるかは筆者の案）

| 区分 | 何を持つか（案） | 理由 |
|---|---|---|
| **サービス HUB だけ** | 採番の連番、冪等キー、流量の制御と認可の状態、イベントの中継の送り状態（Outbox） | 業務の記録ではなく、サービス HUB を動かすための状態。正式なデータとして残す意味が薄い |
| **両方** | 在庫の数・引当・ロット・与信の残り・承認の途中（§4 の共通・共通の候補のうち、在庫の照会・引当・移動・ロット・与信・承認。採番・伝票の連結・操作の記録は別の区分） | **いまの値（即時に読み書きする値）はサービス HUB、正式な記録はデータ HUB**。確定した分を時間または日次でデータ HUB へ同期する |
| **データ HUB だけ** | マスタのゴールデン（[04](04-data.md) の 23 件）・共通コード、個別アプリの確定した取引（受注・出荷・請求・仕訳・給与・勤怠・POS など）、伝票の連結（TR-70）、操作の記録（TR-73）、履歴、残高の集計 | 即時には要らない正式な記録。アプリ同士で即時にやりとりしないもの |

**「両方」で持つものは、同期の間はサービス HUB の値のほうが新しくなります。** データ HUB を「唯一の正式データ」とするなら、**どの時点の値を正とするか**（同期が済んだ時点の値か）と、**食い違ったときの突き合わせ**（在庫の棚卸しのように差を出して直すか）を決める必要があります（N28）。
マスタは「データ HUB だけ」に置き、サービス HUB とアプリへは配信する案にしましたが、サービス HUB が品目・取引先を即時に引く必要があるため、**写しを持つなら「両方」に移ります**（N26 と一緒に決める）。

**「ハブ」という言葉の対応**: §2〜§4・§6 と図 A-16〜A-18・A-22 の「ハブ」「`hub`」は、[03](03-infrastructure.md) §4.1 の `hub` スキーマ（今のマスタ管理ハブ）を指します。`hub` にはマスタ（本節ではデータ HUB）と在庫の移動・残高（本節では両方）が同居しており、本節のイメージではサービス HUB とデータ HUB に分かれます。どう分けるかは N27 です。

**前の整理との違い（読み替え）**

1. **サービス HUB に入れる基準**を、「即時かどうか」（§2）から「**直接つなぐと絡まるかどうか**」に広げます。§4 の仕分け（共通 6・候補 3）は、両方の基準で同じ結果になると見ています（共通の 6 件はどれも複数のアプリが書くか、途中で読む）。基準を変えて結果が変わる取引があるかは確かめていません
2. **§5.1〜§5.5 の 2 案は、サービス HUB の作り方の比較**として残します。案 A は「サービス HUB を 1 つのサービスにまとめる」、案 B は「共通ごとにサービスに分け、入口を置く」と読み替えます
3. **案 A は「マスタ管理ハブを広げる」でした。** このイメージでは、**マスタの正式なデータはデータ HUB** に置きます。マスタを**登録・変更する場所**（データ HUB で登録して配信するか、サービス HUB で受けてデータ HUB に同期するか）は決まっていません（N26）
4. [02](02-system.md) の「マスタはデータハブ方式」と §4 の L5「共通データ基盤（データハブ）」は、本節のデータ HUB に当たると読んでいます（未確認）。**02 も §1・§5 で、確定した取引の結果（受注明細 ID・数量・製造指図 ID・仕訳 ID など）の正規化コピーをハブに持たせています。** 本節で変わるのは、それを**時間・日次で同期した「唯一の正式データ」と位置づけ、マスタと取引の全件を持たせる**点です。02 §1 の「業務トランザクションの正本は各モジュール」との関係は N29 で決めます
5. 伝票の連結（TR-70）と操作の記録（TR-73）は分の遅れでよい共通です（§2）。**サービス HUB で受けるか、データ HUB に直接送るか**は決めていません（N27）

**なぜ 2 つに分けるのか（筆者の理解）**: SoE は止まらないこと、SoR は正しく 1 つであることが要求の中心で、求めるものが違います。同じ DB に置けば作りは小さく、別に置けば片方の負荷や障害がもう片方に響きにくくなります。どちらにするかは N27 で、**費用は試算していません**。


### 5.1 （サービス HUB の作り方）案 A — 今のハブを広げる

<!-- diagram:a-16 -->

<svg viewBox="0 0 1320 694" role="img" aria-label="案 A 今のハブを広げる。利用者は画面から業務アプリ（販売・生産・店舗・購買・HCM・会計と経費）を使う。販売・生産・店舗・購買は同期 API でハブサービスの共通トランザクションのモジュール（在庫の照会・引当・移動・ロット、与信は候補）を呼び、HCM は発令でマスタを更新し、仕訳ゲートウェイはイベントで会計へ仕訳を渡す。ハブには採番・伝票の連結・承認（候補）・操作の記録（候補）・イベントの送り出しもある。デプロイは 1 つで、Aurora の 1 クラスタにハブとアプリのスキーマが同居し、ハブの中（在庫・引当・与信）は 1 トランザクションにできるが、受注と引当は別のトランザクション。ハブが止まると登録・変更（採番・引当・移動・与信）と、それを使う受注が止まる。段階 1 の照会は hub の直接読みで続く。外部向けの入口は未整理。同期 API は HTTPS と JSON（REST）、契約は OpenAPI、利用者の JWT（Cognito）。ハブは Python と ASGI で ECS Fargate に置く仮置き。スキーマは hub・sales・production・hcm・accounting で、店舗・購買は未割当。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA160" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--border2)"/></marker>
  <marker id="arA161" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA162" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA163" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA16" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--info)">案 A — 今のハブを広げる: マスタ管理ハブ 1 つが、共通トランザクションの API も受け持つ</text>
  <rect x="20" y="40" width="150" height="56" rx="5.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA16)"/><g transform="translate(27,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="56" y="64.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">利用者</text><text x="56" y="78.9" text-anchor="start" font-size="9.7" fill="var(--muted)">社員・店舗・倉庫</text>
  <rect x="20" y="250" width="150" height="76" rx="7.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA16)"/><text x="95" y="277.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">外部</text><text x="95" y="291.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">顧客のアドオン・</text><text x="95" y="306.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">他社のシステム</text>
  <rect x="180" y="106" width="1090" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="190" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="270" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">販売管理</text><text x="270" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ベータ版あり</text>
  <rect x="374" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="454" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">生産管理</text><text x="454" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">PoC</text>
  <rect x="558" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="638" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">店舗管理</text><text x="638" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">既存は未確認</text>
  <rect x="742" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="822" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">購買</text><text x="822" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">対象か Q-31</text>
  <rect x="926" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="1006" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">HCM</text><text x="1006" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ほぼ完成</text>
  <rect x="1110" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA16)"/><text x="1190" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">会計・経費</text><text x="1190" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">どこに入るか Q-39</text>
  <text x="120" y="108.4" text-anchor="start" font-size="9.5" fill="var(--warn)">画面</text>
  <rect x="20" y="122" width="150" height="112" rx="11.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8" filter="url(#shA16)"/><text x="95" y="155.6" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">同期 API の技術</text><text x="95" y="168.5" text-anchor="middle" font-size="8.7" fill="var(--muted)">HTTPS + JSON（REST）</text><text x="95" y="181.4" text-anchor="middle" font-size="8.7" fill="var(--muted)">契約は OpenAPI</text><text x="95" y="194.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">利用者の JWT（Cognito）</text><text x="95" y="207.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">候補は §5.6・A-21</text>
  <text x="1064" y="100.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ（正本は各アプリ）</text>
  <rect x="180" y="236" width="1090" height="236" rx="7.08" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="194" y="460.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">ハブサービス（マスタ管理ハブ）— デプロイは 1 つ・Python + ASGI on ECS Fargate（仮置き）</text>
  <rect x="190" y="252" width="712" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="546" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通トランザクション（モジュール）</text><text x="546" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の照会・引当・移動・ロット（TR-01〜04）</text><text x="546" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">与信（TR-13・候補）</text>
  <rect x="926" y="252" width="160" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1006" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">マスタ</text><text x="1006" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">ゴールデン・共通コード</text><text x="1006" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">発令で所属を更新</text>
  <rect x="1110" y="252" width="160" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1190" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="1190" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">確定イベントを</text><text x="1190" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">仕訳にして渡す</text>
  <rect x="190" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="270" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">採番</text><text x="270" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-71</text>
  <rect x="374" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="454" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">伝票の連結</text><text x="454" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-70</text>
  <rect x="558" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="638" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">承認</text><text x="638" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-72・候補</text>
  <rect x="742" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="822" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">操作の記録</text><text x="822" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-73・候補</text>
  <rect x="926" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1006" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">イベントの送り出し</text><text x="1006" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Outbox → ジョブ表</text>
  <text x="276" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">同期 API（HTTPS・JSON）</text>
  <text x="1012" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">発令</text>
  <text x="1196" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--muted)">仕訳（イベント）</text>
  <text x="22" y="340.4" text-anchor="start" font-size="9.5" fill="var(--muted)">外部向けの入口は未整理</text>
  <rect x="180" y="512" width="1090" height="74" rx="7.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><g transform="translate(187,535) scale(1.16667,1.16667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="232" y="538.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL（1 クラスタ）</text><text x="232" y="552.8" text-anchor="start" font-size="9.7" fill="var(--muted)">hub ・ sales ・ production ・ hcm ・ accounting のスキーマ（店舗・購買は未割当。03 §4.1）</text><text x="232" y="567.1" text-anchor="start" font-size="9.7" fill="var(--muted)">ハブの中（在庫・引当・与信）は 1 トランザクションにできる。受注（sales）と引当は別のトランザクション</text>
  <text x="20" y="614.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">動かすもの</text>
  <text x="112" y="614.8" text-anchor="start" font-size="10.5" fill="var(--text)">ハブサービス 1 つ + 各アプリ。イベントは PostgreSQL のジョブ表で始められる（02 §3）</text>
  <text x="20" y="636.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">止まったとき</text>
  <text x="112" y="636.8" text-anchor="start" font-size="10.5" fill="var(--text)">ハブが止まると登録・変更（採番・引当・移動・与信）が止まり、それを使う受注も止まる（N25）。段階 1 の照会は hub の直接読みで続く</text>
  <text x="20" y="658.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">強み</text>
  <text x="112" y="658.8" text-anchor="start" font-size="10.5" fill="var(--text)">動かすものが少なく、運用費が小さい見込み（未試算）。在庫まわりを 1 トランザクションで扱える</text>
  <text x="20" y="683.4" text-anchor="start" font-size="9.5" fill="var(--muted)">青の太線 = 同期 API（HTTPS・JSON）　灰の点線 = イベント　名前・API・サービスの切り方は案。同期 API の技術の候補は A-21</text>
  <path d="M170,68 L176,68 L176,140 L190,140" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA163)"/>
  <path d="M270,184 L270,252" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA161)"/>
  <path d="M454,184 L454,252" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA161)"/>
  <path d="M638,184 L638,252" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA161)"/>
  <path d="M822,184 L822,252" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA161)"/>
  <path d="M1006,184 L1006,252" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA161)"/>
  <path d="M1190,252 L1190,184" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA162)"/>
  <path d="M170,288 L190,288" fill="none" stroke="var(--border2)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA160)"/>
  <path d="M490,464 L490,512" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA161)"/>
</svg>

<!-- /diagram:a-16 -->

マスタ管理ハブ（`hub` スキーマとハブサービス）に、共通トランザクションの API を足します。[02](02-system.md)・[04](04-data.md) が今想定している形の延長です。

### 5.2 （サービス HUB の作り方）案 B — 共通ごとにサービスに分け、入口を置く（元の名前: サービス HUB 層を新設）

<!-- diagram:a-17 -->

<svg viewBox="0 0 1320 698" role="img" aria-label="案 B 共通ごとにサービスに分け、入口を置く（元の名前はサービス HUB 層を新設）。業務アプリ（会計・経費はイベントで受けるだけ）と外部は API の入口（認証・認可・流量の制御・操作の記録・API の版）を同期 API で呼ぶ。入口の後ろに在庫サービス・引当サービス・与信サービス（候補）・承認サービス（候補）・MDM サービス・仕訳ゲートウェイが並び、サービスの間はイベントの通り道でつながり、仕訳ゲートウェイは通り道からイベントを受けて会計へ渡す。Aurora はサービスごとにスキーマ（または DB）を分け、サービスをまたいで 1 つのトランザクションにはできない。影響を分けられるが入口が止まると全部止まる。入口の候補は自前の API ゲートウェイ（ECS）・Amazon API Gateway の HTTP API・ALB だけ、後ろのサービスへは ECS Service Connect か内部 ALB（候補）。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA170" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA171" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA172" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA173" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA17" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">案 B — 共通ごとにサービスに分け、入口を置く（元の名前: サービス HUB 層を新設）: 入口の後ろに在庫・引当・マスタなどの共通サービスを並べる</text>
  <rect x="20" y="40" width="150" height="56" rx="5.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA17)"/><g transform="translate(27,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="56" y="64.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">利用者</text><text x="56" y="78.9" text-anchor="start" font-size="9.7" fill="var(--muted)">社員・店舗・倉庫</text>
  <rect x="20" y="250" width="150" height="76" rx="7.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA17)"/><text x="95" y="277.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">外部</text><text x="95" y="291.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">顧客のアドオン・</text><text x="95" y="306.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">他社のシステム</text>
  <rect x="180" y="106" width="1090" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="190" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="270" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">販売管理</text><text x="270" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ベータ版あり</text>
  <rect x="374" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="454" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">生産管理</text><text x="454" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">PoC</text>
  <rect x="558" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="638" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">店舗管理</text><text x="638" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">既存は未確認</text>
  <rect x="742" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="822" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">購買</text><text x="822" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">対象か Q-31</text>
  <rect x="926" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="1006" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">HCM</text><text x="1006" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ほぼ完成</text>
  <rect x="1110" y="120" width="160" height="64" rx="6.4" fill="var(--bg)" stroke="var(--text)" stroke-width="1.3" filter="url(#shA17)"/><text x="1190" y="148.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">会計・経費</text><text x="1190" y="162.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">どこに入るか Q-39</text>
  <text x="120" y="108.4" text-anchor="start" font-size="9.5" fill="var(--warn)">画面</text>
  <rect x="20" y="122" width="150" height="112" rx="11.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8" filter="url(#shA17)"/><text x="95" y="155.6" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">同期 API の技術</text><text x="95" y="168.5" text-anchor="middle" font-size="8.7" fill="var(--muted)">HTTPS + JSON（REST）</text><text x="95" y="181.4" text-anchor="middle" font-size="8.7" fill="var(--muted)">契約は OpenAPI</text><text x="95" y="194.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">利用者の JWT（Cognito）</text><text x="95" y="207.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">候補は §5.6・A-21</text>
  <text x="1064" y="100.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ（正本は各アプリ）</text>
  <rect x="180" y="236" width="1090" height="72" rx="7.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="2" filter="url(#shA17)"/><text x="725" y="253.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">API の入口</text><text x="725" y="268.5" text-anchor="middle" font-size="10.2" fill="var(--muted)">認証・認可・流量の制御・操作の記録・API の版</text><text x="725" y="283.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">入口の候補: 自前の API ゲートウェイ（ECS）／ Amazon API Gateway（HTTP API）／ ALB だけ</text><text x="725" y="298.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">後ろのサービスへは ECS Service Connect か内部 ALB（候補）</text>
  <text x="276" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">同期 API（HTTPS・JSON）</text>
  <text x="22" y="340.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">外部向けも同じ入口で</text>
  <rect x="190" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="270" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">在庫サービス</text><text x="270" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">照会・移動・ロット</text>
  <rect x="374" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="454" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">引当サービス</text><text x="454" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-02</text>
  <rect x="558" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="638" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">与信サービス</text><text x="638" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-13・候補</text>
  <rect x="742" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="822" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">承認サービス</text><text x="822" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-72・候補</text>
  <rect x="926" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="1006" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">MDM サービス</text><text x="1006" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">マスタ・採番・連結</text>
  <rect x="1110" y="344" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="1190" y="371.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="1190" y="385.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">通り道から受ける</text>
  <rect x="180" y="440" width="1090" height="46" rx="4.6" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA17)"/><text x="725" y="459.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベントの通り道（サービスの間・会計へ）</text><text x="725" y="473.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">何を使うかは Q-34。サービスをまたぐ更新は補償の処理が要る</text>
  <text x="1080" y="328.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--muted)">仕訳はイベントで受け、会計へ（02 規則 1）</text>
  <rect x="180" y="516" width="1090" height="74" rx="7.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><g transform="translate(187,539) scale(1.16667,1.16667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="232" y="542.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="232" y="556.8" text-anchor="start" font-size="9.7" fill="var(--muted)">サービスごとにスキーマ（または DB）を分ける。分けるかは未決</text><text x="232" y="571.1" text-anchor="start" font-size="9.7" fill="var(--muted)">サービスをまたいで 1 つのトランザクションにはできない</text>
  <text x="20" y="618.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">動かすもの</text>
  <text x="112" y="618.8" text-anchor="start" font-size="10.5" fill="var(--text)">入口 1 つ + 共通サービス 5〜6 つ + イベントの通り道 + 各アプリ</text>
  <text x="20" y="640.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">止まったとき</text>
  <text x="112" y="640.8" text-anchor="start" font-size="10.5" fill="var(--text)">在庫だけ・与信だけ、と影響を分けられる。ただし入口が止まると全部止まる（N25 は同じく残る）</text>
  <text x="20" y="662.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">強み</text>
  <text x="112" y="662.8" text-anchor="start" font-size="10.5" fill="var(--text)">サービスごとに変え、増やし、外部に出せる。境界が 06 の知識の単位と揃えやすい</text>
  <text x="20" y="687.4" text-anchor="start" font-size="9.5" fill="var(--muted)">青の太線 = 同期 API（HTTPS・JSON）　灰の点線 = イベント　名前・API・サービスの切り方は案。同期 API の技術の候補は A-21</text>
  <path d="M170,68 L176,68 L176,140 L190,140" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA173)"/>
  <path d="M270,184 L270,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M454,184 L454,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M638,184 L638,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M822,184 L822,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M1006,184 L1006,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M170,262 L180,262" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA170)"/>
  <path d="M270,308 L270,344" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M454,308 L454,344" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M638,308 L638,344" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M822,308 L822,344" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M1006,308 L1006,344" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M230,406 L230,440" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M414,406 L414,440" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M598,406 L598,440" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M782,406 L782,440" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M966,406 L966,440" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M1150,440 L1150,406" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M1190,486 L1190,516" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
</svg>

<!-- /diagram:a-17 -->

アプリと共通の処理の間に **API の入口**を立て、その後ろに在庫・引当・与信・承認・MDM・仕訳ゲートウェイを**別々のサービス**として置きます。MDM ハブはマスタに専念します。

### 5.3 比べる

| 観点 | 案 A ハブを広げる（1 つにまとめる） | 案 B サービスに分ける（入口を置く） | 有利 |
|---|---|---|---|
| **規模**（動かすものの数） | ハブサービス 1 つ + 各アプリ | 入口 1 + 共通サービス 5〜6 + イベントの通り道 + 各アプリ | A |
| **初期の開発** | 小さい。ハブにモジュールを足す | 大きい。サービス間の約束（API）・補償の処理・入口の設定が要る | A |
| **運用費**（AWS。**未試算**） | 動かすものが少なく、小さい見込み。イベントはジョブ表で始められる（[02](02-system.md) §3）。「運用対象の数がそのまま粗利を削る」（02 §3）に沿う | サービスごとのコンテナ・入口の課金・監視の対象が増え、大きい見込み | A（見込み） |
| **整合性** | **ハブの中（在庫の移動・引当・ロット・与信）は 1 トランザクションにできる。** ただし受注（販売のスキーマ）と引当は、ハブを API で呼ぶ以上**別のトランザクション**です（[03](03-infrastructure.md) §4.1、[02](02-system.md) §2）。受注と引当の食い違いを直す処理は両案で要る | 在庫と引当・与信もサービスが別なら 1 トランザクションにできない。補償の処理（Saga）が要る箇所が A より多い | A（小） |
| **性能**（応答） | 呼び出しは 1 段 | 入口を通る分 1 段多い。サービスをまたぐ呼び出しが増える | A |
| **止まったときの影響** | ハブのサービスが止まると、**登録・変更**（採番・引当・移動・与信）が同時に止まる。[02](02-system.md) §3 の段階 1 では、照会は `hub` スキーマを読み取り専用で直接読むので続く（[04](04-data.md) §5.4 の 3） | 在庫だけ・与信だけ、と分けられる。ただし**入口が止まると全部止まる** | B |
| **変更のしやすさ**（保守性） | ハブに機能が集まり大きくなる。1 つの変更の確認範囲が広い | サービスごとに変えられる。代わりに API の版の管理が要る | B |
| **チームの分け方** | ハブのチームに集中する | サービスごとに持てる。そのぶん要員が要る | 体制次第（Q-25） |
| **テナント分離** | 行レベルセキュリティで分ける（両案共通） | サービスごとに分け方を変える余地がある（Q-36） | B（小） |
| **既存アプリの組み込み** | ハブの API が、[02](02-system.md) §5 の「統合層で包む（B2）」の窓口を兼ねる | 入口がそのまま窓口になる。既存アプリを差し替えても入口の先は変わらない | B（小） |
| **外部公開・アドオン**（キントーン化。Q-01・Q-17） | ハブの API を外に出すと、内部向けと外部向けの区別があいまいになる | 入口で外部向けを分け、認可と流量を絞れる | B |
| **監査・セキュリティ** | ハブで記録する。アプリが直接ハブを呼ぶ経路ごとに入れる | 入口で一か所に入れられる | B |
| **AI 駆動開発**（[06](06-ai-driven-future.md)） | ハブの知識が 1 つで大きい。生成・検査の範囲が広い | サービスの境界を知識の単位にでき、生成・検査を絞れる | B |
| **後からの変更** | A から B へ切り出せる（モジュールの境界を守っていれば） | B から A に戻すのは難しい | A |
| **未決との関係** | イベント基盤（Q-34）を後回しにできる | イベント基盤が最初から要る（Q-34 が先に決まる必要がある） | A |

**数えると A が 7、B が 7 です**（体制次第の 1 件を除く。A の整合性と B の 2 件は差が小さい）。数では決まりません。**費用（未試算）と動かすものの少なさを重く見るなら A、外部公開と障害の分け方を重く見るなら B** です。観点の重みは事前整理の P1 で合わせ、費用を試算してから決めていただく段取りです。

### 5.4 折衷案（推し）— A で始め、B に切り出せる形にしておく

| やること | 何のためか |
|---|---|
| ハブサービスは 1 つのまま、中を**モジュール**（マスタ・在庫・与信・承認・連結・採番）に分け、**スキーマもモジュールごと**にする | 後で 1 つだけ外に出すとき、データの持ち主がはっきりしているように |
| **API の道筋をモジュールごとに分ける**（例: `/inventory/…`・`/master/…`） | 切り出したとき、呼ぶ側を変えずに行き先だけ変えられるように |
| **外部向けの入口だけは最初から分ける** | 外部公開（キントーン化）の認可・流量・監査を、内部の呼び出しと混ぜないため |
| モジュールをまたぐ更新は、**同じ DB のトランザクションの中だけ**で許す | 切り出すモジュールは、その時点で補償の処理に作り直す。どれがまたいでいるかを一覧にしておく |
| **切り出す条件を先に決めておく**（例: 1 モジュールの負荷が全体の半分を超える、外部に単独で出す） | 「いつか分ける」で終わらせない |

**推す理由**: @8,000 円で運用対象の数を抑えることは、**今の決め方（[02](02-system.md) §3）の中心**です。在庫まわり（移動・引当・ロット・与信）を 1 つのトランザクションで扱えることと、イベント基盤（Q-34）を後回しにできることも A の側にあります。B の利点のうち外部公開は、入口を分ければ A でも取れます。監査は外部からの呼び出しについては取れますが、内部の呼び出しはハブ側で記録することになり、B ほど一か所にはまとまりません。止まったときの影響を分ける利点は取れませんが、**分けるべき負荷や障害が実際に見えてから切り出す**ほうが、先にサービスを分けて運用費を払い続けるより安いと考えます。

> **この推しは、費用を試算していない比較に基づいています。** 費用の差が小さいと分かれば、B の評価は上がります（事前整理の計画 1-6 で試算する）。

### 5.5 決めていただくこと

| ID | 問い | 選択肢 | 決まらないと |
|---|---|---|---|
| **N21** | サービス HUB をどの形にするか | A / B / 折衷案（推し） | 全体図 A-01・A-03、03 のインフラ構成、02 の連携の規則が描けない |
| **N20** | リアルタイムの線（線 1〜3）をどこに引くか | 案（1 秒・数分・当日）のまま / 変える | 同期 API の数と、ハブ（入口）に求める可用性が決まらない |
| **N22** | 与信の消費と操作の記録を共通にするか（承認は 04 の N3 で決める） | 両方 / 一部 / 個別アプリに残す | 04 の P12 の判定を変えるか、ハブの範囲（Q-40）が決まらない |
| **N25** | ハブ（入口）が止まったとき、引当・与信を使う受注をどうするか（**04 の N6 と同じ問いを、引当・与信に広げたもの。N6 と一緒に決める**。N6 に吸収してもよい） | 仮受付で登録し復旧後に引当 / 止める / 一部の品目だけ止める | [02](02-system.md) §2 の「既存取引先の受注は続けられる」と、同期 API の範囲が両立しない |
| **N26** | マスタを登録・変更する場所をどこにするか（§5.0 の 3） | データ HUB で登録して配信 / サービス HUB で受けてデータ HUB へ同期 / 各アプリで登録してデータ HUB で名寄せ | 04 §5 のマスタの流れと、02 の「データハブ方式」の中身が決まらない |
| **N27** | データ HUB の置き場所と同期の間隔（§5.0） | 同じ Aurora の別スキーマ / 別の DB。間隔は時間 / 日次 / 取引ごとに変える | 03 のインフラ構成と費用の試算（P3）、分の遅れの共通（TR-70・73）の行き先が決まらない |
| **N28** | 「両方」で持つデータ（在庫・引当・与信の残りなど）で、データ HUB とサービス HUB の値が食い違ったとき、どちらを正としどう突き合わせるか | 同期が済んだ時点のデータ HUB を正 / サービス HUB を正にして同期で上書き / 差を出して人が直す | 「唯一の正式データ」の意味と、02 §2 の整合性の約束が決まらない |
| **N29** | 個別の取引（受注・仕訳など）で、**発生元のアプリの正本**とデータ HUB の「唯一の正式データ」はどちらが正か。訂正・取消はどちらで行うか | 業務の途中はアプリ、同期が済んだらデータ HUB（訂正はアプリで行い同期で反映） / データ HUB を常に正 / アプリを常に正（データ HUB は写し） | 02 §1 の「業務トランザクションの正本は各モジュール」と、本書 §1.1 の個別トランザクションの定義を書き直すかが決まらない |

**02 §3 で捨てた「全部を同期 API」との違い**: 本書は同期 API を即時の 7 件に絞っています。ただし在庫の照会を明細の行ごとに呼ぶと、捨てた理由と同じ N+1 になります。**照会 API は複数の品目をまとめて引ける形にする**想定です（未確認）。

### 5.6 同期 API の技術（候補）

**図 A-21** 同期 API の技術（候補）

<!-- diagram:a-21 -->

<svg viewBox="0 0 1484 510" role="img" aria-label="同期 API の技術の候補を 7 段の矢羽で並べた図。推しまたは仮置きの経路は、利用者の画面 → HTTPS と JSON の REST（契約は OpenAPI）→ Cognito が発行した利用者の JWT → 自前の API ゲートウェイ（ECS Fargate・Python、03 の仮置き、CloudFront と ALB の後ろ）→ 業務アプリ（Python と ASGI、生産管理は Java の仮置き）→ 案 A では業務アプリがハブを入口を通さず直接呼ぶ → Aurora PostgreSQL（RLS）。候補は、外部と定時の処理、gRPC と GraphQL、サービス間の OAuth 2.0 client credentials と IAM 署名、Amazon API Gateway の HTTP API（03 §9 で一度不採用）と ALB だけ、案 B の入口を通す呼び出しと ECS Service Connect か内部 ALB、RDS Proxy。どの技術でも決めること: 版、冪等キー、時間切れと再試行、基準日、相関 ID、エラーの形。AWS の仕様と費用は公式で未確認。" style="width:100%;height:auto;min-width:min(100%,1216px);max-width:1484px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA210" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <filter id="shA21" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-21 同期 API の技術（候補）— 呼ぶ側からデータベースまで。上の段が推し（または仮置き）の経路、下の段は候補</text>
  <polygon points="14,36 202,36 216,55 202,74 14,74" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="115" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">呼ぶ側</text>
  <polygon points="224,36 412,36 426,55 412,74 224,74 238,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="325" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">呼び方</text>
  <polygon points="434,36 622,36 636,55 622,74 434,74 448,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="535" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">認証</text>
  <polygon points="644,36 832,36 846,55 832,74 644,74 658,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="745" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">入口</text>
  <polygon points="854,36 1042,36 1056,55 1042,74 854,74 868,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="955" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">業務アプリ</text>
  <polygon points="1064,36 1252,36 1266,55 1252,74 1064,74 1078,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1165" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">アプリ → ハブ</text>
  <polygon points="1274,36 1462,36 1476,55 1462,74 1274,74 1288,55" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1375" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">データベース</text>
  <rect x="20" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(27,99) scale(0.75,0.75) translate(-0,-0)" fill="#3178c6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g><text x="50" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">画面（利用者）</text><text x="50" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">TypeScript（枠組みは未決）</text><text x="50" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ブラウザから</text>
  <rect x="20" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(27,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="50" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">外部</text><text x="50" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">顧客のアドオン・他社</text><text x="50" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">外部向けの入口は分ける（§5.4）</text>
  <rect x="20" y="282" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(27,289) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="50" y="297.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">定時の処理</text><text x="50" y="310.4" text-anchor="start" font-size="8.7" fill="var(--muted)">利用者のいない呼び出し</text><text x="50" y="323.3" text-anchor="start" font-size="8.7" fill="var(--muted)">サービス間の認証が要る</text>
  <rect x="230" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(237,99) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="260" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">HTTPS + JSON（REST）</text><text x="260" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">契約は OpenAPI（GitHub に置く）</text><text x="260" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">02 の言語に依存しない契約</text>
  <rect x="230" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(237,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="260" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">gRPC</text><text x="260" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">内部だけの候補。型は厳密</text><text x="260" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ブラウザからは使いにくい</text>
  <rect x="230" y="282" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(237,289) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="260" y="297.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">GraphQL</text><text x="260" y="310.4" text-anchor="start" font-size="8.7" fill="var(--muted)">画面の集約の候補</text><text x="260" y="323.3" text-anchor="start" font-size="8.7" fill="var(--muted)">権限・キャッシュが複雑になる</text>
  <rect x="440" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(447,99) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="470" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">利用者の JWT</text><text x="470" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">Cognito が発行。入口で検証し</text><text x="470" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">テナントを確定（02 横断 A）</text>
  <rect x="440" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(447,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="470" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">サービス間: OAuth 2.0</text><text x="470" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">client credentials</text><text x="470" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Cognito で発行（候補）</text>
  <rect x="440" y="282" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(447,289) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="470" y="297.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">サービス間: IAM 署名</text><text x="470" y="310.4" text-anchor="start" font-size="8.7" fill="var(--muted)">SigV4。API Gateway を</text><text x="470" y="323.3" text-anchor="start" font-size="8.7" fill="var(--muted)">使う場合の候補</text>
  <rect x="650" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(657,99) scale(0.75,0.75) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="680" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">自前の API ゲートウェイ</text><text x="680" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">ECS Fargate・Python（03）</text><text x="680" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">CloudFront → ALB の後ろ</text>
  <rect x="650" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(657,201) scale(0.75,0.75) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="680" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Amazon API Gateway</text><text x="680" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">HTTP API。03 §9 で一度不採用</text><text x="680" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">見直す条件: 従量課金・公開 API</text>
  <rect x="650" y="282" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(657,289) scale(0.75,0.75) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="680" y="297.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ALB だけ</text><text x="680" y="310.4" text-anchor="start" font-size="8.7" fill="var(--muted)">認証（OIDC）は ALB で</text><text x="680" y="323.3" text-anchor="start" font-size="8.7" fill="var(--muted)">監査・課金計測は各サービスで</text>
  <rect x="860" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(867,99) scale(0.75,0.75) translate(-0,-0)" fill="#3776ab"><path d="M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></g><text x="890" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Python + ASGI</text><text x="890" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">販売・新規（FastAPI など）</text><text x="890" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">03 §4 の仮置き</text>
  <rect x="860" y="194" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(867,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="890" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Java</text><text x="890" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">生産管理（仮置き・Q-38）</text><text x="890" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Spring Boot など</text>
  <rect x="1070" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(1077,99) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="1100" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">案 A: ハブを直接呼ぶ</text><text x="1100" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">入口を通らない（A-16）</text><text x="1100" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ハブの中はモジュール呼び出し</text>
  <rect x="1070" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(1077,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="1100" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">案 B: 入口を通して呼ぶ</text><text x="1100" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">共通サービスの前の入口（A-17）</text><text x="1100" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">監査を 1 か所に入れられる</text>
  <rect x="1070" y="282" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(1077,289) scale(0.75,0.75) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="1100" y="297.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ネットワークの経路</text><text x="1100" y="310.4" text-anchor="start" font-size="8.7" fill="var(--muted)">ECS Service Connect か</text><text x="1100" y="323.3" text-anchor="start" font-size="8.7" fill="var(--muted)">内部 ALB（候補）</text>
  <rect x="1280" y="92" width="184" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4" filter="url(#shA21)"/><g transform="translate(1287,99) scale(0.75,0.75) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="1310" y="107.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="1310" y="120.4" text-anchor="start" font-size="8.7" fill="var(--muted)">ハブの中は 1 トランザクション</text><text x="1310" y="133.3" text-anchor="start" font-size="8.7" fill="var(--muted)">RLS でテナントを分ける</text>
  <rect x="1280" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(1287,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="1310" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">RDS Proxy</text><text x="1310" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">接続をまとめる（候補）</text><text x="1310" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">RLS との相性は未確認（03）</text>
  <text x="20" y="178.2" text-anchor="start" font-size="9" fill="var(--muted)">下は候補（点線）。どれを採るかは未決</text>
  <rect x="20" y="378" width="1444" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="30" y="395.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">どの技術を採っても決めておくこと（API の約束）</text>
  <rect x="30" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="144.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">版</text><text x="144.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">URL に /v1 など</text>
  <rect x="269" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="383.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">冪等キー</text><text x="383.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">再送しても二重にならない</text>
  <rect x="508" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="622.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">時間切れと再試行</text><text x="622.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">呼ぶ側の待ち時間の上限</text>
  <rect x="747" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="861.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">基準日</text><text x="861.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">マスタの参照は必須の引数（02 規則 3）</text>
  <rect x="986" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="1100.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">相関 ID</text><text x="1100.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">操作の記録 TR-73 と結ぶ</text>
  <rect x="1225" y="408" width="229" height="52" rx="5.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA21)"/><text x="1339.5" y="431.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">エラーの形</text><text x="1339.5" y="443.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">RFC 9457 などで揃える</text>
  <text x="20" y="494.6" text-anchor="start" font-size="10" fill="var(--muted)">緑の太枠 = 推し　橙の太枠 = いまの仮置き（03）　点線 = 候補　緑の矢印 = 推し・仮置きの経路（案 A で始める折衷案 §5.4 の場合）。アプリ → ハブは、画面からの呼び出しを受けた業務アプリが共通を呼ぶ段　｜　AWS の各機能の仕様と費用は公式で確かめていない</text>
  <path d="M204,129 L230,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
  <path d="M414,129 L440,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
  <path d="M624,129 L650,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
  <path d="M834,129 L860,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
  <path d="M1044,129 L1070,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
  <path d="M1254,129 L1280,129" fill="none" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#arA210)"/>
</svg>

<!-- /diagram:a-21 -->

利用者の画面から入口・業務アプリを経て、業務アプリが共通（ハブ）を呼び、データベースに届くまでを 7 段に分け、段ごとに候補を並べました。**緑が推し、橙が今の仮置き（[03](03-infrastructure.md) §4）、点線が候補**です。

| 段 | 推し・仮置き | ほかの候補 | 推す理由 / 候補を推さない理由 |
|---|---|---|---|
| 呼び方 | **HTTPS + JSON（REST）。契約は OpenAPI で書き、GitHub に置く** | gRPC（内部だけ）・GraphQL（画面の集約） | [02](02-system.md) L4 の「言語に依存しない契約」に沿い、Python と Java（生産・仮置き）の両方から呼べる。gRPC はブラウザから呼びにくく、内部と外部で 2 通りの契約を持つことになる。GraphQL は画面の集約には向くが、権限とキャッシュが複雑になる |
| 認証 | **利用者の JWT（Cognito が発行）を入口で検証し、テナントを確定**（02 横断 A） | サービス間は OAuth 2.0 の client credentials、または IAM の署名（SigV4） | 利用者の呼び出しは JWT で揃う。サービス間（バッチなど利用者のいない呼び出し）の方式は未決 |
| 入口 | **自前の API ゲートウェイ（ECS on Fargate・Python。03 の仮置き）** | Amazon API Gateway（HTTP API）・ALB だけ | 自前は監査・課金計測（従量課金の根拠）を自分で持てる。API Gateway は JWT の検証と流量の制御を任せられるが、呼び出し単位で課金される（**費用は未試算**）。ALB だけは安いが、監査と計測を各サービスに散らすことになる。**API Gateway は [03](03-infrastructure.md) §9 で一度採らなかった案**で、見直す条件は「利用量に応じた課金や公開 API が要るとき」。外部公開（キントーン化。Q-01・Q-17）と従量課金を目指すなら、この条件に当たる可能性がある。§10 の未確認 7 と同じ問い |
| 業務アプリ（受ける側） | **Python + ASGI（FastAPI など。枠組みは未決）**（03 §4 の仮置き）。生産管理は **Java**（仮置き・Q-38） | — | 入口（[03](03-infrastructure.md) の流れ 3: CloudFront → ALB → API ゲートウェイ → 業務アプリ）の先で、画面からの呼び出しを受ける |
| アプリ → ハブ | **案 A（折衷案）: 業務アプリがハブを直接呼ぶ**（入口を通らない。図 A-16）。ハブの中ではモジュール同士の呼び出しで、ネットワークを通らない | 案 B: 入口を通して共通サービスを呼ぶ（図 A-17）。経路は ECS Service Connect か内部 ALB（候補） | 案 A は入口を通らない分、監査はアプリがハブを呼ぶ経路ごとに入れる（§5.3）。ハブを Python にするか Java に揃えるかは Q-38 と一緒に決める |
| データベース | **Aurora PostgreSQL。ハブの中は 1 トランザクション、RLS でテナントを分ける** | RDS Proxy（接続をまとめる） | RDS Proxy と RLS（セッション変数でテナントを渡す）の相性は確かめていない（03） |

**どの技術を採っても決めておくこと（API の約束）**: 版（URL に `/v1`）、冪等キー（再送しても二重に引き当てない）、時間切れと再試行の上限、マスタを引くときの基準日（[02](02-system.md) 規則 3）、相関 ID（操作の記録 TR-73 と結ぶ）、エラーの形（RFC 9457 などで揃える）。

> **AWS の各機能（API Gateway の HTTP API・ECS Service Connect・RDS Proxy・Cognito）の仕様と費用は、公式の文書で確かめていません。** 上の比較は一般的な理解に基づきます（§10 の未確認 13）。

---

## 6. 取引テーブルの項目と汎化（素案）

### 6.1 なぜ汎化するか

取引は 23 件（§3）あり、アプリごとにテーブルを作ると、**同じ意味の列が別の名前・別の型で増えていきます**（例: 受注日・発注日・出荷日・計上日）。データ HUB（§5.0）で全社の取引を 1 か所に集めるとき、列の意味が揃っていないと、集めたあとで読み替えの表が要ります。そこで、**7W2H（§1.2）で列の組を決め、上ほど汎化、下ほど個別**の 3 段で揃えます。

**図 A-22** 取引テーブルの汎化（素案）

<!-- diagram:a-22 -->

<svg viewBox="0 0 1486 804" role="img" aria-label="取引テーブルの汎化の素案。上の段は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態、追記のみ）と取引明細（What・FromWhere・ToWhere・How は数量などお金以外・How much はお金）。残高は明細の集計、伝票の連結は元と先の取引を結ぶ。中の段は 4 つの種類で、約定・移動・金銭・記録がそれぞれ上の列を引き継ぎ固有の列を足す。下の段は各アプリの個別テーブルで、約定は受注・発注・引当・与信の消費、移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。右に受注のテーブルへ 7W2H を当てた例。汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く。" style="width:100%;height:auto;min-width:min(100%,1218px);max-width:1486px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA220" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA221" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA222" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA223" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA22" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-22 取引テーブルの汎化（素案）— 上ほど汎化（共通の型）、下ほど個別（各アプリのテーブル）。列は 7W2H で揃える</text>
  <rect x="20" y="36" width="130" height="206" rx="12" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.8"/><g transform="translate(74,43) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="85" y="204.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">汎化</text><text x="85" y="218.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">共通の型</text><text x="85" y="232.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">（論理）</text>
  <rect x="170" y="36" width="976" height="206" rx="6.18" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="180" y="55.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">取引 — すべての取引が持つ列の組（7W2H）</text>
  <rect x="180" y="66" width="470" height="138" rx="12" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA22)"/><g transform="translate(187,73) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="216" y="81.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取引ヘッダ（1 件の取引に 1 行）</text><text x="216" y="94.4" text-anchor="start" font-size="8.7" fill="var(--muted)">取引 ID（全社 ID）・テナント・取引の種類</text><text x="216" y="107.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Who 当事者（起票者・承認者・取引先）と役割</text><text x="216" y="120.3" text-anchor="start" font-size="8.7" fill="var(--muted)">When 発生日時・計上日・基準日</text><text x="216" y="133.2" text-anchor="start" font-size="8.7" fill="var(--muted)">Where 拠点・倉庫・店舗・チャネル</text><text x="216" y="146.1" text-anchor="start" font-size="8.7" fill="var(--muted)">Why 事由（区分・理由）・元の取引</text><text x="216" y="159.0" text-anchor="start" font-size="8.7" fill="var(--muted)">状態（未確定 → 確定 → 取消）。直さず追記</text>
  <rect x="666" y="66" width="470" height="138" rx="12" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA22)"/><g transform="translate(673,73) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="702" y="81.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取引明細（1 件の取引に複数行）</text><text x="702" y="94.4" text-anchor="start" font-size="8.7" fill="var(--muted)">What 品目・サービス</text><text x="702" y="107.3" text-anchor="start" font-size="8.7" fill="var(--muted)">FromWhere 移動元（場所・口座・相手）</text><text x="702" y="120.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ToWhere 移動先（場所・口座・相手）</text><text x="702" y="133.2" text-anchor="start" font-size="8.7" fill="var(--muted)">How 数量・単位・時間（お金以外の量）</text><text x="702" y="146.1" text-anchor="start" font-size="8.7" fill="var(--muted)">How much 金額・単価・税・通貨（お金）</text>
  <text x="658" y="227.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">下の 4 種は、この列の組をそのまま引き継ぎ、種類に固有の列だけを足す</text>
  <rect x="1166" y="66" width="300" height="66" rx="6.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA22)"/><g transform="translate(1173,89) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1200" y="89.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">残高（取引の集計）</text><text x="1200" y="102.4" text-anchor="start" font-size="8.7" fill="var(--muted)">在庫・売掛・与信の残り・休暇の残</text><text x="1200" y="115.3" text-anchor="start" font-size="8.7" fill="var(--muted)">取引から計算し、直接は書かない</text>
  <rect x="1166" y="142" width="300" height="66" rx="6.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA22)"/><g transform="translate(1173,165) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="1200" y="165.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">伝票の連結（X8）</text><text x="1200" y="178.4" text-anchor="start" font-size="8.7" fill="var(--muted)">元の取引 ↔ 先の取引</text><text x="1200" y="191.3" text-anchor="start" font-size="8.7" fill="var(--muted)">受注 → 出荷 → 請求 → 仕訳を辿る</text>
  <text x="1148" y="90.2" text-anchor="start" font-size="9" fill="var(--warn)">集計</text>
  <rect x="20" y="282" width="130" height="112" rx="11.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8"/><g transform="translate(74,289) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="85" y="356.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">種類</text><text x="85" y="370.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">振る舞いで</text><text x="85" y="384.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">4 つに分ける</text>
  <rect x="170" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--info)" stroke-width="2" filter="url(#shA22)"/><text x="286.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">約定（約束）</text><text x="286.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">相手との約束。状態が進む</text><text x="286.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: Who・What・How・How much</text><text x="286.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 納期・有効期限</text>
  <rect x="417" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--ok)" stroke-width="2" filter="url(#shA22)"/><text x="533.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">移動（物の動き）</text><text x="533.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">From / To が場所</text><text x="533.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: What・How（数量）</text><text x="533.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: ロット（I4）</text>
  <rect x="664" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--warn)" stroke-width="2" filter="url(#shA22)"/><text x="780.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">金銭（お金の動き）</text><text x="780.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">From / To が勘定・口座・相手</text><text x="780.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: How much</text><text x="780.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 支払期日・税区分</text>
  <rect x="911" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="2" filter="url(#shA22)"/><text x="1027.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">記録（実績・申請）</text><text x="1027.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">物もお金も動かない事実</text><text x="1027.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: Who・When・How（時間）</text><text x="1027.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 承認の段階</text>
  <rect x="20" y="434" width="130" height="312" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.8"/><g transform="translate(74,441) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="85" y="708.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">個別</text><text x="85" y="722.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">各アプリの</text><text x="85" y="736.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">テーブル（物理）</text>
  <rect x="170" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="286.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--info)">個別のテーブル（スキーマ）</text>
  <path d="M178,467 A108.5,5 0 0 1 395,467 V497 A108.5,5 0 0 1 178,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M178,467 A108.5,5 0 0 0 395,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="286.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">受注</text><text x="286.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-10</text>
  <path d="M178,513 A108.5,5 0 0 1 395,513 V543 A108.5,5 0 0 1 178,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M178,513 A108.5,5 0 0 0 395,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="286.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">発注</text><text x="286.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・P16・TR-20</text>
  <path d="M178,559 A108.5,5 0 0 1 395,559 V589 A108.5,5 0 0 1 178,589 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M178,559 A108.5,5 0 0 0 395,559" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="286.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">引当</text><text x="286.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub・I14・TR-02</text>
  <path d="M178,605 A108.5,5 0 0 1 395,605 V635 A108.5,5 0 0 1 178,635 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M178,605 A108.5,5 0 0 0 395,605" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="286.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">与信の消費</text><text x="286.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-13</text>
  <rect x="417" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="533.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">個別のテーブル（スキーマ）</text>
  <path d="M425,467 A108.5,5 0 0 1 642,467 V497 A108.5,5 0 0 1 425,497 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M425,467 A108.5,5 0 0 0 642,467" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="533.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">在庫の移動</text><text x="533.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub・I13・TR-03</text>
  <path d="M425,513 A108.5,5 0 0 1 642,513 V543 A108.5,5 0 0 1 425,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M425,513 A108.5,5 0 0 0 642,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">出荷</text><text x="533.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-11</text>
  <path d="M425,559 A108.5,5 0 0 1 642,559 V589 A108.5,5 0 0 1 425,589 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M425,559 A108.5,5 0 0 0 642,559" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">受入</text><text x="533.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・P16・TR-21</text>
  <path d="M425,605 A108.5,5 0 0 1 642,605 V635 A108.5,5 0 0 1 425,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M425,605 A108.5,5 0 0 0 642,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">製造の実績</text><text x="533.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">production・I15・TR-30</text>
  <rect x="664" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="780.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">個別のテーブル（スキーマ）</text>
  <path d="M672,467 A108.5,5 0 0 1 889,467 V497 A108.5,5 0 0 1 672,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,467 A108.5,5 0 0 0 889,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">請求</text><text x="780.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-12</text>
  <path d="M672,513 A108.5,5 0 0 1 889,513 V543 A108.5,5 0 0 1 672,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,513 A108.5,5 0 0 0 889,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">入金・消込</text><text x="780.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">accounting・TR-61</text>
  <path d="M672,559 A108.5,5 0 0 1 889,559 V589 A108.5,5 0 0 1 672,589 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M672,559 A108.5,5 0 0 0 889,559" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">経費精算</text><text x="780.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-39）・TR-62</text>
  <path d="M672,605 A108.5,5 0 0 1 889,605 V635 A108.5,5 0 0 1 672,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,605 A108.5,5 0 0 0 889,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">給与</text><text x="780.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・O18・TR-51</text>
  <path d="M672,651 A108.5,5 0 0 1 889,651 V681 A108.5,5 0 0 1 672,681 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,651 A108.5,5 0 0 0 889,651" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="663.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">仕訳</text><text x="780.5" y="675.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">accounting・X12・TR-60</text>
  <path d="M672,697 A108.5,5 0 0 1 889,697 V727 A108.5,5 0 0 1 672,727 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M672,697 A108.5,5 0 0 0 889,697" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="709.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">POS の売上</text><text x="780.5" y="721.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・I16・TR-40</text>
  <rect x="911" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1027.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">個別のテーブル（スキーマ）</text>
  <path d="M919,467 A108.5,5 0 0 1 1136,467 V497 A108.5,5 0 0 1 919,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M919,467 A108.5,5 0 0 0 1136,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="1027.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">勤怠</text><text x="1027.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・O18・TR-50</text>
  <path d="M919,513 A108.5,5 0 0 1 1136,513 V543 A108.5,5 0 0 1 919,543 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M919,513 A108.5,5 0 0 0 1136,513" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="1027.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">承認</text><text x="1027.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-72</text>
  <path d="M919,559 A108.5,5 0 0 1 1136,559 V589 A108.5,5 0 0 1 919,589 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M919,559 A108.5,5 0 0 0 1136,559" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="1027.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">操作の記録</text><text x="1027.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-73</text>
  <path d="M919,605 A108.5,5 0 0 1 1136,605 V635 A108.5,5 0 0 1 919,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M919,605 A108.5,5 0 0 0 1136,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="1027.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">評価</text><text x="1027.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・TR-52</text>
  <rect x="1166" y="282" width="300" height="464" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="1176" y="300.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">例: 受注のテーブルに当てると</text>
  <rect x="1176" y="312" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="326.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Who</text><text x="1186" y="338.9" text-anchor="start" font-size="8.7" fill="var(--muted)">得意先（P3）・担当営業</text>
  <rect x="1176" y="352" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="366.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">What</text><text x="1186" y="378.9" text-anchor="start" font-size="8.7" fill="var(--muted)">品目（I3）</text>
  <rect x="1176" y="392" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="406.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">When</text><text x="1186" y="418.9" text-anchor="start" font-size="8.7" fill="var(--muted)">受注日・納期・基準日</text>
  <rect x="1176" y="432" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="446.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Where</text><text x="1186" y="458.9" text-anchor="start" font-size="8.7" fill="var(--muted)">出荷する拠点（O5）・EC</text>
  <rect x="1176" y="472" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="486.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Why</text><text x="1186" y="498.9" text-anchor="start" font-size="8.7" fill="var(--muted)">受注の区分（通常・返品）</text>
  <rect x="1176" y="512" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="526.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">From → To</text><text x="1186" y="538.9" text-anchor="start" font-size="8.7" fill="var(--muted)">自社 → 得意先の納入先（P4）</text>
  <rect x="1176" y="552" width="280" height="34" rx="3.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><text x="1186" y="566.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">How</text><text x="1186" y="578.9" text-anchor="start" font-size="8.7" fill="var(--muted)">数量・単位（I8 で換算）</text>
  <rect x="1176" y="592" width="280" height="34" rx="3.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="1186" y="606.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">How much</text><text x="1186" y="618.9" text-anchor="start" font-size="8.7" fill="var(--muted)">単価・金額・消費税・通貨</text>
  <rect x="1176" y="632" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="646.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">固有の列</text><text x="1186" y="658.9" text-anchor="start" font-size="8.7" fill="var(--muted)">納期・与信の確認結果</text>
  <text x="20" y="770.6" text-anchor="start" font-size="10" fill="var(--muted)">上向きの矢印 = 汎化（下の段は上の段の列をすべて持つ）　円柱 = 物理のテーブル（青い円柱はハブ）　点線 = スキーマ未割当・候補　｜　スキーマ名は 03 §4.1（hub は今のマスタ管理ハブ。サービス HUB・データ HUB への分け方は N27）。番号は 04 §3.3・本書 §3</text>
  <text x="20" y="790.6" text-anchor="start" font-size="10" fill="var(--muted)">汎化は「列の名前と意味を揃える」論理の汎化で、物理の表は各アプリに置く（§6.3 の案 2）。1 つの汎用の表にまとめる案は採らない</text>
  <path d="M650,135 L666,135" fill="none" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#arA220)"/>
  <path d="M1136,99 L1166,99" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA223)"/>
  <path d="M286.5,282 L286.5,234" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arA221)"/>
  <path d="M533.5,282 L533.5,234" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA222)"/>
  <path d="M780.5,282 L780.5,234" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA223)"/>
  <path d="M1027.5,282 L1027.5,234" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA220)"/>
  <path d="M286.5,438 L286.5,394" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA221)"/>
  <path d="M533.5,438 L533.5,394" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA222)"/>
  <path d="M780.5,438 L780.5,394" fill="none" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arA223)"/>
  <path d="M1027.5,438 L1027.5,394" fill="none" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#arA220)"/>
</svg>

<!-- /diagram:a-22 -->

### 6.2 3 つの段

| 段 | 中身 | 持つ列 |
|---|---|---|
| **汎化（取引）** | すべての取引が持つ列の組。**取引ヘッダ**（1 件に 1 行）と**取引明細**（1 件に複数行） | ヘッダ: 取引 ID（全社 ID）・テナント・種類・Who・When・Where・Why・状態。明細: What・FromWhere・ToWhere・How・How much |
| **種類（4 つ）** | 振る舞いで分ける。**約定**（相手との約束。状態が進む）・**移動**（物の動き）・**金銭**（お金の動き）・**記録**（物もお金も動かない事実） | 上の列をすべて引き継ぎ、種類に固有の列だけを足す（約定: 納期・有効期限、移動: ロット、金銭: 支払期日・税区分、記録: 承認の段階） |
| **個別（各アプリのテーブル）** | 物理のテーブル。スキーマは [03](03-infrastructure.md) §4.1 | 種類の列をすべて持ち、業務に固有の列を足す |

| 種類 | 取引（§3 の ID） |
|---|---|
| 約定 | 受注 TR-10・発注 TR-20・引当 TR-02・与信の消費 TR-13 |
| 移動 | 在庫の移動 TR-03・出荷 TR-11・受入 TR-21・製造の実績 TR-30 |
| 金銭 | 請求 TR-12・入金と消込 TR-61・経費精算 TR-62・給与 TR-51・仕訳 TR-60・POS の売上 TR-40 |
| 記録 | 勤怠 TR-50・承認 TR-72・操作の記録 TR-73・評価 TR-52 |

**残高**（在庫・売掛・与信の残り・休暇の残）は**取引の集計**として計算し、直接は書きません。**伝票の連結**（X8・TR-70）は取引どうしを結ぶ表で、取引そのものではないため 4 種に入れていません。**図に入れた取引は 18 件で、§3 の 23 件のうち次の 5 件は入れていません**: 伝票の連結 TR-70（上のとおり）、在庫の照会 TR-01 と採番 TR-71（取引の行を作らない）、ロット・シリアルの記録 TR-04（移動の明細の列「ロット」として持つ）、所要量計算の結果 TR-31（計画の計算結果で、約束も移動も起きていない）。

**迷うところが 2 つあります。** 引当（TR-02）と与信の消費（TR-13）は、物は動かない「押さえ」なので約定としましたが、在庫の側から見れば移動の一種とも読めます。POS の売上（TR-40）はお金と物の両方が動きますが、お金の受け取りを主として金銭に入れ、物の動きは在庫の移動（TR-03。§3.2）として別に記録する前提です（§10 の 15）。

### 6.3 汎化をどこまで物理に反映するか

| 案 | 中身 | 長所 | 短所 | 判定 |
|---|---|---|---|---|
| 1. 汎用の表を 1 つ | すべての取引を 1 つの表に入れ、固有の列は JSON などで持つ | 表が少ない。データ HUB に集めやすい | 固有の列の型と制約が DB で守れない。各アプリの所有がなくなる（[04](04-data.md) §3.1 の個別アプリ「そのアプリだけが更新する」と、[02](02-system.md) §4 の「各アプリが読み書きするのは自分のスキーマだけ」に合わない） | 採らない |
| **2. 論理で汎化、物理は個別**（推し） | 列の**名前と意味**を上の段に揃えるが、表は各アプリが持つ | アプリの所有を保てる。データ HUB には列の意味が揃った形で集まる | 揃っているかを機械で確かめる仕組みが要る（AI 駆動開発の知識 K に載せる想定） | **推す** |
| 3. 共通ヘッダ + 個別明細 | ヘッダだけを共通の表にし、明細は各アプリ | 取引の一覧と連結を 1 か所で引ける | ヘッダの表に全アプリが書くため、共通トランザクションが増える | データ HUB の側で使う候補 |

**推す理由**: 各アプリは自分のデータを持つ（§5.0 のオーナーのイメージ）ので、物理の表は各アプリに置くのが筋です。**データ HUB は案 3 の形（共通ヘッダ + 種類ごとの明細）で集めると、全社の取引の一覧と連結が引きやすい**と考えていますが、確かめていません（§10 の 16）。

---

## 7. 全体のブループリントへの影響

| 文書・図 | 案 A・折衷案で変わること | 案 B で変わること |
|---|---|---|
| [00](00-overview.md) 全体図 A-01 | ハブの中に「共通トランザクションの API」と「外部向けの入口」（折衷案）を書き足す | ハブのところを、**入口と共通サービス群**（サービス HUB をサービスに分けた形）に描き替える。MDM はその後ろの 1 サービスになる |
| 00 製品構成 A-03 | MDM の中身にモジュールを並べる | MDM と並んで、共通サービス群を描く |
| [02](02-system.md) §2 連携のしかた | 同期 API の用途に「共通トランザクション（即時）」を足す | 「各モジュールはハブを直接呼ばない。入口を通す」を規則に足す |
| [03](03-infrastructure.md) インフラ | ハブのコンテナの中身が増える。外部向けの入口（折衷案）を足す | 入口（API Gateway か ALB か未定）と、サービスごとのコンテナ、イベントの通り道を足す |
| [04](04-data.md) §3.3 | 与信・操作の記録を足すか（N22）、承認を足すか（04 の N3） | 同じ。加えて、置き場所の列を「ハブ」から「各サービス」に分ける |
| [06](06-ai-driven-future.md) | 変わらない | 知識（K5 アーキ標準）に、サービスの境界の決まりを足す |

**データ HUB（§5.0）を採るなら、どの案でも [02](02-system.md) §1 の「業務トランザクションの正本は各モジュール」と、ハブが持つ取引の範囲（02 §1・§5 は確定した結果の正規化コピー）を書き直す必要があります**（N29）。[03](03-infrastructure.md) は置き場所が決まってから直します（N27）。

**全体図 A-01 は、2026-12-16 にオーナー指示で描き直しました**（[00](00-overview.md) §1.2）。サービス HUB は破線の枠にし、中には両案に共通する機能（同期 API・共通トランザクション・イベント・仕訳ゲートウェイ）を並べただけで、**サービスの切り方・入口の位置・MDM と同じサービスか別か（方式 案 A / B / 折衷）は描いていません**。決まる前に描くと、どちらかの案を既定として読ませてしまうためです。**N21 が決まったら、枠の中身（入口と共通サービスの置き方）を描き足します。** A-03 とインフラ構成は N21 の後です。

---

## 8. 未決と、この文書が出す論点

### 8.1 依存する未決

| ID | 問い | 本書で仮に置いたこと |
|---|---|---|
| Q-40 | MDM にどこまで上げるか | 共通 6 件を上げる前提。候補 3 件のうち与信・操作の記録は N22、承認は 04 の N3 で判断 |
| Q-33 | ハブと各アプリの配信方式 | 即時は同期 API、それ以外はイベントか定時の処理（§2） |
| Q-34 | イベント配信基盤に何を使うか | 案 A・折衷案は PostgreSQL のジョブ表で始める（[02](02-system.md) §3） |
| Q-31 | 購買・在庫は対象か | 購買を仮に入れた（TR-20・21） |
| Q-39 | 会計・経費はどこに入るか | 会計・経費を仮に入れた（TR-60〜62） |
| 04 の N3 | 承認経路を共通の仕組みにするか | 承認の受付（TR-72）を共通の候補にした。決めるのは N3 |
| 04 の N5 | 在庫をハブに置く場合、引当をどのサービスが行うか | ハブ（案 A）または引当サービス（案 B）が行う前提 |
| 04 の N6 | 段階 1 でもローカルコピーを持たせるか（止まったときに何を続けるか） | N25 と一緒に決める |

### 8.2 起票していない候補

| ID | 問い | 決まらないと | 決める人 | 期限 |
|---|---|---|---|---|
| N20 | リアルタイムの線をどこに引くか | 同期 API の数と求める可用性が決まらない | オーナー + 業務 | 12/18 |
| N21 | サービス HUB を A / B / 折衷案のどれにするか（**費用の試算の後**） | 全体図・インフラ・連携の規則が描けない | オーナー + アーキ | 1/8 |
| N22 | 与信の消費と操作の記録を共通にするか（承認は N3） | ハブの範囲（Q-40）と 04 の一覧が決まらない | オーナー + 業務 | 12/25 |
| N25 | ハブ（入口）が止まったとき、引当・与信を使う受注をどうするか（04 の N6 と一緒に決める） | 02 §2 の継続の約束と両立しない | オーナー + アーキ | 1/8 |
| N26 | マスタを登録・変更する場所をどこにするか（§5.0） | 04 §5 のマスタの流れと 02 の「データハブ方式」の中身が決まらない | オーナー + アーキ | 1/8 |
| N27 | データ HUB の置き場所（同じ DB か別か）と同期の間隔。**P3 の費用の試算は同じ DB・別の DB の両方で出し、それを見て決める** | 03 のインフラ構成が決まらない | オーナー + アーキ | 1/8 |
| N28 | 両方で持つデータが食い違ったとき、どちらを正としどう突き合わせるか | 「唯一の正式データ」の意味と整合性の約束が決まらない | オーナー + アーキ | 1/8 |
| N29 | 個別の取引で、アプリの正本とデータ HUB の唯一の正式データのどちらが正か | 02 §1 と本書 §1.1 の正本の定義が決まらない | オーナー + アーキ | 1/8 |

[04](04-data.md) の N1〜N6、[06](06-ai-driven-future.md) の N10〜N14、[03](03-infrastructure.md) の N15〜N19 と同じく、台帳への起票はオーナーの判断を待ちます。

---

## 9. 用語

| 言葉 | 意味 |
|---|---|
| 7W2H | 本書では FromWhere・ToWhere と 5W2H（Who・What・When・Where・Why・How・How much）。**取引テーブルの項目（カラム）を整理する枠**（§1.2）。How much はお金、How はそれ以外の量 |
| ハブ＆スポーク | 中心（ハブ）を 1 つ置き、各アプリ（スポーク）はハブとだけつなぐ形。n 個のアプリを直接つなぐと最大 n(n−1)/2 本、ハブを通すと n 本 |
| 汎化 | 複数のテーブルに共通する列の組を、上位の型としてまとめること。下位のテーブルは上位の列をすべて持つ |
| **RLS**（Row Level Security・行レベルセキュリティ） | PostgreSQL の機能。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置き、SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない。本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式は Q-03）。表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（[03](03-infrastructure.md) §8.2・§10） |
| 引当 | 受注や製造指図のために、在庫を先に押さえておくこと |
| 与信 | 取引先ごとに、代金を後払いで受けてよい上限 |
| Outbox | 業務の更新と送るイベントを同じトランザクションで保存し、あとで送り出す方法（[02](02-system.md) §2） |
| 補償の処理（Saga） | 複数のサービスをまたぐ更新で、途中で失敗したときに、済んだ分を打ち消す処理を順に行う方法 |
| API の入口 | 外からの呼び出しを最初に受け、認証・認可・流量の制御・記録をしてから後ろのサービスへ渡すもの |
| モジュール | 1 つのサービスの中で、コードとデータの持ち主を分けた単位 |

---

## 10. このドキュメントで確認していないこと

1. **取引 23 件は、既存アプリ（販売のベータ版・生産の PoC・HCM）の実際の中身と照らしていません**（Q-29）。洗い出しは業務の一般的な流れからの想定です
2. **件数・同時実行数（§3.2 の頻度）は確かめていません**。同期 API の性能の要求は決められません
3. **線 1〜3 の時間（1 秒・数分・当日）は案**で、業務側の要求として確かめていません（N20）
4. **案 A・B の費用は試算していません。** 「大きい見込み」「小さい見込み」は動かすものの数からの推測です（事前整理の計画 1-6）
5. 与信・承認・操作の記録が、既存アプリのどこにあるか（または無いか）は確認していません
6. POS の売上（TR-40）を、レジが通信できないときにどう扱うか（あとからまとめて送るか）は考えていません
7. 案 B の入口に何を使うか（API Gateway・ALB・自前）と、その費用は確認していません
8. 折衷案の「切り出す条件」は例で、決めていません
9. §5.3 の「有利」の判定は筆者の評価で、観点ごとの重みはオーナーと合わせていません
10. TR-03（在庫の移動）を即時にしたのは、引当できる数に効くと考えたためです。出荷のように引当済みの在庫を出すだけなら、分の遅れでもよい可能性があります
11. **ハブが止まったときに受注を続けられるか（N25）は、両案とも未解決です。** [02](02-system.md) §2 の「本番で先に決める 3 点」の 1 は、同期 API を引当・与信に広げると成り立たなくなる可能性があります
12. 照会 API を複数の品目でまとめて引ける形にすれば N+1 を避けられる、というのは想定で、確かめていません
13. **同期 API の候補に挙げた AWS の機能（API Gateway の HTTP API・ECS Service Connect・内部 ALB・RDS Proxy・Cognito）の仕様と費用は、公式の文書で確かめていません**（§5.6）
14. **「SOE 系」を SoE（System of Engagement）と読んだのは筆者の解釈**で、オーナーに確かめていません。データ HUB が 02 の L5「共通データ基盤（データハブ）」に当たるという読みも同じです（§5.0）
15. 引当（TR-02）と与信の消費（TR-13）を「約定」、POS の売上（TR-40）を「金銭」に分けたのは筆者の判断で、別の読み方もあります（§6.2）
16. データ HUB を「共通ヘッダ + 種類ごとの明細」（§6.3 の案 3）で持つと全社の取引を引きやすい、というのは想定で、確かめていません
17. サービス HUB に入れる基準を「直接つなぐと絡まるか」に広げても §4 の仕分けが変わらない、というのは見立てで、23 件を新しい基準で 1 件ずつ当て直してはいません（§5.0 の 1）
18. §6 の汎化した列（ヘッダ・明細の列の組）は、既存アプリ（販売のベータ版・生産の PoC・HCM）のテーブルと照らしていません（Q-29）
19. §5.0 の 3 区分は**区分があることまでがオーナーの想定**で、各区分に何を入れるか（とくに操作の記録をデータ HUB だけにしたこと、マスタの写しの扱い）は筆者の案です
20. オーナーの「SCM 系の共通項目とトランザクション系の共通項目」の「項目」を、**共通の取引（処理）と読んだのは筆者の解釈**です。カラム（列）の意味だった可能性は確かめていません
21. 個別の取引でアプリの正本とデータ HUB のどちらが正か（N29）は決まっておらず、§1.1 の「個別トランザクション」の定義（正本は発生元のアプリ）はこのイメージの前の定義のままです

---

## 関連

- [事前整理の計画](../pre-project-plan.md) — 本書は柱 2 の 2-1
- [データアーキテクチャ](04-data.md) — 共通トランザクション 4 件の元
- [システム構成](02-system.md) — 連携の規則・DB の方針
