# 07 — 共通トランザクションとサービス HUB（7W2H で洗い出し、2 案を比べる）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| ドキュメント種別 | アーキテクチャ（**比較の素案。方式は未決**） |
| 文書 ID | **AR-07** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・E-1・G-3 |
| 対象 | 複数のアプリにまたがる取引（トランザクション）を、共通化するものと個別アプリに残すものに分け、リアルタイムが要るものを API で扱う構成を決める |
| 関連 | [全体像](00-overview.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [データアーキテクチャ](04-data.md) / [AI 駆動開発の将来像](06-ai-driven-future.md) / [事前整理の計画](../pre-project-plan.md) / [未決事項台帳](../open-questions.md) |

---

## 0. 先に結論

1. **取引を 23 件洗い出しました**（§3）。項目は **FromWhere（発生元のアプリ）・ToWhere（連携先のアプリ）と 5W2H** の 9 つです（オーナー指定 2026-12-16）
2. **仕分けの結果は、共通 6・共通の候補 3・個別 14 です**（個別のうち 1 件は他のアプリに出ない）。共通の 6 件は、[04](04-data.md) の共通トランザクション 4 件（在庫の移動・引当・ロット・伝票の連結）、在庫を**読む**側として分けた在庫の照会、[02](02-system.md) で同期 API にしていた採番です。**共通の候補 3 件のうち、与信と承認は 04 では個別**（P12 与信限度は販売、O15 承認経路は要判断で 04 の N3）でした。取引として見直すと複数のアプリが処理の途中で使うため、共通の候補に挙げ直しました。操作の記録は 04 の 63 件にありません
3. **リアルタイムかどうかは、許容する遅れの時間で線を引きます**（オーナー指定）。案として「即時（操作の応答の中・目安 1 秒）／分／時間／日次以降」の 4 段に分け、**即時の 7 件だけを同期 API** にします（§2）。線の位置は案で、決めていただく論点です（N20）
4. **同期 API を受ける場所（サービス HUB）を 2 案で比べました**（§5）。案 A は今のマスタ管理ハブを広げる、案 B は API の入口と共通サービスの層を新設する。**規模・整合性・未決への依存では A、障害の影響の分け方・外部公開・変更のしやすさでは B が有利**です。**費用は試算していません**（動かすものの数からは A が小さい見込み）
5. **推すのは「A で始め、B に切り出せる形にしておく」折衷案です**（§5.4）。ただし**決めるのはオーナー**で、ご指定どおり**費用の試算（[事前整理の計画](../pre-project-plan.md) P3）の後**に決めていただく段取りです。全体図 A-01・A-03 の描き直しはその後にします（§6）
6. **どちらの案でも、ハブ（入口）が止まると引当・与信を使う受注が止まります。** [02](02-system.md) §2 の「ハブが止まっても既存取引先の受注は続けられる」とどう両立させるかは、まだ決めていません（§5.5 の N25）

---

## 1. 何を整理するか

### 1.1 言葉の定義

| 言葉 | 本書での意味 |
|---|---|
| **共通トランザクション** | 2 つ以上のアプリが**書く**、または処理の途中で**最新の値を読む**取引。正本をどれか 1 つのアプリに置けない。**[04](04-data.md) §3.1 の定義（2 つ以上のアプリが書く）を広げています。** 04 §3.2 は照会だけのものを数えていませんが、本書は在庫の照会（TR-01）のように、処理の途中で最新の値が無いと進めないものも入れました |
| 個別トランザクション | 正本が発生元のアプリにある取引。他のアプリには、確定したあとで知らせる |
| **サービス HUB** | 共通トランザクションを **API で参照・更新させる**受け口。どこに置くか（今のハブか、新しい層か）が §5 の比較 |
| 同期 API | 呼んだ側が結果を待つ呼び出し。在庫の引当のように、答えが無いと操作が先に進めないもの |
| イベント | 確定した事実を後から知らせる仕組み。送る側は待たない（[02](02-system.md) §2） |

### 1.2 7W2H の項目

| 項目 | 何を書くか |
|---|---|
| Who | 誰が起こすか（人の役割、または自動） |
| What | 何の取引か |
| When | いつ・どのきっかけで |
| Where | どこで（本社・店舗・倉庫・工場・EC などの場所やチャネル） |
| Why | なぜ要るか（業務の目的） |
| **FromWhere** | 発生元のアプリ |
| **ToWhere** | 連携先のアプリ（ハブを含む） |
| How | どう記録し、どう連携するか |
| How much | どれだけ起きるか（多い／中／少。**件数は未確認**） |

これに判定の列として**許容する遅れ・区分・方式**を足します。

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

## 3. 取引の一覧（7W2H）

アプリの範囲は [00](00-overview.md) §3 の製品構成（ERP = 販売・生産・店舗、HCM、両者が共有する MDM）に、**未決の購買（Q-31）と会計・経費（Q-39）を仮に入れた**ものです。

### 3.1 誰が・何を・いつ・どこで・なぜ

| ID | 取引 | Who | What | When | Where | Why |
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

### 3.2 どこから・どこへ・どう・どれだけ、と判定

| ID | FromWhere | ToWhere | How | How much | 許容する遅れ | 区分 | 方式 |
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

> **「How much」の多い／中／少は、業務の性質からの想定です。** テナントあたりの件数・ピーク時の同時実行数は確かめていません。同期 API の性能の要求は、この数で決まります。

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

## 5. サービス HUB の 2 案

### 5.1 案 A — 今のハブを広げる

<!-- diagram:a-16 -->

<svg viewBox="0 0 1320 694" role="img" aria-label="案 A 今のハブを広げる。利用者は画面から業務アプリ（販売・生産・店舗・購買・HCM・会計と経費）を使う。販売・生産・店舗・購買は同期 API でハブサービスの共通トランザクションのモジュール（在庫の照会・引当・移動・ロット、与信は候補）を呼び、HCM は発令でマスタを更新し、仕訳ゲートウェイはイベントで会計へ仕訳を渡す。ハブには採番・伝票の連結・承認（候補）・操作の記録（候補）・イベントの送り出しもある。デプロイは 1 つで、Aurora の 1 クラスタにハブとアプリのスキーマが同居し、ハブの中（在庫・引当・与信）は 1 トランザクションにできるが、受注と引当は別のトランザクション。ハブが止まると登録・変更（採番・引当・移動・与信）と、それを使う受注が止まる。段階 1 の照会は hub の直接読みで続く。外部向けの入口は未整理。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="1064" y="100.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ（正本は各アプリ）</text>
  <rect x="180" y="236" width="1090" height="236" rx="7.08" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="194" y="460.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">ハブサービス（マスタ管理ハブ）— デプロイは 1 つ</text>
  <rect x="190" y="252" width="712" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="546" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通トランザクション（モジュール）</text><text x="546" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の照会・引当・移動・ロット（TR-01〜04）</text><text x="546" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">与信（TR-13・候補）</text>
  <rect x="926" y="252" width="160" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1006" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">マスタ</text><text x="1006" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">ゴールデン・共通コード</text><text x="1006" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">発令で所属を更新</text>
  <rect x="1110" y="252" width="160" height="86" rx="8.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1190" y="284.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="1190" y="298.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">確定イベントを</text><text x="1190" y="313.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">仕訳にして渡す</text>
  <rect x="190" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="270" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">採番</text><text x="270" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-71</text>
  <rect x="374" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="454" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">伝票の連結</text><text x="454" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-70</text>
  <rect x="558" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="638" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">承認</text><text x="638" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-72・候補</text>
  <rect x="742" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="822" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">操作の記録</text><text x="822" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">TR-73・候補</text>
  <rect x="926" y="354" width="160" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><text x="1006" y="375.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">イベントの送り出し</text><text x="1006" y="389.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">Outbox → ジョブ表</text>
  <text x="276" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">同期 API（参照・更新）</text>
  <text x="1012" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">発令</text>
  <text x="1196" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--muted)">仕訳（イベント）</text>
  <text x="22" y="340.4" text-anchor="start" font-size="9.5" fill="var(--muted)">外部向けの入口は未整理</text>
  <rect x="180" y="512" width="1090" height="74" rx="7.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA16)"/><g transform="translate(187,535) scale(1.16667,1.16667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="232" y="538.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL（1 クラスタ）</text><text x="232" y="552.8" text-anchor="start" font-size="9.7" fill="var(--muted)">hub ・ sales ・ prod ・ store ・ purch ・ hcm ・ acct のスキーマ</text><text x="232" y="567.1" text-anchor="start" font-size="9.7" fill="var(--muted)">ハブの中（在庫・引当・与信）は 1 トランザクションにできる。受注（sales）と引当は別のトランザクション</text>
  <text x="20" y="614.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">動かすもの</text>
  <text x="112" y="614.8" text-anchor="start" font-size="10.5" fill="var(--text)">ハブサービス 1 つ + 各アプリ。イベントは PostgreSQL のジョブ表で始められる（02 §3）</text>
  <text x="20" y="636.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">止まったとき</text>
  <text x="112" y="636.8" text-anchor="start" font-size="10.5" fill="var(--text)">ハブが止まると登録・変更（採番・引当・移動・与信）が止まり、それを使う受注も止まる（N25）。段階 1 の照会は hub の直接読みで続く</text>
  <text x="20" y="658.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">強み</text>
  <text x="112" y="658.8" text-anchor="start" font-size="10.5" fill="var(--text)">動かすものが少なく、運用費が小さい見込み（未試算）。在庫まわりを 1 トランザクションで扱える</text>
  <text x="20" y="683.4" text-anchor="start" font-size="9.5" fill="var(--muted)">青の太線 = 同期 API　灰の点線 = イベント　名前・API・サービスの切り方は案</text>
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

### 5.2 案 B — サービス HUB 層を新設する

<!-- diagram:a-17 -->

<svg viewBox="0 0 1320 682" role="img" aria-label="案 B サービス HUB 層を新設。業務アプリ（会計・経費はイベントで受けるだけ）と外部は API の入口（認証・認可・流量の制御・操作の記録・API の版）を同期 API で呼ぶ。入口の後ろに在庫サービス・引当サービス・与信サービス（候補）・承認サービス（候補）・MDM サービス・仕訳ゲートウェイが並び、サービスの間はイベントの通り道でつながり、仕訳ゲートウェイは通り道からイベントを受けて会計へ渡す。Aurora はサービスごとにスキーマ（または DB）を分け、サービスをまたいで 1 つのトランザクションにはできない。影響を分けられるが入口が止まると全部止まる。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA170" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA171" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA172" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA173" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA17" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">案 B — サービス HUB 層を新設: API の入口の後ろに、在庫・引当・マスタなどの共通サービスを並べる</text>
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
  <text x="1064" y="100.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ（正本は各アプリ）</text>
  <rect x="180" y="236" width="1090" height="52" rx="5.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="2" filter="url(#shA17)"/><text x="725" y="258.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">サービス HUB（API の入口）</text><text x="725" y="273.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">認証・認可・流量の制御・操作の記録・API の版</text>
  <text x="276" y="220.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">同期 API（参照・更新）</text>
  <text x="22" y="340.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">外部向けも同じ入口で</text>
  <rect x="190" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="270" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">在庫サービス</text><text x="270" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">照会・移動・ロット</text>
  <rect x="374" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="454" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">引当サービス</text><text x="454" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-02</text>
  <rect x="558" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="638" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">与信サービス</text><text x="638" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-13・候補</text>
  <rect x="742" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="822" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">承認サービス</text><text x="822" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">TR-72・候補</text>
  <rect x="926" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="1006" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">MDM サービス</text><text x="1006" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">マスタ・採番・連結</text>
  <rect x="1110" y="328" width="160" height="62" rx="6.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><text x="1190" y="355.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="1190" y="369.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">通り道から受ける</text>
  <rect x="180" y="424" width="1090" height="46" rx="4.6" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA17)"/><text x="725" y="443.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベントの通り道（サービスの間・会計へ）</text><text x="725" y="457.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">何を使うかは Q-34。サービスをまたぐ更新は補償の処理が要る</text>
  <text x="1080" y="308.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--muted)">仕訳はイベントで受け、会計へ（02 規則 1）</text>
  <rect x="180" y="500" width="1090" height="74" rx="7.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA17)"/><g transform="translate(187,523) scale(1.16667,1.16667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="232" y="526.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="232" y="540.8" text-anchor="start" font-size="9.7" fill="var(--muted)">サービスごとにスキーマ（または DB）を分ける。分けるかは未決</text><text x="232" y="555.1" text-anchor="start" font-size="9.7" fill="var(--muted)">サービスをまたいで 1 つのトランザクションにはできない</text>
  <text x="20" y="602.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">動かすもの</text>
  <text x="112" y="602.8" text-anchor="start" font-size="10.5" fill="var(--text)">入口 1 つ + 共通サービス 5〜6 つ + イベントの通り道 + 各アプリ</text>
  <text x="20" y="624.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">止まったとき</text>
  <text x="112" y="624.8" text-anchor="start" font-size="10.5" fill="var(--text)">在庫だけ・与信だけ、と影響を分けられる。ただし入口が止まると全部止まる（N25 は同じく残る）</text>
  <text x="20" y="646.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">強み</text>
  <text x="112" y="646.8" text-anchor="start" font-size="10.5" fill="var(--text)">サービスごとに変え、増やし、外部に出せる。境界が 06 の知識の単位と揃えやすい</text>
  <text x="20" y="671.4" text-anchor="start" font-size="9.5" fill="var(--muted)">青の太線 = 同期 API　灰の点線 = イベント　名前・API・サービスの切り方は案</text>
  <path d="M170,68 L176,68 L176,140 L190,140" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA173)"/>
  <path d="M270,184 L270,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M454,184 L454,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M638,184 L638,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M822,184 L822,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M1006,184 L1006,236" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA171)"/>
  <path d="M170,262 L180,262" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA170)"/>
  <path d="M270,288 L270,328" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M454,288 L454,328" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M638,288 L638,328" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M822,288 L822,328" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M1006,288 L1006,328" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA171)"/>
  <path d="M230,390 L230,424" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M414,390 L414,424" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M598,390 L598,424" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M782,390 L782,424" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M966,390 L966,424" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M1150,424 L1150,390" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
  <path d="M1190,470 L1190,500" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA172)"/>
</svg>

<!-- /diagram:a-17 -->

アプリと共通の処理の間に **API の入口**を立て、その後ろに在庫・引当・与信・承認・MDM・仕訳ゲートウェイを**別々のサービス**として置きます。MDM ハブはマスタに専念します。

### 5.3 比べる

| 観点 | 案 A ハブを広げる | 案 B サービス HUB 層 | 有利 |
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

**02 §3 で捨てた「全部を同期 API」との違い**: 本書は同期 API を即時の 7 件に絞っています。ただし在庫の照会を明細の行ごとに呼ぶと、捨てた理由と同じ N+1 になります。**照会 API は複数の品目をまとめて引ける形にする**想定です（未確認）。

---

## 6. 全体のブループリントへの影響

| 文書・図 | 案 A・折衷案で変わること | 案 B で変わること |
|---|---|---|
| [00](00-overview.md) 全体図 A-01 | ハブの中に「共通トランザクションの API」と「外部向けの入口」（折衷案）を書き足す | アプリとハブの間に**サービス HUB の層**を新しく描く。MDM はその後ろの 1 サービスになる |
| 00 製品構成 A-03 | MDM の中身にモジュールを並べる | MDM と並んで、共通サービス群を描く |
| [02](02-system.md) §2 連携のしかた | 同期 API の用途に「共通トランザクション（即時）」を足す | 「各モジュールはハブを直接呼ばない。入口を通す」を規則に足す |
| [03](03-infrastructure.md) インフラ | ハブのコンテナの中身が増える。外部向けの入口（折衷案）を足す | 入口（API Gateway か ALB か未定）と、サービスごとのコンテナ、イベントの通り道を足す |
| [04](04-data.md) §3.3 | 与信・承認・操作の記録を足すか（N22） | 同じ。加えて、置き場所の列を「ハブ」から「各サービス」に分ける |
| [06](06-ai-driven-future.md) | 変わらない | 知識（K5 アーキ標準）に、サービスの境界の決まりを足す |

**全体図は、N21 が決まってから描き直します。** 決まる前に描くと、どちらかの案を既定として読ませてしまうためです。

---

## 7. 未決と、この文書が出す論点

### 7.1 依存する未決

| ID | 問い | 本書で仮に置いたこと |
|---|---|---|
| Q-40 | MDM にどこまで上げるか | 共通 6 件を上げる前提。候補 3 件は N22 で判断 |
| Q-33 | ハブと各アプリの配信方式 | 即時は同期 API、それ以外はイベントか定時の処理（§2） |
| Q-34 | イベント配信基盤に何を使うか | 案 A・折衷案は PostgreSQL のジョブ表で始める（[02](02-system.md) §3） |
| Q-31 | 購買・在庫は対象か | 購買を仮に入れた（TR-20・21） |
| Q-39 | 会計・経費はどこに入るか | 会計・経費を仮に入れた（TR-60〜62） |
| 04 の N3 | 承認経路を共通の仕組みにするか | 承認の受付（TR-72）を共通の候補にした。決めるのは N3 |
| 04 の N5 | 在庫をハブに置く場合、引当をどのサービスが行うか | ハブ（案 A）または引当サービス（案 B）が行う前提 |
| 04 の N6 | 段階 1 でもローカルコピーを持たせるか（止まったときに何を続けるか） | N25 と一緒に決める |

### 7.2 起票していない候補

| ID | 問い | 決まらないと | 決める人 | 期限 |
|---|---|---|---|---|
| N20 | リアルタイムの線をどこに引くか | 同期 API の数と求める可用性が決まらない | オーナー + 業務 | 12/18 |
| N21 | サービス HUB を A / B / 折衷案のどれにするか（**費用の試算の後**） | 全体図・インフラ・連携の規則が描けない | オーナー + アーキ | 1/8 |
| N22 | 与信の消費と操作の記録を共通にするか（承認は N3） | ハブの範囲（Q-40）と 04 の一覧が決まらない | オーナー + 業務 | 12/25 |
| N25 | ハブ（入口）が止まったとき、引当・与信を使う受注をどうするか（04 の N6 と一緒に決める） | 02 §2 の継続の約束と両立しない | オーナー + アーキ | 1/8 |

[04](04-data.md) の N1〜N6、[06](06-ai-driven-future.md) の N10〜N14、[03](03-infrastructure.md) の N15〜N19 と同じく、台帳への起票はオーナーの判断を待ちます。

---

## 8. 用語

| 言葉 | 意味 |
|---|---|
| 7W2H | 本書では FromWhere・ToWhere と 5W2H（Who・What・When・Where・Why・How・How much） |
| 引当 | 受注や製造指図のために、在庫を先に押さえておくこと |
| 与信 | 取引先ごとに、代金を後払いで受けてよい上限 |
| Outbox | 業務の更新と送るイベントを同じトランザクションで保存し、あとで送り出す方法（[02](02-system.md) §2） |
| 補償の処理（Saga） | 複数のサービスをまたぐ更新で、途中で失敗したときに、済んだ分を打ち消す処理を順に行う方法 |
| API の入口 | 外からの呼び出しを最初に受け、認証・認可・流量の制御・記録をしてから後ろのサービスへ渡すもの |
| モジュール | 1 つのサービスの中で、コードとデータの持ち主を分けた単位 |

---

## 9. このドキュメントで確認していないこと

1. **取引 23 件は、既存アプリ（販売のベータ版・生産の PoC・HCM）の実際の中身と照らしていません**（Q-29）。洗い出しは業務の一般的な流れからの想定です
2. **件数・同時実行数（How much）は確かめていません**。同期 API の性能の要求は決められません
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

---

## 関連

- [事前整理の計画](../pre-project-plan.md) — 本書は柱 2 の 2-1
- [データアーキテクチャ](04-data.md) — 共通トランザクション 4 件の元
- [システム構成](02-system.md) — 連携の規則・DB の方針
