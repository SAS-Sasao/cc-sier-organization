# インプリメント設計 06 ドキュメント生成

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-4 |
| 対象 | Markdown を原本にした HTML / Word / Excel / PowerPoint の書き出し |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 由来 | 親の旧 §7（ドキュメント生成）を 2026-12-15 に移した。中身は 2026-12-07 版のまま |
| 関連 | [成果物一覧](../requirements-deliverables.md) |

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-16 | ドキュメント生成 | 🔶 **Excel のみ** | `/company-sheet`（xlsx）。**Word / PowerPoint 無し**、実績も xlsx 1 本 |

---

## 2. 形式ごとの現状と方式

| 形式 | 現状 | 必要なもの |
|---|---|---|
| HTML | ✅ 仕組みあり | — |
| Excel | ✅ `/company-sheet` | — |
| **Word** | ❌ **無し** | 要件定義書・設計書の書き出し |
| **PowerPoint** | ❌ **無し** | 企画・投資判断資料 |

### 2.1 方式の案

<!-- diagram:e-05 -->

<svg viewBox="0 0 840 292" role="img" aria-label="ドキュメントの変換。Markdown を原本として HTML・Word・PowerPoint を生成する。HTML は実装済み、Word と PowerPoint は未実装。" style="width:100%;height:auto;min-width:min(100%,688px);max-width:840px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arE5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAE5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWE5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNE5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shE5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlE5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAE5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="24" y="78" width="250" height="84" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shlE5)"/>
  <circle cx="60" cy="120" r="19" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.12" stroke-linejoin="round"><path d="M53.8744,110.576 h8.0104 l4.240799999999999,4.240799999999999 v14.607199999999999 h-12.251199999999999 Z"/><path d="M56.7016,120.4712 h6.5968"/><path d="M56.7016,124.2408 h6.5968"/></g>
  <text x="90" y="112" font-size="15" font-weight="700" fill="var(--text)">Markdown</text>
  <text x="90" y="131" font-size="10.5" fill="var(--muted)">原本。Git で差分管理</text>
  <text x="90" y="148" font-size="10" fill="var(--accent)">ここだけを編集する</text>
  <path d="M282,120 C340,120 340,50 396,50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arE5)"/>
  <rect x="404" y="24" width="300" height="52" rx="11" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shE5)"/>
  <text x="424" y="47" font-size="13.5" font-weight="700" fill="var(--text)">HTML</text>
  <text x="424" y="64" font-size="10" fill="var(--muted)">読む用・GitHub Pages</text>
  <rect x="642" y="40" width="54" height="20" rx="10" fill="color-mix(in srgb,var(--ok) 15%,transparent)" stroke="var(--ok)"/>
  <text x="669" y="54" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">あり</text>
  <path d="M282,120 C340,120 340,122 396,122" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arE5)"/>
  <rect x="404" y="96" width="300" height="52" rx="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.8" filter="url(#shE5)"/>
  <text x="424" y="119" font-size="13.5" font-weight="700" fill="var(--text)">Word</text>
  <text x="424" y="136" font-size="10" fill="var(--muted)">要件定義書・設計書</text>
  <rect x="642" y="112" width="54" height="20" rx="10" fill="color-mix(in srgb,var(--ng) 15%,transparent)" stroke="var(--ng)"/>
  <text x="669" y="126" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">無し</text>
  <path d="M282,120 C340,120 340,194 396,194" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arE5)"/>
  <rect x="404" y="168" width="300" height="52" rx="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="1.8" filter="url(#shE5)"/>
  <text x="424" y="191" font-size="13.5" font-weight="700" fill="var(--text)">PowerPoint</text>
  <text x="424" y="208" font-size="10" fill="var(--muted)">企画・投資判断資料</text>
  <rect x="642" y="184" width="54" height="20" rx="10" fill="color-mix(in srgb,var(--ng) 15%,transparent)" stroke="var(--ng)"/>
  <text x="669" y="198" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="24" y="234" width="792" height="44" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="40" y="254" font-size="10.5" font-weight="700" fill="var(--text)">Office 側を直接編集しないこと。原本が 2 つに割れる</text>
  <text x="40" y="270" font-size="10" fill="var(--muted)">Word / PowerPoint の生成は未実装（Q-10 / Q-11）。社内フォーマットを再現できるかも未検証（Q-12）</text>
</svg>

<!-- /diagram:e-05 -->

**原本を 1 つに保つことが要点です。** Office 側を直接編集すると原本が割れます。

### 2.2 決めること

| # | 論点 |
|---|---|
| 1 | 社内フォーマット（表紙・改訂履歴・承認欄）の有無 |
| 2 | 変換で再現できるか。できないなら、どこまでを変換に任せるか |
| 3 | 承認後の版をどこに置くか（SharePoint か Git か） |
| 4 | 図をどう埋め込むか |

> **社内フォーマットが決まっている場合、Markdown からの変換では再現できない可能性があります。** その場合は「中身は MD、体裁はテンプレート」の分離が要ります。**未検証です。**

---

## このドキュメントで確認していないこと

1. Markdown → Word / PowerPoint の変換**可否を検証していない**
2. 社内フォーマット（表紙・改訂履歴・承認欄）があるかを確認していない

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [成果物一覧](../requirements-deliverables.md)
