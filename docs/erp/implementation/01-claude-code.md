# インプリメント設計 01 AI 駆動開発の環境（Claude Code）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-01** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-5 |
| 対象 | 案件リポジトリに置く Claude Code 一式（CLAUDE.md・settings.json・Skill・Subagent・ルール・Memory・Plugin） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 由来 | 親の旧 §4（標準化の単位）・§4.1〜4.5 を 2026-12-15 に移した。中身は 2026-12-07 版のまま |
| 関連 | [02 知識からの生成](02-knowledge-generation.md) / [03 GitHub](03-github.md) |

---

**AI（Claude Code）が動く環境を、案件ごとに同じ形で用意するための設計です。** ここが揃っていないと、02 の生成も 03 の検査も案件ごとにばらつきます。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | 🔶 一部 | `/company-spawn` はあるが初期構成の標準が未定義 |
| X-01 | Subagent カタログ | ❌ 不整合 | **共通 0 件**、命名規則なし |
| X-02 | Skill カタログ | 🔶 一部 | 台帳はあるが **3 件が真ソース未同期** |
| X-03 | ルール体系 | ✅ あり | 9 本。ただし変更に人のレビューが無い |
| X-04 | Memory 運用 | 🔶 一部 | 8 件。運用基準が未定義 |
| X-05 | Plugin 配布 | 🔶 一部 | 構造はあるが版管理・配布手順が未確立 |
| X-06 | 秘密情報管理 | 🔶 一部 | 個別対応。標準なし |
| X-07 | 権限設計 | ❌ 無し | AI に許す操作の定義が無い |
| X-10 | コスト管理 | 🔶 一部 | 方針設定のみ |

**X-03・X-06・X-07・X-10 は、本書では「決めること」をまだ書いていません**（末尾の「確認していないこと」の 2）。

---

## 2. 標準化の単位

<!-- diagram:o-05 -->

<svg viewBox="0 0 900 514" role="img" aria-label="Claude Code で標準化すべきファイルの一覧。.claude 配下の 12 分類について、標準あり・一部・無しを色で示している。" style="width:100%;height:auto;min-width:738px;max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="24" y="26" font-size="13" font-weight="700" fill="var(--text)">.claude/ で標準化する単位</text>
  <rect x="24" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="68" font-size="13.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <text x="42" y="89" font-size="11" fill="var(--muted)">プロジェクト指示書</text>
  <rect x="40" y="98" width="60" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="70" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">201 行</text>
  <rect x="316" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="42" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="68" font-size="13.5" font-weight="700" fill="var(--text)">settings.json</text>
  <text x="334" y="89" font-size="11" fill="var(--muted)">許す操作 / 許さない操作</text>
  <rect x="332" y="98" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="366" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">方針未定</text>
  <rect x="608" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="608" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="626" y="68" font-size="13.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <text x="626" y="89" font-size="11" fill="var(--muted)">外部接続（版を固定）</text>
  <rect x="624" y="98" width="45" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="646" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">あり</text>
  <rect x="24" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="170" font-size="13.5" font-weight="700" fill="var(--text)">rules/ ※非公式</text>
  <text x="42" y="191" font-size="11" fill="var(--muted)">CLAUDE.md の分割</text>
  <rect x="40" y="200" width="46" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="63" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">9 本</text>
  <rect x="316" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="316" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="334" y="170" font-size="13.5" font-weight="700" fill="var(--text)">skills/</text>
  <text x="334" y="191" font-size="11" fill="var(--muted)">工程の手順＋スラッシュ</text>
  <rect x="332" y="200" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="358" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">19 種</text>
  <rect x="608" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="144" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="170" font-size="13.5" font-weight="700" fill="var(--text)">agents/</text>
  <text x="626" y="191" font-size="11" fill="var(--muted)">役割（Subagent）</text>
  <rect x="624" y="200" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="664" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">命名未統一</text>
  <rect x="24" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="246" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="272" font-size="13.5" font-weight="700" fill="var(--text)">hooks/</text>
  <text x="42" y="293" font-size="11" fill="var(--muted)">自動実行</text>
  <rect x="40" y="302" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="66" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">26 本</text>
  <rect x="316" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="272" font-size="13.5" font-weight="700" fill="var(--text)">plugins/</text>
  <text x="334" y="293" font-size="11" fill="var(--muted)">配布の単位</text>
  <rect x="332" y="302" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="372" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">版管理なし</text>
  <rect x="608" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="272" font-size="13.5" font-weight="700" fill="var(--text)">memory</text>
  <text x="626" y="293" font-size="11" fill="var(--muted)">持ち越す事実</text>
  <rect x="624" y="302" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="658" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">基準未定</text>
  <rect x="24" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="24" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="42" y="374" font-size="13.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <text x="42" y="395" font-size="11" fill="var(--muted)">並列編成の定義</text>
  <rect x="40" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="62" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="316" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="316" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="334" y="374" font-size="13.5" font-weight="700" fill="var(--text)">keybindings</text>
  <text x="334" y="395" font-size="11" fill="var(--muted)">操作の割り当て</text>
  <rect x="332" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="354" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="608" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="608" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="626" y="374" font-size="13.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="626" y="395" font-size="11" fill="var(--muted)">表示・出力スタイル</text>
  <rect x="624" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="646" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="24" y="456" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="46" y="468" font-size="11.5" fill="var(--muted)">標準あり</text>
  <rect x="224" y="456" width="14" height="14" rx="4" fill="var(--warn)"/>
  <text x="246" y="468" font-size="11.5" fill="var(--muted)">一部・基準未定</text>
  <rect x="424" y="456" width="14" height="14" rx="4" fill="var(--ng)"/>
  <text x="446" y="468" font-size="11.5" fill="var(--muted)">無し（作る）</text>
  <text x="24" y="496" font-size="11" fill="var(--muted)">※ commands/（カスタムスラッシュコマンド）は入れない — Skills に統合済み。公式ドキュメントの /slash-commands は /skills へリダイレクトする</text>
</svg>

<!-- /diagram:o-05 -->

### 2.1 リポジトリ初期構成（L-01）

案件リポジトリに最初から入れるもの。

```
{repo}/
├── CLAUDE.md              規約（AI が常時読む）
├── .claude/
│   ├── agents/            役割定義
│   ├── skills/            工程手順
│   ├── rules/             詳細ルール
│   └── settings.json      許可・禁止操作
├── .mcp.json              外部接続（**版を固定する**）
├── .github/workflows/     CI/CD
└── docs/
    ├── design/            設計書（MD 原本）
    └── decisions/         決定記録
```

| 決めること | 論点 |
|---|---|
| CLAUDE.md の構成 | 何を書き、何を `rules/` に外出しするか |
| `settings.json` | **AI に許さない操作**をどう表現するか（X-07） |
| `.mcp.json` | 版を固定する（固定していなかったため再現不能になった実例あり） |

### 2.2 Subagent カタログ（X-01）

| 決めること | 案 |
|---|---|
| 命名 | 役割名で統一（`-engineer` / `-developer` のどちらかに寄せる） |
| 粒度 | 工程 × 観点。多すぎると選べない |
| 権限 | 役割ごとに使える操作を制限する |
| レビュー系 | **観点ごとに分ける**（decision-cockpit の 3 観点レビュアーが参考） |

> **レビューは観点を分けたほうが効きます。** 同じ指示の複数実行は同じ見落としをしますが、観点が違えば別の穴を見つけます。

### 2.3 Skill カタログ（X-02）

工程（L-01〜L-21）に対応させます。足りないものは親の §7（作る順）で作ります。

| 決めること | 論点 |
|---|---|
| 真ソースとランタイムの同期 | **手動コピーは守られていない**（3 件ずれ）。自動化するか、二重配置をやめる |
| 長さ | 長い手順書は読まれない。詳細は参照ファイルへ |
| 対話と自動の境界 | 人が決める部分を手前に寄せ、以降は自動 |

### 2.4 Memory 運用（X-04）

| 決めること | 案 |
|---|---|
| 何を置くか | **検証済みの事実**と**人からの指示**。推測は置かない |
| 何を置かないか | コード構造・履歴（リポジトリを見れば分かる） |
| 鮮度 | 古くなったら消す。**書いた時点の観測**であることを明示 |
| 案件を越えるか | 案件固有 / 人固有 / 組織共通を分ける |

### 2.5 Plugin 配布（X-05）

| 決めること | 論点 |
|---|---|
| 版 | 版を付ける。どの案件がどの版か追える |
| 配布 | 他メンバーが入れられる手順 |
| 更新 | 案件側で改変されたものを本体へ戻す道筋 |

---

## このドキュメントで確認していないこと

1. 分割のときに中身は変えていない。図 O-05 の数（Skill 19 種・hooks 26 本など）と §1 の状況は 2026-12-07 前後の実測のままで、数え直していない
2. X-03 ルール体系・X-06 秘密情報管理・X-07 権限設計・X-10 コスト管理は、親 §3 で必要とした仕組みだが、本書では決めることを書いていない
3. 社内に既存の開発標準があるかを確認していない（Q-24）。あれば本書と衝突する
4. decision-cockpit 側の Skill 構成を標準の出発点にする案（親 §4.1）は、中身を比べて決めたものではない

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [02 知識からデータモデル・アプリ構成を作る](02-knowledge-generation.md) — この環境の上で動く生成の仕組み
- [03 GitHub](03-github.md) — PR・Actions・承認の設定
