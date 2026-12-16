# インプリメント設計 05 プロダクトの標準

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-05** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | D-2・D-3・E-3・G-4 |
| 対象 | 製品のデータ構造・API・イベント・テナント分離・監査証跡など、後から直せない標準 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 由来 | 親の旧 §4.6（プロダクト側の標準化単位）を 2026-12-15 に移した。中身は 2026-12-09 版のまま |
| 関連 | [アーキテクチャ 04 データ](../architecture/04-data.md) / [02 知識からの生成](02-knowledge-generation.md) |

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| X-11 | 共通データ構造 | ❌ **無し** | 本書 §2 で扱う |
| X-12 | イベント定義 | ❌ **無し** | 本書 §2 で扱う |
| L-19 | マスタ統合 | ❌ **無し** | 方式案は [アーキテクチャ システム構成](../architecture/02-system.md)。標準は未着手 |
| L-20 | イベント連携 | ❌ **無し** | 基盤の選定も未（Q-34） |
| L-21 | 既存アプリ統合 | ❌ **無し** | 既存の中身が未確認（Q-29 / Q-30） |

---

## 2. 標準化の単位

[01](01-claude-code.md) は **開発環境**（`.claude/` 配下）の標準化でした。
[アーキテクチャ全体図](../pj-operation-guide.md)が決まったことで、
**プロダクトそのものの標準化**という別の軸が立ちます。

<!-- diagram:o-08 -->

<svg viewBox="0 0 1000 486" role="img" aria-label="標準化の 2 軸。左が開発環境の標準化（いつでも直せる）、右がプロダクトの標準化（後から直せない）。右の 8 単位はすべて未着手で、概要設計までに決める必要がある。" style="width:100%;height:auto;min-width:min(100%,820px);max-width:1000px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAO8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="14" font-weight="700" fill="var(--text)">標準化の 2 軸 — 直せるものと、直せないもの</text>
  <rect x="20" y="44" width="418" height="300" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="20" y="44" width="418" height="36" rx="14" fill="var(--accent)"/>
  <rect x="20" y="66" width="418" height="14" fill="var(--accent)"/>
  <text x="36" y="68" font-size="13.5" font-weight="700" fill="#fff">開発環境の標準化</text>
  <text x="422" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">いつでも直せる</text>
  <text x="36" y="100" font-size="10.5" fill="var(--muted)">Claude Code / GitHub / クラウド の使い方</text>
  <rect x="36" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <rect x="166" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">settings.json</text>
  <rect x="296" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <rect x="36" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">rules/</text>
  <rect x="166" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">skills/</text>
  <rect x="296" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agents/</text>
  <rect x="36" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">hooks/</text>
  <rect x="166" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">plugins/</text>
  <rect x="296" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">memory</text>
  <rect x="36" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <rect x="166" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">keybindings</text>
  <rect x="296" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="36" y="262" font-size="10" fill="var(--muted)">変えると開発のやり方が変わる。走りながら直してよい</text>
  <rect x="36" y="276" width="386" height="52" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-dasharray="5 4"/>
  <text x="50" y="296" font-size="10.5" font-weight="700" fill="var(--text)">現状: 標準あり 5 / 一部 4 / 無し 3</text>
  <text x="50" y="314" font-size="9.5" fill="var(--muted)">詳細はサブ設計 01 と O-05 の図</text>
  <rect x="462" y="44" width="518" height="368" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="462" y="44" width="518" height="36" rx="14" fill="var(--accent2)"/>
  <rect x="462" y="66" width="518" height="14" fill="var(--accent2)"/>
  <text x="478" y="68" font-size="13.5" font-weight="700" fill="#fff">プロダクトの標準化</text>
  <text x="964" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">後から直せない</text>
  <text x="478" y="100" font-size="10.5" fill="var(--muted)">製品のデータ構造・API・イベント</text>
  <rect x="478" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="504" cy="95.66" rx="5.7288" ry="2.2568"/><path d="M498.2712,95.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M498.2712,100 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="528" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ DB</text>
  <text x="528" y="113" font-size="9" fill="var(--muted)">スキーマ・命名・全社 ID の採番</text>
  <rect x="724" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M745.4864,93.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M747.5696,100.3472 h4.8608"/><path d="M747.5696,103.1248 h4.8608"/></g>
  <text x="774" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="774" y="113" font-size="9" fill="var(--muted)">伝票明細どうしの関連</text>
  <rect x="478" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.65" stroke-linecap="round"><circle cx="499.66" cy="157.226" r="1.9964"/><circle cx="499.66" cy="167.3816" r="1.9964"/><circle cx="509.0344" cy="157.226" r="1.9964"/><path d="M499.66,159.2224 V165.3852"/><path d="M509.0344,159.2224 v2.7776 a3.906,3.906 0 0 1 -3.906,3.906 h-1.5623999999999998"/></g>
  <text x="528" y="158" font-size="11.5" font-weight="700" fill="var(--text)">イベント定義</text>
  <text x="528" y="175" font-size="9" fill="var(--muted)">名前・項目・版・互換性</text>
  <rect x="724" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linecap="round"><path d="M745.66,155.924 v4.34 a4.34,4.34 0 0 0 8.68,0 v-4.34"/><path d="M748.0904,154.7088 v2.6039999999999996"/><path d="M751.9096,154.7088 v2.6039999999999996"/><path d="M750,164.604 v4.34"/></g>
  <text x="774" y="158" font-size="11.5" font-weight="700" fill="var(--text)">API 規約</text>
  <text x="774" y="175" font-size="9" fill="var(--muted)">OpenAPI・エラー・認可</text>
  <rect x="478" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M504,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="528" y="220" font-size="11.5" font-weight="700" fill="var(--text)">テナント分離の実装</text>
  <text x="528" y="237" font-size="9" fill="var(--muted)">判定の置き場所・漏れない保証</text>
  <rect x="724" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M750,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="774" y="220" font-size="11.5" font-weight="700" fill="var(--text)">監査証跡の形式</text>
  <text x="774" y="237" font-size="9" fill="var(--muted)">誰が・いつ・何を</text>
  <rect x="478" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M499.4864,279.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M501.5696,286.3472 h4.8608"/><path d="M501.5696,289.1248 h4.8608"/></g>
  <text x="528" y="282" font-size="11.5" font-weight="700" fill="var(--text)">法令要件の実装</text>
  <text x="528" y="299" font-size="9" fill="var(--muted)">電帳法・インボイス</text>
  <rect x="724" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="750" cy="281.66" rx="5.7288" ry="2.2568"/><path d="M744.2712,281.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M744.2712,286 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="774" y="282" font-size="11.5" font-weight="700" fill="var(--text)">マスタの履歴</text>
  <text x="774" y="299" font-size="9" fill="var(--muted)">有効期間 / バイテンポラル</text>
  <rect x="478" y="332" width="486" height="62" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="492" y="352" font-size="10.5" font-weight="700" fill="var(--text)">現状: 8 単位すべて未着手</text>
  <text x="492" y="370" font-size="9.5" fill="var(--muted)">変えると顧客のデータが影響を受ける。移行が必要になる</text>
  <text x="492" y="386" font-size="9.5" fill="var(--warn)">だから概要設計までに決める（1 月の対象）</text>
  <rect x="20" y="424" width="960" height="46" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="38" y="444" font-size="11.5" font-weight="700" fill="var(--text)">先に決めるのは右側。取り返しがつかないのは右側だから</text>
  <text x="38" y="462" font-size="10" fill="var(--muted)">左は後から直しても開発者が困るだけだが、右を後から直すと顧客のデータ移行が発生する</text>
</svg>

<!-- /diagram:o-08 -->

| 単位 | 標準化すること | 決めないと起きること |
|---|---|---|
| **共通マスタ DB** | スキーマ名・テーブル命名・全社 ID の採番・コード対応表の形 | モジュールごとに別のマスタができ、統合が成立しない |
| **共通トランザクション** | 伝票明細の関連（元明細 → 先明細 → 関係種別） | 分納・合算計上を表現できず、追跡が切れる |
| **イベント定義** | 名前・項目・版の付け方・互換性の壊し方 | 片方を直すともう片方が壊れる |
| **API 規約** | OpenAPI・エラーの返し方・認可の単位 | アダプタごとに作法が違い、保守できない |
| **テナント分離の実装** | テナント判定の置き場所・漏れない保証 | 1 箇所の書き忘れで他社データが見える |
| **監査証跡の形式** | 誰が・いつ・何を・どう変えたか | 監査で答えられない。後付けは困難 |
| **法令要件の実装** | 電帳法・インボイスの保存と記載事項 | データモデルからやり直しになる |
| **マスタの履歴** | 有効期間かバイテンポラルか、全マスタで統一するか | 時点指定で引くと層ごとに答えが違う |

<details>
<summary>詳細: なぜ「共通マスタ DB」が標準化の単位なのか</summary>

GrowthNow は**複数のモジュールが 1 つの製品として売られます**。
販売管理が持つ得意先と、会計が持つ取引先が別物なら「全データを保有」は名乗れません。

共通マスタをハブに置く方式を採るなら、**次を製品の標準として固定**する必要があります。

| 決めること | 例 |
|---|---|
| スキーマの分け方 | `hub`（ゴールデンマスタ・伝票の連結・在庫の移動と残高）/ `integration`（送信待ちイベント・ジョブ・取込の履歴）と、各アプリのスキーマ（[03](../architecture/03-infrastructure.md) §4.1） |
| 全社 ID の形 | 取引先 `BP-00042` のような、モジュール非依存の識別子 |
| コード対応表 | 販売の `C-015` と会計の `V-098` を同じ全社 ID に結ぶ表 |
| 請求先・納入先・支払先 | **同一法人でも別に識別する**（1 つにまとめると請求と配送が破綻する） |
| 配信方式 | 同期 API / イベント / CDC のどれで配るか（Q-33） |

**ここを個別モジュールの都合で決めさせると、後から統一できません。**

</details>

<details>
<summary>詳細: 開発環境の標準化との違い</summary>

| | 開発環境の標準化（[01](01-claude-code.md)） | プロダクトの標準化（本書） |
|---|---|---|
| 対象 | `.claude/` 配下・GitHub・クラウド | 製品のデータ構造・API・イベント |
| 変えたときの影響 | 開発のやり方が変わる | **顧客のデータが影響を受ける** |
| 変更の自由度 | 高い。いつでも直せる | **低い。移行が必要になる** |
| 決める時期 | 走りながらでよい | **概要設計までに決める** |

**右側のほうが取り返しがつきません。** だから 1 月の対象に入れています。

</details>

---

## このドキュメントで確認していないこと

1. 8 つの単位で足りるかは確かめていない。概要設計で割り直しが要る可能性がある
2. 「概要設計までに決める」は見込みで、各単位を決めるのに何日かかるかは見積もっていない
3. 共通マスタ DB の中身は [04](../architecture/04-data.md) で仕分けたが、スキーマの分け方（`hub` / `integration` / 各アプリ）は例であって決定ではない（2026-12-16 に呼び名を `hub` に揃えた）

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [アーキテクチャ 04 データ](../architecture/04-data.md) — 共通マスタの仕分け
- [01 AI 駆動開発の環境](01-claude-code.md) — 直せる側の標準
