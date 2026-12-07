---
task_id: "20261207-135531-pj-guide-impl-design"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-07T13:40:00"
completed: "2026-12-07T13:55:31"
request: "D1-D6 回答を反映。案件未確定のため AI 駆動開発で標準化すべき仕組みを整理（Claude Code×GitHub(gh)×AWS/Vercel、skill/subagents/plugin/memory、HTML or MS365 のドキュメント運用）。既存組織の skill が最適とは限らない前提で、必要な仕組みから洗い出す。先ずは PJ 運営ガイドとシステムインプリメント設計。未決事項は HTML で公開"
issue_number: null
pr_number: null
subagents: []
l0_gate: null
l0_retries: 0
l1_gate: null
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画

- **実行モード**: direct
- **判断理由**: オーナーから「既存組織の skill などが最適かは分からない。AI 駆動開発に必要になりそうな仕組みを標準化してほしい」と指示されたため、既存資産の整理ではなく**必要な仕組みの列挙 → 実測との突き合わせ**の順で構成した

## エージェント作業ログ

### [2026-12-07] secretary — D2 の参考実装調査

decision-cockpit（別リポジトリ）の card-review を読解。
依存は `@openai/codex-sdk`（Anthropic SDK ではない）。

構造: 画面カード → Server Action → DB 行（review_requests）→
GitHub Actions `workflow_dispatch` → CI 内で AI 実行 → 結果を DB へ → 画面がポーリング。

**UI がその場でエージェントを動かさない**点が要点。実装済みの制御を 9 項目抽出し、
インプリメント設計 §8 に記録した（認可／同時 1 件／日次上限／滞留回収／CAS 更新／
秘密衛生／指示混入対策／リンク安全性）。

**注**: コードを読んだだけで動作確認はしていない。

### [2026-12-07] secretary — 必要な仕組みの棚卸し（実測）

| 項目 | 実測値 |
|---|---|
| cc-sier Skill / Agent / rules | 18 / 20 / 9 |
| decision-cockpit Skill / Agent / rules | 8 / 11 / 11 |
| **共通 Subagent** | **0 件**（31 エージェント中） |
| Office 系 | **xlsx のみ**（company-sheet）。Word / PowerPoint 無し。実績も xlsx 1 本 |
| 受入 / acceptance Skill | **0 件** |
| Vercel 関連 | **0 件** |
| plugins ↔ .claude 未同期 | **3 件**（company-evolve / -quality-setup / -report） |

ライフサイクル 18 + 横断 10 = 28 項目に対し **✅ 3 / 🔶 13 / ❌ 12**。
案件実装の中核（要件定義・設計・受入・リリース）がまとまって空いていることを確認。

### [2026-12-07] secretary — 成果物作成

`docs/erp/` に 4 本（Pages 配信側に配置。artifact-placement の analyses と同じ扱い）:

| ファイル | 行数 | 内容 |
|---|---|---|
| pj-operation-guide.md | 247 | PJ 運営ガイド v0.1 |
| system-implementation-design.md | 395 | システムインプリメント設計 v0.1 |
| requirements-deliverables.md | 157 | 要件定義 成果物一覧（33 件 / ◎18） |
| open-questions.md | 124 | 未決事項台帳（未決 28 / 決定 6） |

### [2026-12-07] secretary — HTML 配信

`.claude/hooks/generate-erp-html.sh` を新規作成（generate-insights-analyses-html.sh の複製）。
**共通化せず複製したのは意図的**: docs/index.html を書き換えるスクリプトは 4 本あり、
1 本の正規表現が別カードを巻き込んで消した実績（2026-08-16、6 日間未検知）があるため、
動いている側に触れない方を選んだ。

**カード衝突の検証（4 本すべて）**:

| スクリプト | 検証方法 | 結果 |
|---|---|---|
| generate-erp-html.sh | 実行 | カード 9 → 10、既存保持 |
| generate-dashboard.sh | 実行 | **index.html を全再生成するため ERP カードが消えることを確認 → 生成器側にカード定義を追加して修正**。再実行で保持 |
| generate-daily-digest-html.sh | 実行 | 除去対象は ./daily-digest/ のみ。保持 |
| generate-insights-html.py | **コード確認のみ** | PROJECTS_PAT が無くローカル実行不可。正規表現が `./insights/index\.html` に限定されており ./erp/ は対象外 |

最終: カード 10 件、ERP カード 1 件で安定。

### [2026-12-07] secretary — 未実施事項

- Markdown → Word / PowerPoint の変換は**未検証**（Q-10 / Q-11 / Q-12 として台帳に登録）
- decision-cockpit card-review は**動作確認していない**
- 不足している仕組み 12 件は**まだ 1 つも作っていない**（作る順のみ定義）
- 1 月必須 18 件の**工数を見積もっていない**
- 本ガイド・設計は**運用して検証していない**（ともに v0.1 素案）

## reward
```yaml
score: 0.8
signals:
    completed: true
    artifacts_exist: false
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-07T13:56:19"
```
