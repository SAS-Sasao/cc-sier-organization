# 05 — データの置き場所と管理（サービス HUB・データ HUB、メタデータと MDM の将来像）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-16（文書の再編。旧 07 の 2 つの HUB と全体への影響を §1・§3 に、旧 04 §5「アーキテクチャに当てはめる」を §2 に統合。旧 05 の本文は §4〜§13 へ番号を 3 つずらした。オーナー指示） |
| ドキュメント種別 | アーキテクチャ（§1 は**比較の素案。方式は未決**、§4〜§9 は将来像。v0.1 叩き台） |
| 文書 ID | **AR-05** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・E-1・G-3 |
| 対象 | [04 データモデル](04-data.md)で仕分けたマスタと取引を、**どこに置き・どう流すか**（リアルタイムの共通はサービス HUB、唯一の正式データはデータ HUB。同期 API の技術。スキーマと読み書きの経路）と、**意味（メタデータ）も含めてどう管理し、人と AI エージェントが同じ定義で使えるようにするか** |
| 決めたいこと | サービス HUB の方式（N21）とデータ HUB の置き場所（N27）の判断材料。どの製品・サービスを、いつから使う候補にするか。**決定ではありません** |
| 関連 | [04 データモデル](04-data.md) / [00 全体像](00-overview.md) / [02 システム構成](02-system.md) / [03 インフラ構成](03-infrastructure.md) / [06 AI 駆動開発の将来像](06-ai-driven-future.md) / [事前整理の計画](../pre-project-plan.md) / [未決事項台帳](../open-questions.md) |

> **§4 以降（メタデータと MDM の将来像）の出発点は、re:Invent 2026 前後に一般提供が始まった AWS の 2 つの機能です**（Glue Data Catalog の業務文脈と、AWS Context）。
> 紹介記事 2 本と AWS の公式ドキュメントを原文で読んで書きました（§13）。**どの製品も手元で動かしていません。**

---
## 0. 先に結論

**置き場所 — 2 つの HUB（§1〜§3。2026-12-16 に旧 07・旧 04 §5 から移した）**

1. **オーナーのイメージ（12/16 夕〜夜）では、HUB は 2 つです**（§1.0・図 A-23）。データは「サービス HUB だけ」「両方」「データ HUB だけ」の 3 区分に分かれる想定です。
   - **サービス HUB**（SoE 側。SoE は筆者の解釈）: 各アプリは自分のデータを持つ。ただしアプリ同士を直接（P2P）つなぐとスパゲッティになるので、**複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**をここで整理し、アプリ同士はここを通してつなぐ。オーナーの言葉は「SCM 系の共通項目とトランザクション系の共通項目」で、どの取引を当てるかは筆者の当てはめ（§1.0）。即時の同期 API（[04](04-data.md) §5.3）もここで受ける
   - **データ HUB**（SoR 側。同じく筆者の解釈）: マスタも取引も含めて、時間または日次で同期した**唯一の正式データ**。**マスタと「両方」で持つデータは、データ HUB が完全な正本（D-13）。個別の取引の正本は発生元のアプリで、データ HUB へ同期する（D-14）**（どちらも 2026-12-16 オーナー決定）。「唯一の正式データ」は全社で参照・集計するときの唯一の場所、正本は取引を登録・訂正する場所、と分けて使います（オーナー確認 2026-12-16）。**データ HUB に残すのは個別アプリの業務ロジックの結果だけで、データを算出する計算ロジックはアプリが持ちます（D-15）**
   
   以下の 2 案（§1.1〜§1.5）はこのイメージより前の整理です。**サービス HUB の作り方（1 つにまとめるか、サービスに分けるか）の比較**として読み替えます（§1.0）。
   案 A は今のマスタ管理ハブを広げる、案 B は共通ごとにサービスに分けて API の入口を置く。**規模・整合性・未決への依存では A、障害の影響の分け方・外部公開・変更のしやすさでは B が有利**です。**費用は試算していません**（動かすものの数からは A が小さい見込み）
2. **推すのは「A で始め、B に切り出せる形にしておく」折衷案です**（§1.4）。ただし**決めるのはオーナー**で、ご指定どおり**費用の試算（[事前整理の計画](../pre-project-plan.md) P3）の後**に決めていただく段取りです。A-03 とインフラ構成の描き直しはその後にします（§3。全体図 A-01 は 2026-12-16 のオーナー指示で、サービス HUB を方式に寄せない形で先に描き直した）
3. **同期 API の技術は、HTTPS + JSON（REST・契約は OpenAPI）と利用者の JWT を推します**（§1.6・図 A-21）。入口（自前・API Gateway・ALB）と実装の枠組みは未決です
4. **どちらの案でも、ハブ（入口）が止まると引当・与信を使う受注が止まります。** [02](02-system.md) §2 の「ハブが止まっても既存取引先の受注は続けられる」とどう両立させるかは、まだ決めていません（§1.5 の N25）

**管理 — メタデータと MDM の将来像（§4〜§9）**

5. **MDM とメタデータ管理は別の仕事です。** MDM は「値の正本」（この品目の正式名称は何か）、メタデータ管理は「意味の正本」（「純売上」とは何か、どのテーブルを使うべきか、誰が決めるか）を扱います。[04](04-data.md) は前者を整理しました。本書は後者を足して、2 つをつなぎます
6. **中心の候補は AWS Glue Data Catalog です。** 自動検出・業務文脈（用語集・フォーム・参照リンク）・検索は 2026-11-29 に一般提供が始まりました（商用 32 リージョン）。**Aurora のテーブルの中身（列・キー・制約・行レベルセキュリティの設定）を取り込む部分はプレビュー**で、東京を含む 9 リージョンが対象です。04 の表の列（区分・決める人・正本・履歴）は、そのままフォームの項目にできると想定しています（§7）
7. **AI エージェントへの橋渡しは 2 通りあります。** Claude Code が Glue の検索 API を直接呼ぶ形（re:Invent のデモの形）と、AWS Context を MCP でつなぐ形です。**AWS Context は東京リージョンで提供されていません**（2026-12-01 時点で 3 リージョンのみ）。顧客のデータの置き場所を東京に限るなら、当面は前者が候補です。**ただし、Glue の検索 API が東京で使えることが前提で、これは確認できていません**（§12.1 の 2）
8. **定義の原本は GitHub に置くのがよいと考えます。** 用語集とデータの約束ごとをファイルにし、PR で承認し、Actions でカタログへ反映します。Glue の参照リンクは Git の文書を指せることを公式ドキュメントで確認しました
9. **名寄せには AWS Entity Resolution が候補になります**（ルールや機械学習で同じ相手を結ぶ）。ただし東京で使えるかは確認できていません
10. **これらは「開発・運用する側」の道具です。顧客ごとの業務用語は別に考える必要があります。** Glue の既定のカタログは AWS アカウント × リージョンに 1 つで（外部のカタログは追加できる）、GrowthNow は 1 つの DB を多数のテナントで共有します。テナントごとに見える範囲を分けられるかは確認していません。顧客が自分の言葉で指標を定義する仕組みは、製品の中に作ることになると想定しています（Q-06）

---

## 1. サービス HUB とデータ HUB

**2026-12-16 の文書再編で、旧 07 §5 をここへ移しました。** どの取引を共通にするか（洗い出し・仕分け・7W2H・汎化）は [04](04-data.md) §5 にあります。

### 1.0 オーナーのイメージ（2026-12-16 夕）— 2 つの HUB

**図 A-23** サービス HUB とデータ HUB

<!-- diagram:a-23 -->

<svg viewBox="0 0 1400 914" role="img" aria-label="サービス HUB とデータ HUB のオーナーのイメージ。利用者と外部は業務アプリ（販売・生産・店舗・購買・HCM・会計と経費）を使い、各アプリは自分のデータを持ち取引の正本はアプリ（D-14）だが、アプリ同士は直接つながない。サービス HUB は複数のアプリが使い、アプリごとに持つと絡まる共通を整理する中継点で、筆者の当てはめでは SCM の共通（在庫の照会・引当・在庫の移動・ロット）と取引の共通（与信・採番・承認の受付）、アプリ間の中継を持ち、同期 API で呼ばれる。会計・経費は同期 API を呼ばず、仕訳ゲートウェイからイベントで仕訳を受ける。確定した取引とサービス HUB の結果は、イベントと定時の同期で時間または日次にデータ HUB へ送られる。データ HUB はマスタ（MDM）・トランザクション・伝票の連結・履歴を持つ唯一の正式データ（マスタと両方で持つデータは完全な正本 D-13、取引はアプリから同期した写し D-14、残すのは業務ロジックの結果だけ D-15）で、マスタを各アプリへ配信し、分析・AI・BI が読む。下段は持つ場所の 3 区分の案で、サービス HUB だけ（採番の連番・冪等キー・流量と認可の状態・中継の送り状態）、両方（在庫の数・引当・ロット・与信の残り・承認の途中。いまの値はサービス HUB、正式はデータ HUB）、データ HUB だけ（マスタのゴールデン・個別アプリの確定取引・伝票の連結・操作の記録・履歴・残高の集計）。右上は 6 アプリを直接つなぐと 15 本、サービス HUB を通すと 6 本という比較。SoE と SoR はオーナーの言葉からの解釈。" style="width:100%;height:auto;min-width:min(100%,1148px);max-width:1400px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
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
  <text x="180" y="127.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">業務アプリ — それぞれ自分のデータを持つ（取引の正本はアプリ。D-14）。アプリ同士は直接つながない</text>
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
  <rect x="170" y="486" width="930" height="70" rx="7" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA23)"/><g transform="translate(177,511) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="204" y="511.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">確定した取引とマスタの変更を送る</text><text x="204" y="524.6" text-anchor="start" font-size="9.2" fill="var(--muted)">イベント（Outbox）と定時の同期。間隔は N27（時間・日次）。会計へは仕訳ゲートウェイの 1 経路（02 規則 1）</text><text x="204" y="538.2" text-anchor="start" font-size="9.2" fill="var(--muted)">伝票の連結 TR-70・操作の記録 TR-73 は分の遅れ（置き場所は §1.0）</text>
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
  <rect x="574" y="750" width="392" height="104" rx="10.4" fill="color-mix(in srgb,#5b6ea8 18%,var(--bg2))" stroke="#5b6ea8" stroke-width="2" filter="url(#shA23)"/><text x="586" y="786.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">両方（いまの値はサービス HUB、正式はデータ HUB）</text><text x="586" y="799.0" text-anchor="start" font-size="8.7" fill="var(--muted)">在庫の数・引当・ロット・与信の残り・承認の途中</text><text x="586" y="811.9" text-anchor="start" font-size="8.7" fill="var(--muted)">即時に読み書きし、確定分を時間・日次で同期</text><text x="586" y="824.8" text-anchor="start" font-size="8.7" fill="var(--muted)">食い違ったら同期済みのデータ HUB が正（D-13）</text>
  <rect x="978" y="750" width="392" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shA23)"/><text x="990" y="786.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">データ HUB だけ</text><text x="990" y="799.0" text-anchor="start" font-size="8.7" fill="var(--muted)">マスタのゴールデン・確定取引（アプリから同期。D-14）</text><text x="990" y="811.9" text-anchor="start" font-size="8.7" fill="var(--muted)">伝票の連結・操作の記録・履歴・残高（結果）</text><text x="990" y="824.8" text-anchor="start" font-size="8.7" fill="var(--muted)">業務ロジックの結果だけ。計算はアプリ（D-15）</text>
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
| 時間 | 即時（同期 API。[04](04-data.md) §5.3 の線 1）と、アプリ間のイベントの中継 | 時間・日次（間隔は N27） |
| 技術 | 同期 API は §1.6・図 A-21 | Aurora PostgreSQL の想定（筆者の仮置き。03 の DB に合わせた）。同じ DB の別スキーマか、別の DB かは N27 |

**どちらの HUB で持つか — 3 区分**（オーナーの想定 12/16 夜。各区分に何を入れるかは筆者の案）

| 区分 | 何を持つか（案） | 理由 |
|---|---|---|
| **サービス HUB だけ** | 採番の連番、冪等キー、流量の制御と認可の状態、イベントの中継の送り状態（Outbox） | 業務の記録ではなく、サービス HUB を動かすための状態。正式なデータとして残す意味が薄い |
| **両方** | 在庫の数・引当・ロット・与信の残り・承認の途中（[04](04-data.md) §5.5 の共通・共通の候補のうち、在庫の照会・引当・移動・ロット・与信・承認。採番・伝票の連結・操作の記録は別の区分） | **いまの値（即時に読み書きする値）はサービス HUB、正式な記録はデータ HUB**。確定した分を時間または日次でデータ HUB へ同期する |
| **データ HUB だけ** | マスタのゴールデン（[04](04-data.md) の 23 件）・共通コード、個別アプリの確定した取引（受注・出荷・請求・仕訳・給与・勤怠・POS など）、伝票の連結（TR-70）、操作の記録（TR-73）、履歴、残高（アプリが計算した結果） | 即時には要らない正式な記録。アプリ同士で即時にやりとりしないもの。**業務ロジックの結果だけを残し、計算ロジックと計算途中のデータはアプリに置く（D-15）** |

**「両方」で持つものは、同期の間はサービス HUB の値のほうが新しくなります。** 2026-12-16 にオーナーが**データ HUB を完全な正本とする**と決めました（D-13、旧 N28）。正とするのは同期が済んだ時点の値と読んでいます（筆者の読み）。食い違ったとき、サービス HUB にあってまだ同期していない値（直近の引当など）をどう扱うか、突き合わせの手順（在庫の棚卸しのように差を出して直すか）は決めていません。
マスタは「データ HUB だけ」に置き、サービス HUB とアプリへは配信する案にしましたが、サービス HUB が品目・取引先を即時に引く必要があるため、**写しを持つなら「両方」に移ります**（N26 と一緒に決める）。

**「ハブ」という言葉の対応**: [04](04-data.md) §5.3〜§5.5・§5.6 と図 A-16〜A-18・A-22 の「ハブ」「`hub`」は、[03](03-infrastructure.md) §4.1 の `hub` スキーマ（今のマスタ管理ハブ）を指します。`hub` にはマスタ（本節ではデータ HUB）と在庫の移動・残高（本節では両方）が同居しており、本節のイメージではサービス HUB とデータ HUB に分かれます。どう分けるかは N27 です。

**前の整理との違い（読み替え）**

1. **サービス HUB に入れる基準**を、「即時かどうか」（[04](04-data.md) §5.3）から「**直接つなぐと絡まるかどうか**」に広げます。[04](04-data.md) §5.5 の仕分け（共通 6・候補 3）は、両方の基準で同じ結果になると見ています（共通の 6 件はどれも複数のアプリが書くか、途中で読む）。基準を変えて結果が変わる取引があるかは確かめていません
2. **§1.1〜§1.5 の 2 案は、サービス HUB の作り方の比較**として残します。案 A は「サービス HUB を 1 つのサービスにまとめる」、案 B は「共通ごとにサービスに分け、入口を置く」と読み替えます
3. **案 A は「マスタ管理ハブを広げる」でした。** このイメージでは、**マスタの正式なデータはデータ HUB** に置きます。マスタを**登録・変更する場所**（データ HUB で登録して配信するか、サービス HUB で受けてデータ HUB に同期するか）は決まっていません（N26）
4. [02](02-system.md) の「マスタはデータハブ方式」と [02](02-system.md) §4 の L5「共通データ基盤（データハブ）」（2026-12-16 に「データ基盤。hub がデータ HUB」へ改名）は、本節のデータ HUB に当たると読んでいます（未確認）。**02 も §1・§5 で、確定した取引の結果（受注明細 ID・数量・製造指図 ID・仕訳 ID など）の正規化コピーをハブに持たせています。** 本節で変わるのは、それを**時間・日次で同期した「唯一の正式データ」と位置づけ、全アプリの確定した取引の結果を持たせる**点です。**D-15（2026-12-16）で、データ HUB に残すのは業務ロジックの結果だけ、計算ロジックはアプリと決まった**ので、02 の「確定した結果の正規化コピー」と考え方は同じです。02 §1 の「業務トランザクションの正本は各モジュール」は **D-14（2026-12-16）でそのまま採り**、データ HUB の取引はアプリの正本から同期した写しと決まりました
5. 伝票の連結（TR-70）と操作の記録（TR-73）は分の遅れでよい共通です（[04](04-data.md) §5.3）。**サービス HUB で受けるか、データ HUB に直接送るか**は決めていません（N27）

**なぜ 2 つに分けるのか（筆者の理解）**: SoE は止まらないこと、SoR は正しく 1 つであることが要求の中心で、求めるものが違います。同じ DB に置けば作りは小さく、別に置けば片方の負荷や障害がもう片方に響きにくくなります。どちらにするかは N27 で、**費用は試算していません**。


### 1.1 （サービス HUB の作り方）案 A — 今のハブを広げる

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
  <rect x="20" y="122" width="150" height="112" rx="11.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8" filter="url(#shA16)"/><text x="95" y="155.6" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">同期 API の技術</text><text x="95" y="168.5" text-anchor="middle" font-size="8.7" fill="var(--muted)">HTTPS + JSON（REST）</text><text x="95" y="181.4" text-anchor="middle" font-size="8.7" fill="var(--muted)">契約は OpenAPI</text><text x="95" y="194.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">利用者の JWT（Cognito）</text><text x="95" y="207.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">候補は §1.6・A-21</text>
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

### 1.2 （サービス HUB の作り方）案 B — 共通ごとにサービスに分け、入口を置く（元の名前: サービス HUB 層を新設）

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
  <rect x="20" y="122" width="150" height="112" rx="11.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8" filter="url(#shA17)"/><text x="95" y="155.6" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">同期 API の技術</text><text x="95" y="168.5" text-anchor="middle" font-size="8.7" fill="var(--muted)">HTTPS + JSON（REST）</text><text x="95" y="181.4" text-anchor="middle" font-size="8.7" fill="var(--muted)">契約は OpenAPI</text><text x="95" y="194.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">利用者の JWT（Cognito）</text><text x="95" y="207.3" text-anchor="middle" font-size="8.7" fill="var(--muted)">候補は §1.6・A-21</text>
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

### 1.3 比べる

| 観点 | 案 A ハブを広げる（1 つにまとめる） | 案 B サービスに分ける（入口を置く） | 有利 |
|---|---|---|---|
| **規模**（動かすものの数） | ハブサービス 1 つ + 各アプリ | 入口 1 + 共通サービス 5〜6 + イベントの通り道 + 各アプリ | A |
| **初期の開発** | 小さい。ハブにモジュールを足す | 大きい。サービス間の約束（API）・補償の処理・入口の設定が要る | A |
| **運用費**（AWS。**未試算**） | 動かすものが少なく、小さい見込み。イベントはジョブ表で始められる（[02](02-system.md) §3）。「運用対象の数がそのまま粗利を削る」（02 §3）に沿う | サービスごとのコンテナ・入口の課金・監視の対象が増え、大きい見込み | A（見込み） |
| **整合性** | **ハブの中（在庫の移動・引当・ロット・与信）は 1 トランザクションにできる。** ただし受注（販売のスキーマ）と引当は、ハブを API で呼ぶ以上**別のトランザクション**です（[03](03-infrastructure.md) §4.1、[02](02-system.md) §2）。受注と引当の食い違いを直す処理は両案で要る | 在庫と引当・与信もサービスが別なら 1 トランザクションにできない。補償の処理（Saga）が要る箇所が A より多い | A（小） |
| **性能**（応答） | 呼び出しは 1 段 | 入口を通る分 1 段多い。サービスをまたぐ呼び出しが増える | A |
| **止まったときの影響** | ハブのサービスが止まると、**登録・変更**（採番・引当・移動・与信）が同時に止まる。[02](02-system.md) §3 の段階 1 では、照会は `hub` スキーマを読み取り専用で直接読むので続く（§2.4 の 3） | 在庫だけ・与信だけ、と分けられる。ただし**入口が止まると全部止まる** | B |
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

### 1.4 折衷案（推し）— A で始め、B に切り出せる形にしておく

| やること | 何のためか |
|---|---|
| ハブサービスは 1 つのまま、中を**モジュール**（マスタ・在庫・与信・承認・連結・採番）に分け、**スキーマもモジュールごと**にする | 後で 1 つだけ外に出すとき、データの持ち主がはっきりしているように |
| **API の道筋をモジュールごとに分ける**（例: `/inventory/…`・`/master/…`） | 切り出したとき、呼ぶ側を変えずに行き先だけ変えられるように |
| **外部向けの入口だけは最初から分ける** | 外部公開（キントーン化）の認可・流量・監査を、内部の呼び出しと混ぜないため |
| モジュールをまたぐ更新は、**同じ DB のトランザクションの中だけ**で許す | 切り出すモジュールは、その時点で補償の処理に作り直す。どれがまたいでいるかを一覧にしておく |
| **切り出す条件を先に決めておく**（例: 1 モジュールの負荷が全体の半分を超える、外部に単独で出す） | 「いつか分ける」で終わらせない |

**推す理由**: @8,000 円で運用対象の数を抑えることは、**今の決め方（[02](02-system.md) §3）の中心**です。在庫まわり（移動・引当・ロット・与信）を 1 つのトランザクションで扱えることと、イベント基盤（Q-34）を後回しにできることも A の側にあります。B の利点のうち外部公開は、入口を分ければ A でも取れます。監査は外部からの呼び出しについては取れますが、内部の呼び出しはハブ側で記録することになり、B ほど一か所にはまとまりません。止まったときの影響を分ける利点は取れませんが、**分けるべき負荷や障害が実際に見えてから切り出す**ほうが、先にサービスを分けて運用費を払い続けるより安いと考えます。

> **この推しは、費用を試算していない比較に基づいています。** 費用の差が小さいと分かれば、B の評価は上がります（事前整理の計画 1-6 で試算する）。

### 1.5 決めていただくこと

| ID | 問い | 選択肢 | 決まらないと |
|---|---|---|---|
| **N21** | サービス HUB をどの形にするか | A / B / 折衷案（推し） | 全体図 A-01・A-03、03 のインフラ構成、02 の連携の規則が描けない |
| **N20** | リアルタイムの線（線 1〜3）をどこに引くか | 案（1 秒・数分・当日）のまま / 変える | 同期 API の数と、ハブ（入口）に求める可用性が決まらない |
| **N22** | 与信の消費と操作の記録を共通にするか（承認は 04 の N3 で決める） | 両方 / 一部 / 個別アプリに残す | 04 の P12 の判定を変えるか、ハブの範囲（Q-40）が決まらない |
| **N25** | ハブ（入口）が止まったとき、引当・与信を使う受注をどうするか（**04 の N6 と同じ問いを、引当・与信に広げたもの。N6 と一緒に決める**。N6 に吸収してもよい） | 仮受付で登録し復旧後に引当 / 止める / 一部の品目だけ止める | [02](02-system.md) §2 の「既存取引先の受注は続けられる」と、同期 API の範囲が両立しない |
| **N26** | マスタを登録・変更する場所をどこにするか（§1.0 の 3） | データ HUB で登録して配信 / サービス HUB で受けてデータ HUB へ同期 / 各アプリで登録してデータ HUB で名寄せ | §2 のマスタの流れと、02 の「データハブ方式」の中身が決まらない |
| **N27** | データ HUB の置き場所と同期の間隔（§1.0） | 同じ Aurora の別スキーマ / 別の DB。間隔は時間 / 日次 / 取引ごとに変える | 03 のインフラ構成と費用の試算（P3）、分の遅れの共通（TR-70・73）の行き先が決まらない |
| **N28 → D-13（決定）** | 「両方」で持つデータ（在庫・引当・与信の残りなど）で、データ HUB とサービス HUB の値が食い違ったとき、どちらを正としどう突き合わせるか | **データ HUB を完全な正本とする**（2026-12-16 オーナー）。残りは、まだ同期していない値の扱いと突き合わせの手順 | — |
| **N29 → D-14（決定）** | 個別の取引（受注・仕訳など）で、**発生元のアプリの正本**とデータ HUB の「唯一の正式データ」はどちらが正か。訂正・取消はどちらで行うか | **個別アプリを正本とし、データ HUB へ同期する**（2026-12-16 オーナー。アプリが最初の入り口のため） | — |

**02 §3 で捨てた「全部を同期 API」との違い**: [04](04-data.md) §5.3 は同期 API を即時の 7 件に絞っています。ただし在庫の照会を明細の行ごとに呼ぶと、捨てた理由と同じ N+1 になります。**照会 API は複数の品目をまとめて引ける形にする**想定です（未確認）。

### 1.6 同期 API の技術（候補）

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
  <rect x="20" y="194" width="184" height="74" rx="7.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA21)"/><g transform="translate(27,201) scale(0.75,0.75) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="50" y="209.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">外部</text><text x="50" y="222.4" text-anchor="start" font-size="8.7" fill="var(--muted)">顧客のアドオン・他社</text><text x="50" y="235.3" text-anchor="start" font-size="8.7" fill="var(--muted)">外部向けの入口は分ける（§1.4）</text>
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
  <text x="20" y="494.6" text-anchor="start" font-size="10" fill="var(--muted)">緑の太枠 = 推し　橙の太枠 = いまの仮置き（03）　点線 = 候補　緑の矢印 = 推し・仮置きの経路（案 A で始める折衷案 §1.4 の場合）。アプリ → ハブは、画面からの呼び出しを受けた業務アプリが共通を呼ぶ段　｜　AWS の各機能の仕様と費用は公式で確かめていない</text>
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
| 入口 | **自前の API ゲートウェイ（ECS on Fargate・Python。03 の仮置き）** | Amazon API Gateway（HTTP API）・ALB だけ | 自前は監査・課金計測（従量課金の根拠）を自分で持てる。API Gateway は JWT の検証と流量の制御を任せられるが、呼び出し単位で課金される（**費用は未試算**）。ALB だけは安いが、監査と計測を各サービスに散らすことになる。**API Gateway は [03](03-infrastructure.md) §9 で一度採らなかった案**で、見直す条件は「利用量に応じた課金や公開 API が要るとき」。外部公開（キントーン化。Q-01・Q-17）と従量課金を目指すなら、この条件に当たる可能性がある。§12.2 の未確認 7 と同じ問い |
| 業務アプリ（受ける側） | **Python + ASGI（FastAPI など。枠組みは未決）**（03 §4 の仮置き）。生産管理は **Java**（仮置き・Q-38） | — | 入口（[03](03-infrastructure.md) の流れ 3: CloudFront → ALB → API ゲートウェイ → 業務アプリ）の先で、画面からの呼び出しを受ける |
| アプリ → ハブ | **案 A（折衷案）: 業務アプリがハブを直接呼ぶ**（入口を通らない。図 A-16）。ハブの中ではモジュール同士の呼び出しで、ネットワークを通らない | 案 B: 入口を通して共通サービスを呼ぶ（図 A-17）。経路は ECS Service Connect か内部 ALB（候補） | 案 A は入口を通らない分、監査はアプリがハブを呼ぶ経路ごとに入れる（§1.3）。ハブを Python にするか Java に揃えるかは Q-38 と一緒に決める |
| データベース | **Aurora PostgreSQL。ハブの中は 1 トランザクション、RLS でテナントを分ける** | RDS Proxy（接続をまとめる） | RDS Proxy と RLS（セッション変数でテナントを渡す）の相性は確かめていない（03） |

**どの技術を採っても決めておくこと（API の約束）**: 版（URL に `/v1`）、冪等キー（再送しても二重に引き当てない）、時間切れと再試行の上限、マスタを引くときの基準日（[02](02-system.md) 規則 3）、相関 ID（操作の記録 TR-73 と結ぶ）、エラーの形（RFC 9457 などで揃える）。

> **AWS の各機能（API Gateway の HTTP API・ECS Service Connect・RDS Proxy・Cognito）の仕様と費用は、公式の文書で確かめていません。** 上の比較は一般的な理解に基づきます（§12.2 の未確認 13）。

---
## 2. アーキテクチャに当てはめる（マスタのスキーマと読み書きの経路）

**2026-12-16 の文書再編で、旧 04 §5 をここへ移しました。** 本節は 2 つの HUB（§1.0）より前に書いたもので、`hub` を「マスタのハブ」として扱っています。データ HUB との関係は N27 で決めます。

### 2.1 スキーマとの対応

[インフラ構成](03-infrastructure.md) §4.1 のスキーマ割り当てに、[04](04-data.md) の区分を当てはめると次のようになります。

| 区分 | スキーマ | 読み方 | 書き方 |
|---|---|---|---|
| ゴールデンマスタ | `hub` | 各アプリが読み取り専用のロールで直接読む（段階 1。**配信方式は Q-33 で未決**。02 §3 の段階案に従った） | ハブの API 経由。取引先・品目は申請と承認 |
| 共通コード（テナント設定） | `hub` | 同上 | 管理画面からハブの API 経由 |
| 共通コード（製品共通） | **未定**（§2.4 の食い違い 1） | 全テナントが読む | 製品のリリースでのみ更新 |
| 共通トランザクション | `hub`（仮。Q-40） | 同上 | 各アプリがハブの API で記録 |
| 個別アプリ | `sales` / `production` / `hcm` / `accounting` ほか | そのアプリだけ | そのアプリだけ |
| 顧客の拡張項目 | `ext` | 拡張機構 | 拡張機構 |

**同じ DB の中なので、アプリのテーブルからハブの ID 台帳へ外部キーを張れます。** 版のテーブルではなく ID 台帳を指すのは、版が有効期間ごとに増えて一意にならないためです（[04](04-data.md) §2.2）。
ただし、アプリが別のクラスタに分かれる段階（[システム構成](02-system.md) §3 の配信方式 段階 2、論理レプリケーションで射影する）では、外部キーはハブ本体ではなく**射影した写し**に張ることになります。そのときの整合の取り方は検討していません（[04](04-data.md) §9 の 6）。

### 2.2 読み書きの経路

| 経路 | 04 の整理での扱い | 根拠 |
|---|---|---|
| ゴールデンマスタの照会 | **基準日を必ず付ける**。ハブは「ある日時点の版」を返すビューまたは関数を用意する | [システム構成](02-system.md) §2.1 規則 3 |
| 直接読む経路で基準日を強制する方法 | **未定**。ビューを経由させても、ロールが表を読めれば迂回できる | [インフラ構成](03-infrastructure.md) §2 の 4 |
| ゴールデンマスタの登録・変更 | ハブの API だけ。取引先・品目は申請 → 承認を通す | [システム構成](02-system.md) §1 |
| 変更の通知 | **段階 1 では通知しない**（Q-33 未決）（各アプリが `hub` スキーマを直接読むので要らない）。Outbox → EventBridge は段階 3（PostgreSQL 以外のアプリが出たとき）。**マスタ変更のイベントは、03 §2 の 6 の「確定した事実」にまだ入っていない** | [システム構成](02-system.md) §3 の配信方式 |
| 伝票を確定したとき | 宛名・住所・税率・品名・単価は**確定時の値を伝票に写す**（スナップショット） | [システム構成](02-system.md) §2 の 3、[入門 03](../basics/03-master-rireki.md) §3.3 |

### 2.3 履歴の持ち方（Q-05）

| 対象 | 持ち方 | 理由 |
|---|---|---|
| ゴールデンマスタ全般 | 有効期間（いつからいつまで） | 過去の伝票を当時の値で説明するため |
| 組織・組織の階層・所属 | **有効期間 + 記録した日時**（遡及訂正に備える） | 4/1 付の異動を 6/15 に登録する、といった訂正で、部門別の損益が過去に遡って変わるため（[入門 03](../basics/03-master-rireki.md) §2.3） |
| 税率 | 有効期間（必須） | 法令の改定日で切り替わる |
| 共通トランザクション | 追記のみ。訂正も新しい記録として足す | 在庫と会計の数字を後から説明できるようにするため |

**どこまでを「有効期間 + 記録した日時」にするかは Q-05 の判断です。** 上の表は推奨で、決まっていません。

### 2.4 既存の文書と食い違う点

04 を書くために 00〜03 を読み合わせたところ（2026-12-15）、次の 6 点が揃っていませんでした。**04 の整理では 00〜03 を直していません。**

| # | 食い違い | 04 の整理での扱い | 揃えるには |
|---|---|---|---|
| 1 | [インフラ構成](03-infrastructure.md) §4.1 は「**全テーブルに `tenant_id`**」としている。しかし税率・通貨・祝日のような**全テナント共通のコード**はどのテナントにも属さない | 置き場所を**未定**とし、案を 2 つ挙げた（下の表） | 候補 N1 を決めて、03 §4.1 にスキーマを足す |
| 2 | [システム構成](02-system.md) §5 は「受注・出荷・請求／製造指示・原価は**正規化コピーをハブへ**」とし、§1 の詳細表はハブが受注明細 ID・数量・確定と取消の履歴、製造指図 ID・完了数量、**仕訳 ID・計上日・金額・計上ステータス**まで持つとする。[インフラ構成](03-infrastructure.md) §4.1 のハブは「伝票どうしの連結」と在庫だけ | 03 に合わせ、**ハブには伝票の連結（ID・数量・関係）だけ**を置いた（P15・I15・X8） | Q-40 で決め、02 の §1 と §5 の両方を直す |
| 3 | （Q-33 の段階 1 を前提にした指摘）[システム構成](02-system.md) §2 の 1 は「ハブが止まっても続けられるよう、各アプリに承認済みマスタの**ローカルコピー**を持たせる」。一方、段階 1 は**同じ DB の `hub` スキーマを直接読む** | 段階 1 ではハブのサービスが止まっても DB が動いていれば読めるので、**ローカルコピーは要らない**と判断した。止まるのは登録・変更だけ | 02 §2 の 1 を「段階 2 以降」と限定する。**02 の「本番で先に決める 3 点」を覆すので、[04](04-data.md) §7.2 の N6 として判断を仰ぐ** |
| 4 | [全体像](00-overview.md) の図は `mdm` / `ods`、02・03 は `hub` と呼んでいる | 04 は `hub` に合わせた | [インフラ構成](03-infrastructure.md) §11 の 20 と同じ。**2026-12-16 に A-01 を `hub` に揃えて対応済み** |
| 5 | [システム構成](02-system.md) §5 は「勘定科目・税区分の真の持ち主はハブ」。04 では税区分・税率を**製品共通**とした | 税率は法令で決まり全テナント共通なので、テナントの中のハブとは分けた。勘定科目は製品が標準の体系を配り、テナントが足す（製品共通 + ハブ。X6・[04](04-data.md) §1.3） | 食い違い 1 と一緒に決める |
| 6 | 顧客が足した項目の置き場所が、[システム構成](02-system.md) §5 では「**ハブの拡張格納域**」、[インフラ構成](03-infrastructure.md) §4.1 では独立した **`ext` スキーマ**（持ち主は拡張機構） | 03 に合わせ `ext` とした（[04](04-data.md) §4.1・図 A-05） | Q-01 と合わせて決め、02 §5 を直す |

食い違い 1 の案:

| 案 | 中身 | 長所 | 短所 |
|---|---|---|---|
| **a 製品共通用のスキーマを別に置く** | 例えば `ref`。`tenant_id` を持たず、全テナントが読み取り専用で読む | 行レベルセキュリティに例外を作らない。税率の改定を 1 回の更新で全テナントへ配れる | スキーマが 1 つ増える。03 §4.1 の「全テーブルに `tenant_id`」の例外になる |
| b ハブの中に置き、`tenant_id` を空にする | 行レベルセキュリティに「空なら全員が読める」規則を足す | スキーマが増えない | **セキュリティの規則に例外が入る。** 規則を誤ると、他社のデータが読める事故につながる |

**推奨は a です**（決まっていません）。

### 2.5 既存アプリとの関係（B2）

[システム構成](02-system.md) §5 の推奨 B2（統合層で包み、マスタの所有権を先にハブへ移す）を取る場合、ゴールデンマスタ 23 件の扱いは次のようになります。

| 今の持ち主（想定） | ゴールデンマスタ | 移すときに起きること |
|---|---|---|
| HCM（ほぼ完成） | 組織・組織の階層・所属・従業員（O6・O7・O12・O13） | **HCM がいま正本を持っていると想定される。** 人事の画面は HCM のまま残し、保存先をハブに変える形になる。HCM の改修が要る（Q-37 の「所有権をハブへ移す合意」） |
| 販売管理（ベータ版） | 取引先・取引先の拠点・品目（P3・P4・I3） | 販売管理の得意先・商品のコードを、コード対応表（X7）で全社 ID に結ぶ |
| 生産管理（PoC） | 品目・倉庫（I3・O8） | これから作るので、最初からハブの全社 ID を使える |
| どこにも無い | 会社・原価センタ・取引口座・取引条件ほか | 新しく作る |

**「想定」と書いた箇所はすべて、既存アプリの中身を見ていません**（Q-29 / Q-35）。

### 2.6 分析基盤との関係（Q-32）

**ゴールデンマスタの全社 ID が、分析の共通の軸になります。** 分析基盤は、ハブから品目・取引先・組織の版を取り込み、各アプリのトランザクションと全社 ID で結びます。

逆に言えば、**分析で横断して見たいだけのデータは、MDM に上げなくても分析基盤で結べます。** [04](04-data.md) §3.2 の判定で「分析だけで使うものは数えない」としたのはこのためです。

---
## 3. 全体のブループリントへの影響

| 文書・図 | 案 A・折衷案で変わること | 案 B で変わること |
|---|---|---|
| [00](00-overview.md) 全体図 A-01 | ハブの中に「共通トランザクションの API」と「外部向けの入口」（折衷案）を書き足す | ハブのところを、**入口と共通サービス群**（サービス HUB をサービスに分けた形）に描き替える。MDM はその後ろの 1 サービスになる |
| 00 製品構成 A-03 | MDM の中身にモジュールを並べる | MDM と並んで、共通サービス群を描く |
| [02](02-system.md) §2 連携のしかた | 同期 API の用途に「共通トランザクション（即時）」を足す | 「各モジュールはハブを直接呼ばない。入口を通す」を規則に足す |
| [03](03-infrastructure.md) インフラ | ハブのコンテナの中身が増える。外部向けの入口（折衷案）を足す | 入口（API Gateway か ALB か未定）と、サービスごとのコンテナ、イベントの通り道を足す |
| [04](04-data.md) §3.3 | 与信・操作の記録を足すか（N22）、承認を足すか（04 の N3） | 同じ。加えて、置き場所の列を「ハブ」から「各サービス」に分ける |
| [06](06-ai-driven-future.md) | 変わらない | 知識（K5 アーキ標準）に、サービスの境界の決まりを足す |

**取引の正本は D-14（2026-12-16）で [02](02-system.md) §1 のとおり各アプリと決まったので、そこは書き直しません。** 書き直すのは、ハブが持つ取引の範囲です（02 §1・§5 は確定した結果の正規化コピー。データ HUB は D-15 で業務ロジックの結果だけと決まり、考え方は同じ。ただし対象は全アプリの確定取引に広がる）。どこまでを「結果」とするか（明細の全項目か、ID・数量・金額だけか）は決まっていません。[03](03-infrastructure.md) は置き場所が決まってから直します（N27）。

**全体図 A-01 は、2026-12-16 にオーナー指示で描き直しました**（[00](00-overview.md) §1.2）。サービス HUB は破線の枠にし、中には両案に共通する機能（同期 API・共通トランザクション・イベント・仕訳ゲートウェイ）を並べただけで、**サービスの切り方・入口の位置・MDM と同じサービスか別か（方式 案 A / B / 折衷）は描いていません**。決まる前に描くと、どちらかの案を既定として読ませてしまうためです。**N21 が決まったら、枠の中身（入口と共通サービスの置き方）を描き足します。** A-03 とインフラ構成は N21 の後です。

---
## 4. 言葉の整理

### 4.1 MDM とメタデータ管理

| | MDM（マスタデータ管理） | メタデータ管理 |
|---|---|---|
| 扱うもの | **値**。取引先・品目・従業員の 1 件ずつ | **意味**。テーブル・列・指標が何を表すか |
| 問い | この取引先の正式名称は何か。同じ相手はどれか | 「純売上」とは何か。どのテーブルを使えば正しいか |
| 正本 | ハブ（`hub` スキーマ。[04](04-data.md) §3） | **未定**（本書の提案は GitHub。§8.1・N7） |
| 決める人 | マスタ管理・人事・経理など（04 の「決める」の列） | データスチュワード（業務に詳しい人） |
| 失敗すると | 名称や税区分がアプリごとにずれる | **同じ「売上」が画面と帳票で違う数字になる**（メタデータドリフト） |

re:Invent 2026 のセッション（ANT313）は、ツールごとに定義を持つうちに「売上」の意味がずれていく状態を**メタデータドリフト**と呼んでいました（§13 の記事 2）。

### 4.2 メタデータの 4 種類

| 種類 | 中身 | GrowthNow での例 |
|---|---|---|
| テクニカル | テーブル・列・型・制約 | `hub` スキーマの品目のテーブルの列と、行レベルセキュリティの設定 |
| ビジネス | 業務上の名前・定義・所有者・使ってよい用途 | 「このテーブルはゴールデンマスタ。決めるのはマスタ管理。照会は基準日を付ける」 |
| リネージ | どの入力からどの処理で作られたか | 受注 → 仕訳ゲートウェイ → 仕訳。分析基盤の売上の列がどの列から来たか |
| 参照リンク | 定義や集計手順を書いた文書の場所 | [04](04-data.md) §4.1、純売上を出す見本の SQL |

分け方は ANT313 の説明に従いました。

---
## 5. 将来像の全体図

<!-- diagram:a-07 -->

<svg viewBox="0 0 1180 612" role="img" aria-label="データ管理の将来像。GitHub に用語集・データの約束ごと・スキーマの定義を置き、PR でスチュワードが承認する。GitHub Actions が検査して、AWS Glue Data Catalog に用語・フォーム・参照リンクを書き込み、Aurora にスキーマを適用する。Glue Data Catalog は Aurora と分析基盤から資産を自動で取り込み（Aurora のテーブルの中身はプレビュー）、用語集・フォーム・参照リンク・リネージ・システムテーブルを持つ。参照リンクは GitHub の文書を指す。人はコンソールと SQL で、Claude Code は Skill を読んで検索 API で同じカタログを使う。AWS Context は東京リージョンで提供されていないため破線。AWS Entity Resolution は名寄せの候補を出す役で、東京で使えるかは未確認。顧客向けの用語・指標は製品の画面に別に持つ。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="22" font-size="12.5" font-weight="700" fill="var(--accent2)">定義の原本は GitHub、意味の台帳は Glue Data Catalog、値の正本は Aurora のハブ。人も AI も同じカタログを見る</text>
  <rect x="20" y="60" width="240" height="262" rx="12" fill="none" stroke="var(--border2)" stroke-width="1.3"/>
  <text x="34" y="80" font-size="11.5" font-weight="700" fill="var(--text)">GitHub — 定義の原本</text>
  <rect x="34" y="92" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">用語集</text><text x="140.0" y="132" text-anchor="middle" font-size="9.8" fill="var(--text)">Markdown（純売上・ゴールデンマスタ…）</text>
  <rect x="34" y="152" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">データの約束ごと</text><text x="140.0" y="192" text-anchor="middle" font-size="9.8" fill="var(--text)">YAML（04 の区分・決める人・正本）</text>
  <rect x="34" y="212" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="234" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">スキーマの定義</text><text x="140.0" y="252" text-anchor="middle" font-size="9.8" fill="var(--text)">マイグレーション</text>
  <rect x="34" y="274" width="212" height="34" rx="17" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="140" y="295" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PR で承認（CODEOWNERS = スチュワード）</text>
  <rect x="284" y="150" width="150" height="60" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="359.0" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="359.0" y="190" text-anchor="middle" font-size="9.8" fill="var(--text)">検査して反映する</text>
  <path d="M246,117 H264 V170 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M246,177 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M246,237 H264 V190 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <rect x="490" y="44" width="400" height="290" rx="12" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8" filter="url(#shA7)"/>
  <text x="506" y="66" font-size="12.5" font-weight="700" fill="var(--text)">AWS Glue Data Catalog — 意味の台帳</text>
  <text x="506" y="82" font-size="9.5" fill="var(--muted)">業務文脈・検索は一般提供（32 リージョン。東京は未確認）</text>
  <rect x="506" y="96" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="122" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">資産（自動検出）</text>
  <text x="595" y="141" text-anchor="middle" font-size="9.6" fill="var(--muted)">Aurora の列・制約はプレビュー</text>
  <rect x="694" y="96" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="122" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">用語集</text>
  <text x="783" y="141" text-anchor="middle" font-size="9.6" fill="var(--muted)">業務の言葉と定義</text>
  <rect x="506" y="172" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="198" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">フォーム</text>
  <text x="595" y="217" text-anchor="middle" font-size="9.6" fill="var(--muted)">区分・決める人・正本</text>
  <rect x="694" y="172" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="198" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">参照リンク</text>
  <text x="783" y="217" text-anchor="middle" font-size="9.6" fill="var(--muted)">Git の 04-data.md・見本 SQL</text>
  <rect x="506" y="248" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="274" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">リネージ</text>
  <text x="595" y="293" text-anchor="middle" font-size="9.6" fill="var(--muted)">どこから作られたか</text>
  <rect x="694" y="248" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="274" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">システムテーブル</text>
  <text x="783" y="293" text-anchor="middle" font-size="9.6" fill="var(--muted)">SQL で登録漏れを点検</text>
  <path d="M434,180 H486" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="460" y="172" text-anchor="middle" font-size="9.5" fill="var(--muted)">書き込む</text>
  <path d="M790,44 V36 H140 V56" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <text x="470" y="32" text-anchor="middle" font-size="9.5" fill="var(--muted)">参照リンクは GitHub の文書を指す</text>
  <text x="930" y="58" font-size="11.5" font-weight="700" fill="var(--text)">使う側</text>
  <rect x="930" y="68" width="230" height="62" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="1045.0" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">人（スチュワード・分析者）</text><text x="1045.0" y="108" text-anchor="middle" font-size="9.8" fill="var(--text)">コンソール・Athena の SQL</text>
  <rect x="930" y="146" width="230" height="62" rx="10" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.5" filter="url(#shA7)"/><text x="1045.0" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Claude Code + Skill</text><text x="1045.0" y="186" text-anchor="middle" font-size="9.8" fill="var(--text)">SearchAssets → GetAsset → 照会</text><text x="1045.0" y="201" text-anchor="middle" font-size="9.2" fill="var(--muted)">re:Invent のデモの形（東京は未確認）</text>
  <rect x="930" y="224" width="230" height="62" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="1045.0" y="246" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AWS Context（MCP）</text><text x="1045.0" y="264" text-anchor="middle" font-size="9.8" fill="var(--text)">コンテキストグラフ・出典つきの答え</text>
  <rect x="1058" y="276" width="96" height="20" rx="10" fill="var(--warn)"/>
  <text x="1106" y="290" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">東京は未提供</text>
  <path d="M890,99 H926" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M890,177 H926" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M890,255 H926" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <rect x="20" y="372" width="1140" height="150" rx="12" fill="none" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="34" y="392" font-size="11.5" font-weight="700" fill="var(--text)">データ — 値の正本（AWS・東京を想定）</text>
  <rect x="34" y="410" width="212" height="92" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="140.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AWS Entity Resolution</text><text x="140.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">名寄せの候補を出す</text><text x="140.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">承認してからハブへ（東京は未確認）</text>
  <rect x="296" y="410" width="270" height="92" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.5" filter="url(#shA7)"/><text x="431.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="431.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">hub / sales / production / hcm / ext</text><text x="431.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">04 の仕分けどおり</text>
  <rect x="606" y="410" width="270" height="92" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.5" filter="url(#shA7)"/><text x="741.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">S3・Iceberg・Redshift</text><text x="741.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">分析基盤（Q-32）</text><text x="741.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">Lake Formation で権限・Data Quality で検査</text>
  <rect x="916" y="410" width="230" height="92" rx="10" fill="none" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="1031.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製品の画面（顧客向け）</text><text x="1031.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">テナントごとの用語・指標</text><text x="1031.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">Q-06・N8。カタログとは別</text>
  <path d="M246,456 H292" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <path d="M359,210 V406" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="367" y="300" text-anchor="start" font-size="9.5" fill="var(--muted)">スキーマを適用</text>
  <path d="M520,410 V338" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="528" y="360" text-anchor="start" font-size="9.5" fill="var(--muted)">自動検出</text>
  <path d="M720,410 V338" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="728" y="360" text-anchor="start" font-size="9.5" fill="var(--muted)">自動検出</text>
  <rect x="20" y="548" width="22" height="16" rx="5" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="50" y="560" font-size="10.5" fill="var(--text)">GitHub ／ 人</text>
  <rect x="170" y="548" width="22" height="16" rx="5" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="200" y="560" font-size="10.5" fill="var(--text)">AWS</text>
  <rect x="320" y="548" width="22" height="16" rx="5" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="350" y="560" font-size="10.5" fill="var(--text)">Claude ／ 製品</text>
  <rect x="470" y="548" width="22" height="16" rx="5" fill="none" stroke="var(--muted)" stroke-dasharray="4 3"/>
  <text x="500" y="560" font-size="10.5" fill="var(--text)">破線 = 候補・未提供・別の仕組み</text>
  <text x="20" y="588" font-size="10" fill="var(--muted)">どれも決定ではない。段階 1（GitHub と Claude Code）は AWS の環境（D-12）を待たずに始められる</text>
</svg>

<!-- /diagram:a-07 -->

| 層 | 置くもの | 役割 |
|---|---|---|
| **原本**（GitHub） | 用語集（Markdown）、データの約束ごと（YAML。04 の区分・決める人・正本）、スキーマの定義 | 定義を変えるときは PR を出し、スチュワードが承認する |
| **反映**（GitHub Actions） | 検査と書き込みの処理 | 原本を検査し、Glue へ用語・フォーム・参照リンクを書き込む。DB へはスキーマを適用する |
| **データ**（AWS） | Aurora（`hub` ほか）、S3・Iceberg・Redshift（分析） | 値の正本。04 の仕分けどおり |
| **カタログ**（Glue Data Catalog） | 自動で取り込まれた資産、用語集、フォーム、参照リンク、リネージ、システムテーブル | 人と AI が「どのデータを、どの意味で使うか」を探す場所 |
| **使う側** | スチュワード・分析者、Claude Code、AWS Context（将来） | 同じカタログを見る |

---
## 6. 使える製品・サービスの一覧

**「確認」の列**: ◎ = 公式ドキュメントまたは発表を原文で読んだ ／ ○ = 紹介記事だけで確認 ／ △ = 一般的な知識で、最新の仕様を確かめていない。
**「判断」の列は案です。**

### 6.1 AWS

| 製品・機能 | 何をするか | GrowthNow での使い道 | 状態 | 確認 | 判断（案） |
|---|---|---|---|---|---|
| **Glue Data Catalog 自動検出** | アカウント・リージョン単位で有効にすると、対象サービスのリソースを資産として取り込む。**Aurora はテーブル単位で、列・キー・制約・インデックス・行レベルセキュリティの設定を含む** | `hub`・`sales` などのスキーマのテーブルを、手で登録せずにカタログへ載せる | 一般提供（2026-11-29、32 リージョン）。**ただし Aurora PostgreSQL のスキーマ情報（テーブル・列など）はプレビュー**（東京を含む 9 リージョン） | ◎ | **試す**（段階 2。一般提供を待つ） |
| **Glue 業務文脈**（用語集・フォーム・参照リンク） | 資産に業務の用語・定型の項目・手順書へのリンクを付ける | 04 の区分・決める人・正本をフォームに、用語を用語集に、04 本文を参照リンクにする（§7） | 同上 | ◎ | **試す**（段階 2） |
| **Glue セマンティック検索** | 物理名でなく業務の言葉で資産を探す | 「品目の正式名称」で `hub` の版のテーブルが見つかるようにする | 同上 | ◎ | 試す（段階 2） |
| **Glue リネージ** | ジョブ・テーブル・列のつながりをグラフにする。OpenLineage 形式で dbt・Airflow なども取り込める | 分析基盤の売上がどの伝票から来たかを追う（Q-32 で選ぶ道具しだい） | 記事 2 で説明あり。一般提供かは未確認（リネージのシステムテーブルがあることは公式で確認） | ○（記事 2） | 待つ（Q-32 の後） |
| **Glue システムテーブル** | カタログの登録内容とリネージを、読み取り専用の Iceberg テーブルとして SQL で読める | **「フォームが付いていないテーブル」をSQL で抜き出し、スチュワードの作業リストにする** | 一般提供 | ◎ | 試す（段階 2） |
| **AWS Context** | Glue・S3・Aurora などを束ねた「コンテキストグラフ」を作り、エージェントへ MCP で渡す。答えに出典を付け、利用者の権限の範囲だけを見せる | 社内の AI エージェントが、04 の定義どおりに照会・集計する | 一般提供（2026-12-01）。**us-east-1 / us-west-2 / eu-west-1 のみ** | ◎ | **待つ**（東京での提供と、データを国外に出してよいかの判断が先） |
| **Bedrock ナレッジベース** | S3 の文書を検索できるようにする。AWS Context は文書をこれ経由で取り込む | 用語集の Markdown をエージェントに読ませる | 一般提供（提供状況は公式で確かめていない） | ◎（AWS Context からの接続手順のみ） | AWS Context と一緒に判断 |
| **AWS Entity Resolution** | ルール・機械学習・外部データ事業者で、別々に登録された同じ相手を結ぶ。店舗ごとに違う商品コードも結べるとされる | 移行時と運用中の**名寄せ候補**を出す。承認してからハブに登録する | 一般提供 | ◎（概要のみ） | 試す（段階 3。**東京で使えるかは未確認**） |
| **Lake Formation** | 分析側のデータへの権限を、タグで付ける | 分析基盤で個人情報の列を見せる人を絞る | 一般提供 | ◎（概要のみ） | Q-32 と一緒に判断 |
| **Glue Data Quality** | データに検査の規則をかけ、結果を残す | 「全社 ID が空の行が無いか」「有効期間が重なっていないか」を定期的に検査する | 一般提供 | ◎（概要のみ） | 待つ（対象は分析側のデータ。Aurora に直接かけられるかは未確認） |
| Amazon DataZone / SageMaker のカタログ | データの公開・購読・承認の仕組みを持つカタログ | Glue の業務文脈と役割が重なる | 一般提供 | ◎（DataZone の概要のみ） | **保留**。Glue の新機能との使い分けを確かめていない |
| EventBridge スキーマレジストリ | イベントの形を登録する | 送るイベント（受注確定など）の形を管理する | 一般提供 | ◎（概要のみ） | 待つ（Q-33 / Q-34 の後） |

### 6.2 GitHub

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **リポジトリ（定義の原本）** | ファイルとして版を残す | 用語集・データの約束ごと（YAML）・スキーマの定義を置く。**誰がいつ何を変えたかが残る** | △ | **採る**（段階 1） |
| **PR と CODEOWNERS** | 変更を承認する人を、ファイルの場所ごとに決める | **定義の変更をスチュワードの承認にする**。例: 取引先の定義は営業とマスタ管理、勘定科目は経理 | △ | **採る**（段階 1） |
| **Actions** | PR やマージをきっかけに処理を動かす | 原本を検査する（04 の区分の値が正しいか、決める人が空でないか）。マージ後に Glue へ書き込む | △ | 採る（検査は段階 1、Glue への書き込みは段階 2） |
| **Issues / Projects** | 依頼と進み具合を管理する | マスタの追加・変更の申請を受け付ける（04 の「申請 → 承認」）。**製品の画面で受けるかと比べる必要がある** | △ | 保留 |

本リポジトリの運用（PR・レビュー・Actions での検査）が、そのまま下敷きになります。

### 6.3 Claude

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **Claude Code + Agent Skills** | 手順を書いたファイルを読み込ませ、その手順で道具を使わせる | 「カタログの引き方」を Skill にする。re:Invent のデモも、Claude Code が Skill を読んでから Glue の検索 API を呼んでいた | ○（記事 2） | **試す**（段階 1 から） |
| **MCP** | 外部の道具を Claude につなぐ共通の手順 | AWS Context や GitHub をつなぐ。**AWS Context の応答が Claude Code の出力上限を超えた例がある**（記事 1。63,625 字） | ○（記事 1） | AWS Context と一緒に判断 |
| **hooks** | 決まった操作の前後に検査を差し込む | 用語集にない言葉を設計書に書いたら警告する、など | △ | 試す |
| **Claude Agent SDK** | 自前のエージェントを組む | スチュワードの手伝い役（テーブルの説明の下書き、名寄せ候補の確認、フォームの空欄探し） | △ | 段階 3 |
| **Claude（Bedrock 経由）** | AWS の中から Claude を呼ぶ | 製品に組み込む AI がデータを AWS の外に出さずに済む | △ | **東京で必要なモデルが使えるかは未確認**（[03](03-infrastructure.md) §11 の 4） |

---
## 7. 04 の整理をカタログに載せるとどう見えるか

<!-- diagram:a-08 -->

<svg viewBox="0 0 1120 560" role="img" aria-label="04 の 1 行がカタログでどう見えるか。品目 I3 を例に、04 の表の区分・決める人・正本・使うアプリ・履歴・範囲を、Glue Data Catalog の資産 hub.item_version（Aurora から自動検出したテーブル。この取り込みはプレビュー。名前は仮）のフォーム「MDM 台帳」の項目に写す。列・制約・行レベルセキュリティの設定は自動で入る。04 の用語は用語集に、判定の理由と照会の規則はGitHub の 04-data.md と見本の SQL への参照リンクにする。リネージはハブの API から分析基盤までをつなぐ。" style="width:100%;height:auto;min-width:min(100%,918px);max-width:1120px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">04 の表の列は、そのままカタログのフォームと用語になる（品目 I3 の例。テーブル名は仮）</text>
  <rect x="20" y="44" width="300" height="490" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="36" y="68" font-size="12" font-weight="700" fill="var(--text)">04 §3.3 の 1 行（I3 品目）</text>
  <rect x="34" y="84" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="99" font-size="9.5" fill="var(--muted)">区分</text>
  <text x="44" y="114" font-size="11" font-weight="700" fill="var(--text)">ゴールデン</text>
  <rect x="34" y="132" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="147" font-size="9.5" fill="var(--muted)">決める（業務）</text>
  <text x="44" y="162" font-size="11" font-weight="700" fill="var(--text)">マスタ管理が採番</text>
  <rect x="34" y="180" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="195" font-size="9.5" fill="var(--muted)">正本</text>
  <text x="44" y="210" font-size="11" font-weight="700" fill="var(--text)">ハブ</text>
  <rect x="34" y="228" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="243" font-size="9.5" fill="var(--muted)">使うアプリ</text>
  <text x="44" y="258" font-size="11" font-weight="700" fill="var(--text)">全アプリ</text>
  <rect x="34" y="276" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="291" font-size="9.5" fill="var(--muted)">履歴</text>
  <text x="44" y="306" font-size="11" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="34" y="324" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="339" font-size="9.5" fill="var(--muted)">範囲</text>
  <text x="44" y="354" font-size="11" font-weight="700" fill="var(--text)">テナント</text>
  <rect x="34" y="372" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="387" font-size="9.5" fill="var(--muted)">用語（04 §8）</text>
  <text x="44" y="402" font-size="11" font-weight="700" fill="var(--text)">ゴールデンマスタ・全社 ID</text>
  <rect x="34" y="420" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="435" font-size="9.5" fill="var(--muted)">判定の理由（§3.2・§4）</text>
  <text x="44" y="450" font-size="11" font-weight="700" fill="var(--text)">本文</text>
  <rect x="34" y="468" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="483" font-size="9.5" fill="var(--muted)">照会の規則（§2.2）</text>
  <text x="44" y="498" font-size="11" font-weight="700" fill="var(--text)">基準日を付ける</text>
  <rect x="420" y="44" width="680" height="490" rx="14" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8" filter="url(#shA8)"/>
  <text x="440" y="72" font-size="13.5" font-weight="700" fill="var(--text)">hub.item_version</text>
  <text x="610" y="72" font-size="10" fill="var(--muted)">資産の種類 amazon.rds::Table（Aurora から自動検出。プレビュー）</text>
  <text x="440" y="92" font-size="10" fill="var(--text)">説明: 全社品目の属性。有効期間つきの版。<tspan font-weight="700">販売価格・部品表はここに無い</tspan>（各アプリ）</text>
  <rect x="436" y="106" width="648" height="196" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="125" font-size="10.5" font-weight="700" fill="var(--accent)">フォーム「MDM 台帳」（スチュワードが入れる）</text>
  <text x="454" y="148" font-size="10" fill="var(--muted)">区分</text>
  <rect x="570" y="136" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="150" font-size="10.5" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <text x="454" y="175" font-size="10" fill="var(--muted)">スチュワード</text>
  <rect x="570" y="163" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="177" font-size="10.5" font-weight="700" fill="var(--text)">マスタ管理</text>
  <text x="454" y="202" font-size="10" fill="var(--muted)">正本</text>
  <rect x="570" y="190" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="204" font-size="10.5" font-weight="700" fill="var(--text)">ハブ（hub スキーマ）</text>
  <text x="454" y="229" font-size="10" fill="var(--muted)">使うアプリ</text>
  <rect x="570" y="217" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="231" font-size="10.5" font-weight="700" fill="var(--text)">全アプリ</text>
  <text x="454" y="256" font-size="10" fill="var(--muted)">履歴</text>
  <rect x="570" y="244" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="258" font-size="10.5" font-weight="700" fill="var(--text)">有効期間</text>
  <text x="454" y="283" font-size="10" fill="var(--muted)">範囲</text>
  <rect x="570" y="271" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="285" font-size="10.5" font-weight="700" fill="var(--text)">テナント</text>
  <text x="820" y="154" font-size="9.5" fill="var(--muted)">自動で入るもの（プレビュー）</text>
  <text x="820" y="176" font-size="10" fill="var(--text)">・列・型・主キー・外部キー</text>
  <text x="820" y="196" font-size="10" fill="var(--text)">・制約・インデックス</text>
  <text x="820" y="216" font-size="10" fill="var(--text)">・行レベルセキュリティの設定</text>
  <rect x="436" y="312" width="648" height="58" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="331" font-size="10.5" font-weight="700" fill="var(--accent)">用語集</text>
  <rect x="454" y="340" width="106" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="507.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="568" y="340" width="73" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="604.5" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">全社 ID</text>
  <rect x="649" y="340" width="40" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="669.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">品目</text>
  <rect x="697" y="340" width="62" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="728.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="436" y="380" width="648" height="74" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="399" font-size="10.5" font-weight="700" fill="var(--accent)">参照リンク（AI エージェントが読む）</text>
  <text x="454" y="420" font-size="10.5" fill="var(--text)">・GitHub の docs/erp/architecture/04-data.md（§3.2 判定の理由・§4.1 属性の割り振り）</text>
  <text x="454" y="440" font-size="10.5" fill="var(--text)">・基準日を付けて版を引く見本の SQL</text>
  <rect x="436" y="464" width="648" height="50" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="483" font-size="10.5" font-weight="700" fill="var(--accent)">リネージ</text>
  <text x="454" y="502" font-size="10.5" fill="var(--text)">ハブの API → hub.item_version → 分析基盤の品目（取り込みの方式は Q-32）</text>
  <path d="M306,102 H360 V146 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,150 H374 V173 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,198 H388 V200 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,246 H360 V227 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,294 H374 V254 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,342 H388 V281 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,390 H360 V350 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,438 H374 V416 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,486 H388 V436 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
</svg>

<!-- /diagram:a-08 -->

| 04 の項目 | カタログでの表現 | 補足 |
|---|---|---|
| 区分（ゴールデン / 共通コード / 共通トランザクション / 個別） | **フォーム**「MDM 台帳」の項目 | 選択肢を固定する |
| 決める（業務） | フォームの項目（スチュワード） | ANT313 のデモでは「所有者」をフォームに入れていた |
| 正本・使うアプリ・履歴・範囲 | フォームの項目 | 履歴は 04 §3.3 の値に揃える（「有効期間 / 有効期間 + 遡及訂正 / 追記のみ」など） |
| ゴールデンマスタ・名寄せ・全社 ID などの用語 | **用語集** | [04](04-data.md) §8 が元になる。業務用語は入門の用語集（例: [入門 33 生産管理の用語集](../basics/33-seisan-yogo.md)）も使える |
| 判定の理由（04 §3.2）、属性の割り振り（04 §4） | **参照リンク**（GitHub の 04-data.md を指す） | 文書を写さず、リンクで指す |
| 間違えやすいテーブル | 資産の**説明**に「使ってよい用途」を書く | ANT313 では、間違えて使いそうなデータにも説明を書いていた |
| 照会の規則（基準日を付ける） | 参照リンク（見本の SQL） | エージェントが規則どおりに SQL を組めるようにする |
| 登録漏れの点検 | **システムテーブルへの SQL** | フォームが付いていない `hub` のテーブルを一覧にする |

**テーブル名は例です。** `hub` スキーマの物理設計はまだありません。

---
## 8. 段階 — いつ何を使うか

<!-- diagram:a-09 -->

<svg viewBox="0 0 1100 404" role="img" aria-label="データ管理の段階。段階 1（要件定義中）は GitHub に用語集と約束ごとの YAML を置き、Actions で検査し、Claude Code の Skill で読む。AWS は使わない。段階 2（検証環境）は Actions から Glue Data Catalog へ書き込み、自動検出と業務文脈、システムテーブルでの点検を使い、Claude Code の Skill から Glue の検索 API を呼ぶ。段階 3（本番・製品機能）は条件つきで、Entity Resolution での名寄せ、東京で提供された後の AWS Context、スチュワード補助のエージェント、顧客向けの用語・指標を検討する。" style="width:100%;height:auto;min-width:min(100%,902px);max-width:1100px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">段階 1 は GitHub と Claude Code だけで始められる。AWS の製品は段階 2 から（AWS の検証環境ができてから。D-12）</text>
  <rect x="154" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="306.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 1</tspan>　要件定義中（〜1 月）</text>
  <rect x="466" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="618.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 2</tspan>　検証環境</text>
  <rect x="778" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="930.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 3</tspan>　本番・製品機能</text>
  <rect x="20" y="74" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="74" width="118" height="86" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="79" y="122.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="160" y="86" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="170" y="104" font-size="10.5" font-weight="700" fill="var(--text)">用語集・約束ごとの YAML</text>
  <rect x="160" y="122" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="170" y="140" font-size="10.5" font-weight="700" fill="var(--text)">PR + CODEOWNERS で承認・Actions で検査</text>
  <rect x="472" y="86" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="482" y="104" font-size="10.5" font-weight="700" fill="var(--text)">Actions から Glue へ書き込み</text>
  <rect x="784" y="86" width="284" height="28" rx="8" fill="none" stroke="var(--text)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="104" font-size="10.5" font-weight="400" fill="var(--text)">申請の受付を Issues か画面か</text>
  <rect x="20" y="168" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="168" width="118" height="86" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="79" y="216.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AWS</text>
  <text x="166" y="198" font-size="10.5" fill="var(--muted)">（使わない）</text>
  <rect x="472" y="180" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="482" y="198" font-size="10.5" font-weight="700" fill="var(--text)">Glue 自動検出・業務文脈</text>
  <rect x="472" y="216" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="482" y="234" font-size="10.5" font-weight="700" fill="var(--text)">システムテーブルで点検</text>
  <rect x="784" y="180" width="284" height="28" rx="8" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="198" font-size="10.5" font-weight="400" fill="var(--text)">Entity Resolution で名寄せ</text>
  <rect x="784" y="216" width="284" height="28" rx="8" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="234" font-size="10.5" font-weight="400" fill="var(--text)">AWS Context（東京提供後）</text>
  <rect x="20" y="262" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="262" width="118" height="86" rx="10" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="79" y="310.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">Claude</text>
  <rect x="160" y="274" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/>
  <text x="170" y="292" font-size="10.5" font-weight="700" fill="var(--text)">Claude Code の Skill で YAML を読む</text>
  <rect x="472" y="274" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/>
  <text x="482" y="292" font-size="10.5" font-weight="700" fill="var(--text)">Skill で Glue の検索 API</text>
  <rect x="784" y="274" width="284" height="28" rx="8" fill="none" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="292" font-size="10.5" font-weight="400" fill="var(--text)">スチュワード補助のエージェント</text>
  <rect x="784" y="310" width="284" height="28" rx="8" fill="none" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="328" font-size="10.5" font-weight="400" fill="var(--text)">顧客向けの用語・指標（Q-06）</text>
  <text x="20" y="372" font-size="10" fill="var(--muted)">破線 = 条件つき（東京での提供・費用の試算・Q-06 などが先）。時期はすべて案で、合意していない</text>
</svg>

<!-- /diagram:a-09 -->

| 段階 | 時期（案） | やること | 前提 |
|---|---|---|---|
| **1** | 要件定義中（〜1 月） | 04 の表を YAML にして GitHub に置く。PR と CODEOWNERS で承認し、Actions で検査する。Claude Code の Skill から読む | **N7**（定義の原本を GitHub に置くか。12/26）。クラウド（D-12）の環境は要らない |
| **2** | 検証環境 | Glue の自動検出を有効にし、Actions からフォーム・用語・参照リンクを書き込む。システムテーブルで登録漏れを点検する | AWS の検証環境（D-12 で本番は AWS と決定）、Glue の業務文脈・検索が東京で使えること（未確認）、**Aurora のスキーマ情報の一般提供**（いまはプレビュー） |
| **3** | 本番・製品機能 | Entity Resolution で名寄せ候補を出す。AWS Context でエージェントに渡す。顧客向けの用語集・指標定義を製品に載せる | 東京での提供、費用の試算、Q-06 |

**段階 1 は AWS の環境（D-12）を待たずに始められます**（N7 で GitHub を原本にすると決めれば）。 原本が GitHub にあれば、後でどのカタログを選んでも書き込み先を変えるだけで済みます。

### 8.1 定義の原本をどこに置くか（N7）

**判断の行は案です。** N7 で決めます。

| 観点 | **A GitHub を原本にする** | B Glue Data Catalog を原本にする | C 製品の DB を原本にする |
|---|---|---|---|
| 承認の履歴 | **PR とレビューで残る**。差分が読める | 変更の記録は残るが、承認の流れは別に作る必要がある（未確認） | 自前で作る |
| AWS の環境（D-12）への依存 | **無い**。段階 1 から始められる | 本番は AWS と決まった（D-12）が、AWS の環境ができるまで始められない | 製品の設計が固まるまで始められない |
| AI から読めるか | Claude Code がファイルを直接読める。Glue へは参照リンクで渡せる | 検索 API・AWS Context から読める | 読む仕組みを自前で作る |
| 業務の人が直せるか | **Markdown・YAML を直す必要がある**。人を選ぶ | コンソールの画面で直せる | 画面を作れば直せる |
| テナントごとの拡張 | 向かない（製品共通の定義用） | 向かないと想定（§9.2） | **向く**（`ext` と並べられる） |
| 判断 | **推奨（製品共通の定義）** | 採らない。原本にすると AWS の環境ができるまで待つことになり、承認の流れも作り直しになる。**写し（台帳）として使う** | 採らない（製品共通の定義には）。**顧客ごとの用語・指標の原本としては有力**（N8） |

**A の弱点は「業務の人が直しにくい」ことです。** スチュワードが Markdown を直せない場合は、画面で受けて PR を作る仕組みが要ります（§6.2 の Issues の行と同じ論点）。

---
## 9. 注意点

### 9.1 リージョンとデータの置き場所

| 製品 | 提供リージョン | 確認 |
|---|---|---|
| Glue 業務文脈・自動検出・セマンティック検索 | 商用 32 リージョン | 発表で確認。**東京が含まれるかは一覧を見ていない** |
| Glue の Aurora PostgreSQL スキーマ情報（テーブル・列など） | **プレビュー**。米国東部 2・米国西部（オレゴン）・アジア太平洋 4（**東京を含む**）・欧州 2 の 9 リージョン | 公式ドキュメント（Asset types for AWS services）で確認。一般提供の時期は未確認 |
| Glue と Snowflake・Databricks の連携 | Glue Data Catalog のある全リージョン | 発表で確認 |
| AWS Context | **us-east-1 / us-west-2 / eu-west-1** | 発表で確認。**東京なし** |
| Entity Resolution | 未確認 | — |

**AWS Context を使うと、カタログの中身（テーブルの説明や用語の定義）と、照会の結果が東京の外で扱われる可能性があります。** 顧客のデータを国内に置く約束をするか（契約・SLA）が決まっていないので、判断できません。

### 9.2 マルチテナントとの相性

| 観点 | 開発・運用する側（自社） | 顧客（テナント） |
|---|---|---|
| 何を説明したいか | 製品のスキーマ（全テナント共通） | 自社の業務用語・指標・拡張項目 |
| Glue のカタログで足りるか | **足りると想定** | **足りないと想定**。既定のカタログはアカウント × リージョンに 1 つで、テナントは 1 つの DB を共有している。テナントごとに権限を分けられるかは未確認 |
| 置き場所の案 | Glue Data Catalog | 製品の中（`ext` スキーマの拡張定義と並べる。Q-01 / Q-06） |

AWS Context は「利用者が見てよい情報だけを答える」としていますが、**行レベルセキュリティで分けたテナントの境界をそのまま守るかは確認していません。**

### 9.3 費用

| 製品 | 料金の仕組み（公表値） | 試算 |
|---|---|---|
| Glue の業務文脈 | 検索・読み取り・書き込みの回数と、作ったメタデータの保存量 | していない |
| AWS Context | **1 agent-unit あたり 0.04 USD**。AWS のデータから作るグラフの作成・保存は無料。最初の 30 日は 3,750 agent-unit が無料 | していない |

**@8,000 円/月に乗るかは、使い方（社内だけか、製品機能として顧客に開くか）で大きく変わります。** 製品機能にするなら、顧客の質問の数だけ agent-unit がかかります。

### 9.4 記事の検証の規模

AWS Context の記事（記事 1）は、**顧客 40 件・注文 551 件のデータで 3 問**を試し、3 問とも正解と一致した、という結果です。GrowthNow の規模で同じ精度が出るかは分かりません。

---
## 10. 未決と、この文書が出す論点

§10.1・§10.2 はメタデータと MDM の将来像（旧 05 §7）、§10.3・§10.4 は 2 つの HUB と取引（旧 07 §8）です。

### 10.1 依存する未決

| 未決 | 本書のどこに効くか |
|---|---|
| D-12 クラウド（旧 Q-20。2026-12-16 決定: 本番 AWS・PoC は Vercel） | 段階 2 以降は AWS を前提にできる。検証環境はまだ無い |
| Q-06 指標の定義は誰が持つか | §9.2 の顧客向けの用語集・指標定義 |
| Q-32 分析基盤 | リネージ・Lake Formation・Data Quality |
| Q-40 / Q-05 | カタログに載せる「区分」「履歴」の値（04 で仮置き） |
| Q-01 顧客改修の線引き | 顧客が足した項目の説明をどこに持つか |
| Q-36 テナント単位の復元 | §9.1 のデータの置き場所と同じく、契約・SLA で決まる |

### 10.2 起票していない候補

[04](04-data.md) §7.2 の N1〜N6 に続けて番号を振りました。**未決事項台帳には起票していません。**

| 候補 | 問い | 決まらないと | 決める人（案） | 期限（案） |
|---|---|---|---|---|
| N7 | **定義の原本を GitHub に置くか**（カタログを原本にするか） | 定義の承認の流れが決まらない。段階 1 が始められない | アーキ + 業務 | 12/26 |
| N8 | 顧客向けの用語集・指標定義を**製品の機能にするか** | Q-06（BI ツール不要の水準）の答えの形が決まらない | 企画 | 1/9 |
| N9 | **メタデータや照会を東京の外で扱ってよいか**（AWS Context の利用条件） | AWS Context を検討できるかが決まらない | 企画 + アーキ | 1/9 |

### 10.3 依存する未決（2 つの HUB と取引。旧 07 §8.1）

| ID | 問い | 本書で仮に置いたこと |
|---|---|---|
| Q-40 | MDM にどこまで上げるか | 共通 6 件を上げる前提。候補 3 件のうち与信・操作の記録は N22、承認は 04 の N3 で判断 |
| Q-33 | ハブと各アプリの配信方式 | 即時は同期 API、それ以外はイベントか定時の処理（[04](04-data.md) §5.3） |
| Q-34 | イベント配信基盤に何を使うか | 案 A・折衷案は PostgreSQL のジョブ表で始める（[02](02-system.md) §3） |
| Q-31 | 購買・在庫は対象か | 購買を仮に入れた（TR-20・21） |
| Q-39 | 会計・経費はどこに入るか | 会計・経費を仮に入れた（TR-60〜62） |
| 04 の N3 | 承認経路を共通の仕組みにするか | 承認の受付（TR-72）を共通の候補にした。決めるのは N3 |
| 04 の N5 | 在庫をハブに置く場合、引当をどのサービスが行うか | ハブ（案 A）または引当サービス（案 B）が行う前提 |
| 04 の N6 | 段階 1 でもローカルコピーを持たせるか（止まったときに何を続けるか） | N25 と一緒に決める |

### 10.4 起票していない候補（2 つの HUB と取引。旧 07 §8.2）

| ID | 問い | 決まらないと | 決める人 | 期限 |
|---|---|---|---|---|
| N20 | リアルタイムの線をどこに引くか | 同期 API の数と求める可用性が決まらない | オーナー + 業務 | 12/18 |
| N21 | サービス HUB を A / B / 折衷案のどれにするか（**費用の試算の後**） | 全体図・インフラ・連携の規則が描けない | オーナー + アーキ | 1/8 |
| N22 | 与信の消費と操作の記録を共通にするか（承認は N3） | ハブの範囲（Q-40）と 04 の一覧が決まらない | オーナー + 業務 | 12/25 |
| N25 | ハブ（入口）が止まったとき、引当・与信を使う受注をどうするか（04 の N6 と一緒に決める） | 02 §2 の継続の約束と両立しない | オーナー + アーキ | 1/8 |
| N26 | マスタを登録・変更する場所をどこにするか（§1.0） | §2 のマスタの流れと 02 の「データハブ方式」の中身が決まらない | オーナー + アーキ | 1/8 |
| N27 | データ HUB の置き場所（同じ DB か別か）と同期の間隔。**P3 の費用の試算は同じ DB・別の DB の両方で出し、それを見て決める** | 03 のインフラ構成が決まらない | オーナー + アーキ | 1/8 |
| N28 → D-13 | 両方で持つデータが食い違ったとき、どちらを正とするか | **決定**: データ HUB が完全な正本（2026-12-16） | オーナー | — |
| N29 → D-14 | 個別の取引で、アプリの正本とデータ HUB のどちらが正か | **決定**: 個別アプリが正本、データ HUB へ同期（2026-12-16） | オーナー | — |

[04](04-data.md) の N1〜N6、[06](06-ai-driven-future.md) の N10〜N14、[03](03-infrastructure.md) の N15〜N19 と同じく、台帳への起票はオーナーの判断を待ちます。

---
## 11. 用語

| 用語 | 本書での意味 |
|---|---|
| メタデータ | データについてのデータ。テーブルの列、業務上の意味、作られ方、手順書の場所 |
| データカタログ | メタデータを集めて検索できるようにした台帳 |
| データスチュワード | 担当業務のデータの意味を決め、説明を書き、変われば直す人 |
| 用語集（グロッサリ） | 業務用語と定義の一覧。資産に関連付けて使う |
| フォーム | 資産ごとに入れる定型の項目（所有者・区分など）のひな形 |
| 参照リンク | 定義や集計手順を書いた文書（S3・Git・Wiki）への案内。AI エージェントが読む |
| リネージ | データがどこから、どの処理で作られたかのつながり |
| メタデータドリフト | 同じデータの定義が、道具ごとに少しずつずれていくこと |
| コンテキストグラフ | AWS Context が作る、用語・数字の出し方・規則のつながり |
| MCP | 外部の道具を AI エージェントにつなぐ共通の手順（Model Context Protocol） |
| ハブ＆スポーク | 中心（ハブ）を 1 つ置き、各アプリ（スポーク）はハブとだけつなぐ形。n 個のアプリを直接つなぐと最大 n(n−1)/2 本、ハブを通すと n 本 |
| **RLS**（Row Level Security・行レベルセキュリティ） | PostgreSQL の機能。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置き、SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない。本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式は Q-03）。表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（[03](03-infrastructure.md) §8.2・§10） |
| Outbox | 業務の更新と送るイベントを同じトランザクションで保存し、あとで送り出す方法（[02](02-system.md) §2） |
| 補償の処理（Saga） | 複数のサービスをまたぐ更新で、途中で失敗したときに、済んだ分を打ち消す処理を順に行う方法 |
| API の入口 | 外からの呼び出しを最初に受け、認証・認可・流量の制御・記録をしてから後ろのサービスへ渡すもの |
| モジュール | 1 つのサービスの中で、コードとデータの持ち主を分けた単位 |

---
## 12. このドキュメントで確認していないこと

### 12.1 メタデータと MDM の将来像（旧 05 §9）

1. **どの製品も動かしていない。** 本書の内容は記事 2 本と公式ドキュメントの読み取りによる
2. **Glue の業務文脈・検索の API が東京リージョンで使えるかを確認していない**（発表は「商用 32 リージョン」とだけ書いている）。**Aurora のスキーマ情報は東京が対象だがプレビュー**で、一般提供の時期は確認していない
3. Aurora のテーブルが取り込まれる条件（対象になるクラスタ・エンジンの版）を確認していない。公式ドキュメントは Aurora のユーザーガイドを参照するよう書いているが、読んでいない
4. **AWS Entity Resolution が東京で使えるかを確認していない**（リージョン一覧のページを取得できなかった）
5. **費用を試算していない**（§9.3）
6. GitHub と Claude の機能（§6.2・§6.3 の △）は、一般的な知識と本リポジトリの運用に基づく。**最新の仕様を公式ドキュメントで確かめていない**
7. Amazon DataZone / SageMaker のカタログと、Glue の業務文脈の使い分けを確かめていない
8. AWS Context が行レベルセキュリティのテナント境界を守るか、確認していない（§9.2）
9. Glue のカタログを多数のテナントに使えないという §9.2 の判断は、**カタログの権限の仕組みを読まずに置いた想定**
10. Glue Data Quality を Aurora のテーブルに直接かけられるかを確認していない
11. 記事 2 は re:Invent のセッションの紹介で、**デモの数字はすべて架空**（記事に明記）。記事 1 の検証は小さなデータでの 3 問
12. 段階（§8）の時期は案で、合意していない
13. §4〜§9 の 3 つの図（A-07〜A-09）はこちらの整理で、決まったものではない
14. **Glue のフォームで項目の選択肢を固定できるか（型・許容値の制約）を確認していない。** §0 の 6 と §7 の「選択肢を固定する」はこれを前提にしている

### 12.2 2 つの HUB と取引（旧 07 §10。番号は旧 07 のまま）

1. **取引 23 件は、既存アプリ（販売のベータ版・生産の PoC・HCM）の実際の中身と照らしていません**（Q-29）。洗い出しは業務の一般的な流れからの想定です
2. **件数・同時実行数（[04](04-data.md) §5.4.2 の頻度）は確かめていません**。同期 API の性能の要求は決められません
3. **線 1〜3 の時間（1 秒・数分・当日）は案**で、業務側の要求として確かめていません（N20）
4. **案 A・B の費用は試算していません。** 「大きい見込み」「小さい見込み」は動かすものの数からの推測です（事前整理の計画 1-6）
5. 与信・承認・操作の記録が、既存アプリのどこにあるか（または無いか）は確認していません
6. POS の売上（TR-40）を、レジが通信できないときにどう扱うか（あとからまとめて送るか）は考えていません
7. 案 B の入口に何を使うか（API Gateway・ALB・自前）と、その費用は確認していません
8. 折衷案の「切り出す条件」は例で、決めていません
9. §1.3 の「有利」の判定は筆者の評価で、観点ごとの重みはオーナーと合わせていません
10. TR-03（在庫の移動）を即時にしたのは、引当できる数に効くと考えたためです。出荷のように引当済みの在庫を出すだけなら、分の遅れでもよい可能性があります
11. **ハブが止まったときに受注を続けられるか（N25）は、両案とも未解決です。** [02](02-system.md) §2 の「本番で先に決める 3 点」の 1 は、同期 API を引当・与信に広げると成り立たなくなる可能性があります
12. 照会 API を複数の品目でまとめて引ける形にすれば N+1 を避けられる、というのは想定で、確かめていません
13. **同期 API の候補に挙げた AWS の機能（API Gateway の HTTP API・ECS Service Connect・内部 ALB・RDS Proxy・Cognito）の仕様と費用は、公式の文書で確かめていません**（§1.6）
14. **「SOE 系」を SoE（System of Engagement）と読んだのは筆者の解釈**で、オーナーに確かめていません。データ HUB が 02 の L5「共通データ基盤（データハブ）」に当たるという読みも同じです（§1.0）
15. 引当（TR-02）と与信の消費（TR-13）を「約定」、POS の売上（TR-40）を「金銭」に分けたのは筆者の判断で、別の読み方もあります（[04](04-data.md) §5.6.2）
16. データ HUB を「共通ヘッダ + 種類ごとの明細」（[04](04-data.md) §5.6.3 の案 3）で持つと全社の取引を引きやすい、というのは想定で、確かめていません
17. サービス HUB に入れる基準を「直接つなぐと絡まるか」に広げても [04](04-data.md) §5.5 の仕分けが変わらない、というのは見立てで、23 件を新しい基準で 1 件ずつ当て直してはいません（§1.0 の 1）
18. [04](04-data.md) §5.6 の汎化した列（ヘッダ・明細の列の組）は、既存アプリ（販売のベータ版・生産の PoC・HCM）のテーブルと照らしていません（Q-29）
19. §1.0 の 3 区分は**区分があることまでがオーナーの想定**で、各区分に何を入れるか（とくに操作の記録をデータ HUB だけにしたこと、マスタの写しの扱い）は筆者の案です
20. オーナーの「SCM 系の共通項目とトランザクション系の共通項目」の「項目」を、**共通の取引（処理）と読んだのは筆者の解釈**です。カラム（列）の意味だった可能性は確かめていません
21. N28・N29 は 2026-12-16 に D-13・D-14 で決まったが、D-13 の「同期が済んだ時点の値を正とする」と D-14 の「訂正はアプリで行い同期で反映する」は筆者の読みで、オーナーに確かめていない。まだ同期していない値の扱いと突き合わせの手順も決まっていない
22. D-15 の「業務ロジックの結果」がどの粒度か（明細の全項目か、ID・数量・金額だけか）、計算途中のデータ（所要量計算の中間、原価計算の配賦の途中など）を本当に残さないでよいか（監査で計算の根拠を問われたときに、アプリ側で再現できるか）は確かめていない。マスタ（D-13）と操作の記録（TR-73）・伝票の連結（TR-70）は「業務ロジックの結果」ではないが、データ HUB に置くままにしている（筆者の判断）

---
## 13. 出典

取得日はすべて 2026-12-15。記事は curl で原文を取得しました（記事 1: 10,475 字、記事 2: 11,827 字）。

| # | 文書 | 何を確かめたか |
|---|---|---|
| 記事 1 | [Claude CodeからAWS ContextのMCPサーバーにつないで、業務用語の定義どおりのSQLが組み立てられるか試してみた](https://dev.classmethod.jp/articles/aws-context-glossary/)（DevelopersIO、2026-12-12） | S3 の用語集と Glue のテーブルを AWS Context にまとめ、Claude Code から MCP で 3 問。出力上限の件 |
| 記事 2 | [AWS Glue Data Catalog をメタデータハブとして活用する（ANT313）](https://dev.classmethod.jp/articles/reinvent-2026-ant313-aws-glue-data-catalog-metadata-hub/)（DevelopersIO、2026-12-13） | メタデータの 4 種類、3 つの役割、メタデータドリフト、デモの流れ |
| 発表 | [AWS Context is now generally available](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)（2026-12-01） | 提供リージョン 3 つ、接続できるデータ、つなげるエージェント |
| 発表 | [AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/)（2026-11-29） | 32 リージョン、料金の仕組み、対象サービス |
| 発表 | [AWS Glue Data Catalog adds Snowflake and Databricks integrations](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/)（2026-11-29） | 外部カタログの取り込み |
| 公式 | [Enabling auto-discovery](https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html) / [Asset types for AWS services](https://docs.aws.amazon.com/glue/latest/dg/aws-service-assets.html) | 対象サービス、Aurora がテーブル単位で列・制約・行レベルセキュリティの設定を含むこと |
| 公式 | [Adding business context](https://docs.aws.amazon.com/glue/latest/dg/catalog-business-context.html) / [Reference links for AI agents](https://docs.aws.amazon.com/glue/latest/dg/catalog-reference-links.html) / [System tables](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) | フォーム・用語集・参照リンク。参照リンクが Git の文書を指せること |
| 公式 | [AWS Context pricing](https://aws.amazon.com/data/context/pricing/) / [AWS Glue tables and S3 tables - AWS Context](https://docs.aws.amazon.com/context/latest/userguide/glue-data-catalog-source.html) | 0.04 USD / agent-unit、無料枠。Glue から渡る項目 |
| 公式 | [What is AWS Entity Resolution?](https://docs.aws.amazon.com/entityresolution/latest/userguide/what-is-service.html) / [What is AWS Lake Formation?](https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html) / [What is Amazon DataZone?](https://docs.aws.amazon.com/datazone/latest/userguide/what-is-datazone.html) / [AWS Glue Data Quality](https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html) / [EventBridge schema registries](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema-registry.html) | 各製品の概要（冒頭のみ） |

---
## 関連

- [04 データモデル](04-data.md) — 何をゴールデンマスタにし、どの取引を共通にするか
- [03 インフラ構成](03-infrastructure.md) — AWS の構成とスキーマの割り当て
- [06 AI 駆動開発の将来像](06-ai-driven-future.md) — 同じ知識を Claude Code の入力として使う
- [00 全体像](00-overview.md)
- [未決事項台帳](../open-questions.md)
- [事前整理の計画](../pre-project-plan.md) — §1〜§3 は柱 2 の 2-1
- [02 システム構成](02-system.md) — 連携の規則・DB の方針
