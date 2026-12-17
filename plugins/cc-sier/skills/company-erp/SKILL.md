---
name: company-erp
description: >
  データドリブン ERP「GrowthNow」案件を進める Skill。未決事項を詰める、
  要件定義書・概要設計書の章を起こす、ERP 基礎知識のトピックを書く、
  進捗を棚卸しする。成果物は docs/erp/ に置き、L0/L1/L2 レビューを通して
  HTML 公開まで完走する。
  「ERP」「GrowthNow」「論点」「未決」「要件定義」「概要設計」「外部IF」
  と言われたとき、または /company-erp を実行したときに使用する。
---

# CC-SIer ERP 案件推進 Skill

GrowthNow（自社 ERP + AX 化）の要件定義・概要設計を 2027-01-31 までに出すための作業 Skill。

**この Skill が守る一番の規律**: 確認していないことを、確認していないと書く。
本組織の実測では `status: completed` のタスク記録 237 件中、未検証事項を書いていたのは
18 件（7.6%）だけだった。L0 でこれを機械的に止める。

---

## 1. モード判定

依頼内容から次のいずれかを選ぶ。判断がつかないときは聞く。

| モード | トリガー語 | 主な出力 |
|---|---|---|
| `論点` | 論点 / 未決 / 台帳 / 決まった / 判断 | `open-questions.md` の更新・決定の記録 |
| `要件` | 要件定義 / 要件を書く / スコープ / 外部IF | 要件定義書の章 |
| `設計` | 概要設計 / 方式 / データモデル / アーキ | 概要設計書の章 |
| `基礎` | ERP 基礎 / トピック / 用語 / 業務知識 | 基礎知識トピック |
| `図` | 図 / 図解 / SVG / ダイアグラム / 可視化 | `diagram-inventory.md` の更新と図の実装 |
| `棚卸し` | 進捗 / 状況 / 棚卸し / どこまで | 突き合わせ結果（**ファイル生成なし**） |

`棚卸し` のみ Git 操作・task-log を伴わない。残り 5 モードは Phase 1 以降を通す。

---

## 2. 成果物の置き場所

| 種別 | 配置 |
|---|---|
| ERP ドキュメント（MD 原本） | `docs/erp/*.md` |
| HTML（生成物） | `docs/erp/*.html` + `docs/erp/index.html` |
| タスクログ | `.companies/{org}/.task-log/` |

`docs/erp/` はリポジトリルート側に置く。ブラウザから読ませるためで、
`docs/insights/analyses/` と同じ扱い（`@.claude/rules/artifact-placement.md` の例外）。
**組織スコープ（`.companies/{org}/docs/`）に作らないこと。**

既存ドキュメント:

| ファイル | 役割 |
|---|---|
| `pj-operation-guide.md` | 運営の型 |
| `system-implementation-design.md` | AI 駆動開発の標準化（**親**。必要な仕組み・現状・作る順・完了判定だけを持つ） |
| `implementation/*.md` | **インプリメント設計のサブ**（01 Claude Code / 02 知識からの生成 / 03 GitHub / 04 クラウド / 05 プロダクトの標準 / 06 文書生成 / 07 改修受付）。**ツールや内容ごとの設計はここに書き、親には足さない** |
| `requirements-deliverables.md` | 成果物一覧（PM-03。§1 要件定義まで / §2 要件定義から。**ID とタグの凡例もここ**） |
| `open-questions.md` | 未決事項台帳（**全モードで参照する**） |
| `diagram-inventory.md` | 図の棚卸し（5W2H）|
| `basics/*.md` | **ERP 入門シリーズ**。学習順にファイル名を `NN-` で始める |
| `architecture/*.md` | **アーキテクチャシリーズ**（全体像 / ビジネス / システム構成 / インフラ）。**製品の構造はここに書き、`pj-operation-guide.md` には全体図 A-01 と全体イメージ詳細 A-20 だけを置く**（A-20 はオーナー指示 2026-12-16） |

---

## 3. フェーズ

| Phase | 名称 | 中断条件 |
|---|---|---|
| 0 | モード判定・ヒアリング | — |
| 1 | 前処理（fetch / branch / task-log） | git dirty |
| 2 | 作成・更新 | — |
| 3 | L0 機械レビュー | 致命 1 件以上 |
| 4 | L1 セルフ構造ゲート | 2 回目も fail |
| 5 | L2 独立 LLM レビュー | 2 回目も fail |
| 6 | HTML 生成 + カード保全確認 | 生成失敗 / カード異常 |
| 6.5 | **視覚確認**（スクリーンショット + 崩れ検査） | 致命 1 件以上 |
| 7 | PR 作成・auto-merge | — |
| 8 | task-log 完了 + 報告 | — |

---

## 4. Phase 1: 前処理

```
1. .companies/.active から {org-slug}
2. git config user.name → {operator}
3. git fetch --prune && git pull --ff-only     ← 必須
4. git status --porcelain が空でなければ中断
5. ブランチ: {org-slug}/docs/{YYYY-MM-DD}-erp-{slug}
6. task-log を YAML フロントマター形式で作成
```

### ⚠️ 手順 3 と 4 を飛ばさないこと

観測データ（`.case-bank/` `.session-summaries/` `.conversation-log/`）は hook が常時書き換える。
**dirty のままブランチを切ると、成果物と一緒にコミットされて main と必ず衝突する。**
実例: PR #807 は 7 ファイル中 5 件が観測データで、rebase が必要になった。

dirty なら先に main へ直コミットして clean にする（`@.claude/rules/git-workflow.md` の許可対象）。

---

## 5. Phase 2: モード別の作業

### 5.1 共通ルール

- **既存ファイルを読んでから書く。** とくに `open-questions.md` は全モードで参照する
- **外部 URL を根拠にするときは `curl` で原文を取る**（`@.claude/rules/web-content-fetch.md`）
- **本体には成果物として書くべき内容だけを書く**（オーナー指示 2026-12-17）。置き場所を分ける:
  確認していないこと → `verification-items.md`（確認事項一覧）に `## {文書 ID} {題名}` の節を立てて番号つきで（L0 の A・致命）。
  書くまでの流れ（いつ・誰の指示で・何を変えたか）→ `revision-history.md`（改版履歴）。
  未決の問い → `open-questions.md`（§1 に Q、起票前は §4 に N。文書の中に未決の一覧を作らない）。
  本文から指すときは「確認事項一覧の AR-03-4」「N21」のように ID で書く
- メタ表に `| 履歴・確認事項 |` 行（改版履歴・確認事項一覧・未決事項台帳へのリンク）を置く（L0 の A）
- 冒頭に `| 項目 | 内容 |` のメタ表（作成日・種別・対象・関連）を置く
- **メタ表に `文書 ID` / `領域` / `段階` / `成果物` の 4 行を置く**（2026-12-16〜）。ID は PM / AR / AI / LB の接頭辞＋番号、凡例は成果物一覧。ERP トップのカードは `段階` で区画分けされるため、**無いとトップに出ない**。`成果物` 行は手で書かず、成果物一覧の材料列を直してから `python3 tools/erp/sync-deliverables.py` で書き出す（L0 の I が突き合わせる）
- 半角 `[...]` は全角 `【...】` に置換（HTML 変換でリンクが消えるため）
- **である調・体言止めで書く**（オーナー指示 2026-12-17）。ですます調は使わない。外部の原文を `>` で引くときは直前の行に `<!-- 引用 -->` を置く
- **文書と図は名称を省略せずに書く**（同）。文書は「[データの置き場所と管理](…) §1.0」の形で、「05 §1.0」「アーキ 05」「AR-05 の」「[05](…)」と書かない。図は「全体イメージ詳細（図 A-20）」の形で、ID を主語にしない。Q / N / D の ID には段落・行ごとの初出で要旨を添える。L0 の K（`tools/erp/check-style.py`）が止める
- **呼び名を文書と図で揃える**: データ HUB / サービス HUB / ハブサービス（MDM）。段階は必ず種類を付ける（配信方式の段階・PoC 段階 / 検証段階 / 本番段階・データ管理の段階・生成の段階 G1〜G3）。業務アプリの群はブループリント原本の 4 群（ERP / 会計 / HCM / 勤怠・経費・明細。群の分け方は仮で Q-39）。呼び名の違いを説明する注記で済ませない

### 5.2 `論点` モード

1. `open-questions.md` を読む
2. 決まったものを §1 から §2「決定済み」へ移す。**消さない**。決定日・決定者・理由を書く
3. 新しい未決を §1 へ追加する
   - 問いは**疑問形**で書く（「〜の検討」は何も決まらない）
   - 「これが決まらないと何が止まるか」を書く
   - **決める人と期限を空欄にしない**（L0 の警告対象）
4. §3 の集計表と期限別内訳を更新する
5. 他ドキュメントから `Q-NN` で参照されている場合、ID を変えない

### 5.3 `要件` モード

1. `requirements-deliverables.md` で対象の成果物 ID（A-1〜F-4）を特定する
2. 読み手（社内合意 / 投資判断 / 開発指示）を確認し、粒度を合わせる
3. 章を書く。**対象だけでなく対象外を書く**
4. 根拠が未決事項に依存する場合、本文に `Q-NN` を明示する
5. `requirements-deliverables.md` の進捗を更新する

### 5.4 `設計` モード

1. 依存する未決（Q-01〜Q-05 等）が決まっているか確認する
2. **決まっていなければ、仮置きであることを本文に明記して書く**（止めない）
3. 選択肢を比較表で示し、採った案と**捨てた案の理由**を残す
4. 確かめていない前提は確認事項一覧の当該文書の節に列挙する

### 5.5 `基礎` モード

ERP 基礎知識のトピックを 1 件書く。固定の 6 章構成（未確認事項は確認事項一覧へ）:

```
1. ひとことで
2. 業務の視点
3. エンジニアの視点
4. データドリブンな ERP を作る立場からの論点
5. 用語（業務用語 ↔ 技術用語の対応）
6. 出典
```

出力先は **`docs/erp/basics/NN-{slug}.md`**。ファイル名の `NN-` が学習順になる
（シリーズ一覧はファイル名順に並ぶ）。生成器が `docs/erp/index.html` にシリーズカードを出す。

**リンクは半角 `[text](url)` で書くこと。** 全角 `【text】(url)` はリンクにならない
（実測 2026-12-08: 23 箇所で誤って全角にしてリンクが死んでいた）。
全角への置換ルールは**リンク文の中に出てくる括弧**に対するもので、リンク構文自体ではない。

**§4 を省略しないこと。** 一般的な ERP 入門と本案件を繋ぐ章で、ここが本 Skill の目的に直結する。
トピックの順序は `open-questions.md` の期限から逆算する（一般的な入門順ではない）。

### 5.6 `図` モード

1. `diagram-inventory.md` で対象の図 ID（Y / T / H / N / E / O / M）を特定する
2. 無ければ 5W2H のどこに属するかを決めて追加する
3. 図を実装し、載せる文書に埋め込む
4. `diagram-inventory.md` の状態を ✅ にし、§3 の集計を更新する

**依存する未決（Q-NN）が決まっていない図は、枠だけ描いて「仮」と明記してよい。**
描こうとすると何が決まっていないかが露出するので、議論の道具として先に出すほうが早い。

#### 文字で図を描かない

**囲み罫線や矢印で作る「文字の図」は使わない**（オーナー指示 2026-12-08）。視認性が低く、
折り返しで崩れ、検索もできない。関係・流れ・比較は **SVG** で描く。
コードブロックを使ってよいのは**ディレクトリ構成と式・コマンド**だけ。

#### リンクは必ずクリックできる形にする

`[表示文字](URL)` で書く。**コードスパン内の URL・裸の URL・全角 `【…】(URL)` は
クリックできない**（全角はそもそもリンクにならない）。L0 の検査 H が警告する。

#### 図の書き方（守らないと表示されない）

| # | 決まり | 理由 |
|---|---|---|
| 1 | `<svg viewBox="...">` を**行頭から**書く | 生成器の素通し判定が行頭一致 |
| 2 | `role="img"` と `aria-label` を付ける | 読み上げ・検索 |
| 3 | `style="width:100%;height:auto;max-width:NNNpx"` | 横はみ出し防止 |
| 4 | 色は `var(--text)` `var(--muted)` `var(--border)` `var(--bg2)` `var(--bg3)` `var(--accent)` | **ダーク/ライト両対応**。固定色だと片方で読めなくなる |
| 5 | 強調だけ固定色可（締切の赤・未決の橙） | — |
| 6 | 外部 CDN を読み込まない | 配信先で読めない |

素通しされるのは `<svg` `<figure` `<style` `<script` の 4 種（`generate-erp-html.sh`）。
**コード表記として文中に `<svg` と書く場合は行頭に置かないこと**（図として解釈される）。

> 生成器は 2026-12-07 まで SVG をエスケープしていた（`&lt;svg` になっていた）。
> **図を追加したら必ず生成後の HTML で `grep -c '<svg'` を確認する。**

### 5.6 `棚卸し` モード

ファイルを作らず、次を突き合わせて報告する。

| 見るもの | 突き合わせ先 |
|---|---|
| `open-questions.md` の未決件数・期限超過 | 今日の日付 |
| `requirements-deliverables.md` の ◎ 18 件 | `docs/erp/` の実ファイル |
| 直近の task-log | 完了報告に未検証事項があるか |

**期限を過ぎた未決は件数ではなく ID で挙げる。**

---

## 6. Phase 3-5: レビュー

### 6.1 L0 機械レビュー

```bash
bash .claude/hooks/review-erp-docs.sh docs/erp
```

| 項目 | 内容 | 致命 |
|---|---|---|
| A | 確認事項一覧に文書ごとの節があるか / 本体に未検証の章を作っていないか / メタ表の「履歴・確認事項」行 | ★ |
| B | 相対リンク切れ | ★ |
| C | 冒頭メタ表 | |
| D | 未決台帳の「決める人」「期限」の空欄 | |
| E | `docs/index.html` の ERP カードが 1 件 | ★ |
| F | 状態記号が定義内か | |
| G | SVG に aria-label と max-width があるか | |
| H | リンクの書き方 | |
| I | 成果物タグと成果物一覧の突き合わせ | ★ |
| J | 未決事項台帳 §5.2 の索引が最新か（`tools/erp/build-ledger-index.py`） | ★ |
| K | である調か・文書と図を番号や ID だけで指していないか（`tools/erp/check-style.py`） | ★ |

致命 1 件でも fail。**警告は潰してから進むのが望ましいが、理由を書けば通してよい。**

### 6.2 L1 セルフ構造ゲート

秘書（author）が自己チェックする。

- モード別の必須構成（§5）を満たしているか
- メタ表の「作成日」が今日か
- 未決に依存する記述に `Q-NN` が付いているか
- 数値を書いた箇所に出典または実測の別が書かれているか

### 6.3 L2 独立 LLM レビュー

**fresh な `general-purpose` agent** に `references/review-prompt.md` で 6 軸採点させる。
執筆者自身に評価させない（authoring bias が出る）。

判定は共通ルールに従う（`@.claude/rules/review-pattern.md`）:
致命軸が 0.5 未満、または確認事項一覧に対象文書の節が無い → composite 強制 0.00 / fail。
それ以外は等重み平均で 0.85 以上が pass。

リトライは各層 1 回まで。L2 が 2 回目も fail なら auto-merge を中止する。

---

## 7. Phase 6: HTML 生成とカード保全

```bash
bash .claude/hooks/generate-erp-html.sh
```

生成後、**必ず** `docs/index.html` のカードを数える。

```bash
grep -c 'href="\./erp/index\.html" class="card"' docs/index.html   # 1 であること
```

### ⚠️ カード定義は 2 箇所にある

`docs/index.html` を書き換えるスクリプトは 4 本ある。うち `generate-dashboard.sh` は
**index.html を全再生成する**ため、そちらにもカード定義が要る。

| スクリプト | ERP カードの扱い |
|---|---|
| `generate-erp-html.sh` | 挿入する |
| `generate-dashboard.sh` | **全再生成。定義を持っている** |
| `generate-daily-digest-html.sh` | `./daily-digest/` のみ触る |
| `generate-insights-html.py` | `./insights/index.html` のみ触る |

**カードの文言を変えるときは前 2 本を両方直す。** 片方だけだと、次の
`/company-dashboard` 実行で消える（2026-08-16 に知見解析カードで発生、6 日間検知できず）。

---

## 7.5 Phase 6.5: 視覚確認

```bash
bash .claude/hooks/capture-visual.sh docs/erp .visual-check
```

Playwright（1.62.0 固定）で **6 ページ × 3 表示**を撮影し、
**レンダリングしないと分からない崩れ**を検査する。

| 出力 | 用途 |
|---|---|
| `{slug}__{view}__fold.png` | ファーストビュー。配色・字送り・見出しの確認 |
| `{slug}__{view}__full.png` | 全面。通し確認 |
| `{slug}__{view}__table.png` | **一番行数の多い表**。罫線・バッジの細部 |
| `{slug}__{view}__figN.png` | **各図**。潰れ・はみ出し |
| `report.json` | 検出結果 |

表示は `desktop-light` / `desktop-dark` / `mobile-light` の 3 種。

### 機械検査する項目（致命）

| 項目 | なぜ機械で見るか |
|---|---|
| 図の描画サイズが 0 | エスケープ・viewBox 欠落。**HTML の文字列検査では気づけない** |
| ページの横スクロール | 表や図のはみ出し |
| 表が画面外へ出ている | `.table-wrap` が無い |
| 前景色と背景色が同一 | 片方のテーマで文字が読めない |

### ⚠️ 日本語フォントが無いと検証にならない

**フォント 0 件の環境で撮ると、日本語が全て豆腐（□）になる。**
ラテン文字だけは出るので「撮れている」と誤認しやすい（実測 2026-12-07）。

スクリプトが起動時に `fc-list :lang=ja` を数え、0 件なら対処手順を出して止める。
WSL なら `~/.config/fontconfig/fonts.conf` で `/mnt/c/Windows/Fonts` を参照させれば
sudo なしで解決する。

### 撮っただけで終わらせないこと

**PNG を Read して実際に見ること。** 機械検査が拾うのは「潰れ」「はみ出し」「同色」までで、
**詰まって見える・強弱が無い・読む順が分からない**といった判断はできない。
最低でも `__fold` と `__table` と `__figN` を 1 枚ずつ見る。

出力先 `.visual-check/` は `.gitignore` 済み。**スクリーンショットはコミットしない。**

---

## 8. Phase 7-8: PR と報告

```bash
gh pr create --title "docs: {概要} [{org-slug}]" --body "..."
gh pr merge {N} --auto --squash --delete-branch
```

PR 本文に書くこと: 変更サマリー / L0・L1・L2 の結果 / **未検証事項の件数** / 関連 Q-NN。

task-log を `status: completed` に更新してから `evaluate_session` を実行する。
**`## reward` 見出しを自分で書かないこと**（`@.claude/rules/task-log.md`）。

最終報告には次を必ず含める。

```
✅ /company-erp {モード} 完了

成果物: docs/erp/{file}.md
L0: pass（警告 N 件） / L1: pass / L2: {composite}
未検証事項: N 件
未決への依存: Q-NN, Q-NN
公開: https://sas-sasao.github.io/cc-sier-organization/erp/
```

**「未検証事項: 0 件」と書く場合は、なぜ無いと言えるかを添える。**

---

## 9. 関連

- @.claude/hooks/review-erp-docs.sh — L0 本体
- @.claude/hooks/generate-erp-html.sh — HTML 生成
- @.claude/hooks/capture-visual.sh — 視覚確認（Playwright）
- @.claude/rules/review-pattern.md — L0/L1/L2 の共通設計
- @.claude/rules/artifact-placement.md — `docs/erp/` 配置の根拠
- @.claude/rules/web-content-fetch.md — 原文は curl
- @.claude/rules/task-log.md — reward の扱い
- @.claude/rules/git-workflow.md — ブランチ・PR
