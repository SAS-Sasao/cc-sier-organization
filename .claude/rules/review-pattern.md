# 3層レビュー + auto-merge パターン

`/company-daily-digest`, `/company-diagram`, `/company-drawio`, `/company-erp` で採用する共通レビュー設計。PR 自動マージまでを統合実行する Skill は全てこのパターンに従う。

## 3層レビューの全体像

| 層 | 評価者 | 目的 | 実装 |
|---|---|---|---|
| **L0 機械レビュー** | シェル/Node スクリプト | 決定論的・定量チェック | grep / ls / 外部スクリプト（例: `review-drawio.js`） |
| **L1 セルフ構造ゲート** | 秘書（author） | 構造・フォーマット・必須項目存在 | `masters/quality-gates/` の必須項目を自己チェック |
| **L2 独立 LLM レビュー** | **fresh `general-purpose` agent** | 内容品質・整合性 | `references/review-prompt.md` で 6軸採点、JSON 出力 |

## なぜ fresh general-purpose agent か

- `lead-developer` 等の専門エージェントはコード/技術方針向きで文面評価の fit が弱い
- 執筆者（秘書）自身に評価させると authoring bias が発生
- fresh な general-purpose は WebFetch/Read 等全ツールを持ち、画像 Read も可能
- 独立コンテキストで採点の一貫性と客観性を担保

## L2 採点 6軸構成

Skill ごとに軸の中身は変わるが、**共通で必ず 6軸 + composite + 致命軸**で設計する:

```json
{
  "s1_structure": 0.00,        // 構造準拠（致命軸★が多い）
  "s2_*": 0.00,                // Skill 固有（致命軸）
  "s3_*": 0.00,                // Skill 固有
  "s4_*": 0.00,
  "s5_*": 0.00,
  "s6_*": 0.00,                // 禁則違反系（致命軸）
  "composite": 0.00,
  "verdict": "pass|fail",
  "critical_triggered": false,
  "findings": [],
  "fix_suggestions": []
}
```

## 判定ルール（統一）

- **致命軸** のいずれかが `< 0.5` → composite 強制 0.00, verdict = fail, critical_triggered = true
- **必須セクション欠落** → composite 強制 0.00, verdict = fail, critical_triggered = true（数値均し込みで通過させない）
- それ以外: composite = 等重み平均、`≥ 0.85` で pass

## リトライポリシー

- 各層 **1 回まで** 自動修正リトライ
- L1 fail → 秘書が自動修正 → 再チェック → それでも fail なら中断
- L2 fail → reviewer の findings/fix_suggestions を秘書にフィードバック → 1 回修正 → 再採点 → fail なら **auto-merge 中止**
- L2 リトライ後も fail の場合: round 2 の findings も修正した上で、PR 本文に L2 スコア・findings を記載して提出。**auto-merge は設定せず**オーナーの手動マージ判断を待つ（2026-12-12〜19 の週で 4 件がこのパスを通過）

### L2 が 2 回 fail した場合のオーナーエスカレーション

auto-merge 中止後、以下の手順でオーナー判断に回す（#1141・#1144 で確立、2026-12-21）:

1. **2 回目の指摘も直す**（3 回目の採点はしない。ルール上は 1 回リトライまでなので、3 回目の採点義務はない）
2. **PR を作成し、本文に以下を明記**:
   - L2 スコア推移（1 回目・2 回目の composite と致命軸の値）
   - 「決まりにより auto-merge しない。マージはオーナーの判断に回す」
   - 2 回目の指摘への対応内容
   - 直した後の採点をしていない旨（未検証事項として）
3. **task-log の status を `blocked` にする**（`completed` にしない）
4. オーナーがマージ可否を判断 → マージ後に task-log を `completed` に更新

❌ 3 回目の採点なしに自動マージしない（オーナーの明示承認が必要）
❌ L2 fail を無視してマージしない（PR 本文にスコアと経緯を必ず残す）

## Skill 別の致命軸設計

| Skill | 致命軸 | 備考 |
|---|---|---|
| `/company-daily-digest` | s2 リンク完全性 / s6 禁則違反 | L2 2層（L0 なし）。s6 頻出パターン下記参照 |

### `/company-daily-digest` s6 禁則違反の頻出パターン

2026-04-13（s6=0.80）・2026-04-19（s6=0.65 → retry 後 0.95）で再発した L2 retry 原因:

1. **D章ステータス列の絵文字**: quality-gate テンプレートに `✅ 成功` の記載があるが、L2 review-prompt は「絵文字禁止」を明記。生成時は文字列 `成功` / `失敗` / `0件` を使用すること
2. **B章サブセクション省略**: quality-gate は「該当記事がないサブセクションは省略可」と記載するが、L2 reviewer は全サブセクション（B1-B6）の存在を期待する。該当記事なしの場合は `該当する記事はありませんでした` と明記して残す
| `/company-diagram` | s1 構造準拠 / s2 IaC生成 / s6 英語ラベル | L0: IaC存在+英語ラベル、L1: HTML 7セクション |
| `/company-drawio` | s2 エッジ貫通 / s6 HTML埋め込み禁則 | L0: `review-drawio.js` 実行 |
| `/company-diagram-v2` | s2 IaC / s6 drawio品質 | L0①: `validate_drawio.py` + L0②: `review-drawio.js`（貫通検査） |
| `/company-erp` | s4 横断整合 | L0: `review-erp-docs.sh`（構造・参照）+ `check-consistency.py`（横断整合 M/R/N/S/F/Q/T、正本 `facts.yaml`）。L2 に `impact.py` の影響範囲一覧を渡して横断観点で採点（#1124） |

### `/company-diagram-v2` L0 エッジ貫通誤検知の回避（フラット構造パターン）

`review-drawio.js` のエッジ貫通検査は source/target セルの **2 階層上まで** parent を遡り、同一コンテナ内であれば除外する設計。VPC → Subnet → Service Group → Service のように **4 層以上ネスト** すると、エッジの両端が共通の祖先に到達できず、false-positive の「貫通」が大量発生する（PR #638 で 11 件誤検知、l0_retries=1）。

**解決策**: draw.io XML 生成時に以下のフラット構造を採用する:

1. 全サービスアイコンは `aws-cloud` コンテナの **直下** に配置（VPC/Subnet のネストコンテナを作らない）
2. VPC・サブネット・AZ の論理的な囲みは **グループ矩形（style に group 指定）** またはラベル付き背景矩形で表現
3. 詳細 HTML の「レイヤー構成」セクションで VPC/Subnet/AZ の論理配置を表形式で記載

この知見は PR #653（ai-virtual-office-aws）で MEMORY.md 参照により **初回 L0 PASS**（retry=0）を達成し、有効性が確認されている。

### `/company-diagram-v2` L0 外部アクター接続の誤検知回避

フラット構造を採用しても、**外部アクター**（Developer / GitHub / Slack 等の `aws-cloud` 外要素）からコンテナ内サービスへのエッジは貫通として検知される（PR #686 で 5 件誤検知 + ラベル交差 3 件、l0_retries=1）。

**対策**:
1. 外部アクターから `aws-cloud` 内サービスへの接続は **icon-to-icon**（アクターアイコン → サービスアイコン直接）で結び、コンテナ自体を source/target にしない
2. エッジラベルが他のエッジやノードと視覚的に交差する場合は **ラベル位置を移動**（`exitX/exitY` / `entryX/entryY` を調整、またはラベルのオフセット変更）

### L0 スクリプト共通: コードブロック内の誤検知回避

L0 スクリプトが HTML タグ（`<svg>`, `<figure>` 等）を grep で検出する場合、**コードブロック（`` ` `` / `` ``` ``）内のコード片**が false positive を引き起こす（`review-erp-docs.sh` #1024 で実例: `` `<svg ...>` `` を図と誤認）。

**対策**:
1. 行頭一致に限定する（`^<svg` のように `^` プレフィックスを付ける）
2. インラインコード（`` ` `` で囲まれた部分）を除外してから検査する
3. コードフェンス（` ``` `）の範囲を skip するロジックを入れる

### L2 失敗パターン: 想定を事実として記述

L2 reviewer が「事実でない記述を事実として書いている」ことを理由に fail を返すパターン（#1041 で 2 文書が 1 回目 fail、composite 0.78/0.81 → 修正後 0.90）。

**頻出例**:
- 「10 箇所に人手が挟まっている」（実測していない数字を断言）
- 「連携層ができれば消せる 7 箇所」（検証していない見込みを確定表現）
- 文書 A と文書 B の間で同じ要素の記述が矛盾（在庫の置き場所、キューの方針等）

**対策**:
- 想定は「〜と想定」「〜の見込み（未確認）」等の語尾を付ける
- 文書を分割・移設する際は、共通要素の記述を照合して整合性を確認する
- CLAUDE.md の「不確実さを分量で埋めない」ルールの具体的適用

### L2 失敗パターン: 再採点で初回と異なる新規指摘

L2 round 1 の findings を修正して再採点すると、round 1 では指摘されなかった**新規の問題**が round 2 で発見されるパターン。2026-12-12〜12-19 の週次実測で、L2 対象 37 件中 27 件（73%）が retry を要し、うち 4 件は retry 後も composite < 0.85 だった。

**原因**: round 1 で重大な問題（件数の不一致、参照切れ等）が多い場合、reviewer はそこに注力し、文書間の整合性や語尾の一貫性など二次的な問題を見落とす。round 1 の修正後は一次的な問題が消え、二次的な問題が浮上する。

**主因軸**: s4（横断整合）が最頻の fail 軸。複数文書を同時に変更するタスクで顕著（ERP の 31 文書同時整理で round 1: 0.75 → round 2: 0.84 fail、14 件修正 → 7 件新規指摘）。

**対策**:
- 1 回の修正で round 1 の findings **だけでなく**、同種の問題が他にないか横断確認する（例: 「§0 の参照が古い」→ 他の §0 も確認）
- 特に s4: 1 文書の修正が他文書の参照に波及するため、修正時に `check-consistency.py`（ERP）や grep で参照先も更新する
- round 2 fail で新規指摘が出た場合もすべて修正を反映する（リトライ上限のため再採点はしないが、指摘内容は反映してからオーナーに提出）

## 9フェーズ統合実行フロー（diagram/drawio 型）

```
Phase 0  ヒアリング（--yes でスキップ可）
Phase 1  前処理（branch / task-log 初期化）
Phase 2  MCP 生成
Phase 3  ファイル配置（必須全ファイル）
Phase 4  L0 機械レビュー
Phase 5  L1 セルフ構造ゲート
Phase 6  L2 独立 LLM レビュー
Phase 7  PR 作成 & 自動マージ（gh pr merge --auto --squash --delete-branch）
Phase 8  task-log 完了更新 + Issue 作成 + 報告
```

`/company-daily-digest` は Phase 0 なし（Q&A 不要、固定入力）、Phase 7 の後に main 直コミットの HTML 再生成工程が追加される 8 フェーズ構成。

## 必須セクション欠落の検出設計

**1 セクション欠落で composite 0.5 減点程度の均し込みでは検出漏れが発生する**（6軸平均で (0.3+5)/6 = 0.88 となり 0.85 を超えてしまう）。対策:

1. L1 で機械的に grep → 1 つでも欠落で retry
2. L2 review-prompt.md に **「必須セクションのうち 1 つでも欠落している場合、他のスコアに関わらず critical_triggered = true かつ verdict = fail を強制」** を明記
3. s1（構造準拠）を致命軸に昇格

過去の教訓: 2026-04-11 /company-diagram 初回実運用で コスト概算 と 学習ポイント の欠落が L2 通過し、PR #251 → #253 → #254 の 3 段階ですり抜け修正が発生（`feedback_skill_rewrite_regression.md`）。

## task-log への記録

L0/L1/L2 の結果は task-log の YAML フロントマターに必ず記録:

```yaml
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.98
l2_retries: 0
l2_scores:
  s1_structure: 1.00
  s2_iac: 1.00
  ...
```

## 関連

- @.claude/rules/skill-development.md — SKILL.md リライト時の取りこぼし防止
- @.claude/rules/task-log.md — task-log 形式
- @.claude/rules/git-workflow.md — PR + auto-merge
