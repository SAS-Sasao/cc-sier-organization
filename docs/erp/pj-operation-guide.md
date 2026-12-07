# PJ 運営ガイド（AI 駆動開発前提）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 運営ガイド（v0.1 素案） |
| 対象 | GrowthNow 開発、および今後の AI 駆動開発案件 |
| 前提 | Claude Code × GitHub（`gh` コマンド操作） / AWS または Vercel |
| 関連 | [システムインプリメント設計](system-implementation-design.md) / [未決事項台帳](open-questions.md) |

---

## 0. このガイドの立ち位置

**案件が決まっていない段階のガイドです。** 特定案件の運営手順ではなく、**案件が来たときにそのまま持ち込める運営の型**を定めます。

従来の PJ 運営ガイドと決定的に違うのは、**作業者の多くが AI になる**ことです。そこから次の 3 つが変わります。

1. **役割分担の記述先が変わる** — 人の職務記述書ではなく、Subagent 定義と Skill が実体になる
2. **「完了」の扱いが変わる** — AI の「できました」は主張であって事実ではない（§6）
3. **ドキュメントが実行対象になる** — ルールを書けば AI の挙動が変わる。読まれない規約は存在しないのと同じ

---

### 文書の立ち位置

<svg viewBox="0 0 920 600" role="img" aria-label="ERP ドキュメント体系図：ブループリントからプログラム計画、3 つの基準文書と未決事項台帳を経て、要件定義書と概要設計書に至る流れ" style="width:100%;height:auto;max-width:920px;display:block;margin:24px auto;font-family:system-ui,sans-serif">
  <defs>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/>
    </marker>
  </defs>

  <!-- 段ラベル -->
  <g font-size="12" fill="var(--muted)" text-anchor="end">
    <text x="92" y="48">入力</text>
    <text x="92" y="148">計画</text>
    <text x="92" y="268">基準</text>
    <text x="92" y="400">状態</text>
    <text x="92" y="520">成果</text>
  </g>
  <line x1="104" y1="20" x2="104" y2="575" stroke="var(--border)" stroke-dasharray="3 4"/>

  <!-- 入力 -->
  <rect x="300" y="20" width="320" height="52" rx="10" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="460" y="42" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">GrowthNow ブループリント</text>
  <text x="460" y="60" text-anchor="middle" font-size="11" fill="var(--muted)">画像 PDF・テキスト層なし / 目視で書き起こし</text>
  <line x1="460" y1="72" x2="460" y2="112" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 計画 -->
  <rect x="300" y="116" width="320" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="460" y="138" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">プログラム計画</text>
  <text x="460" y="156" text-anchor="middle" font-size="11" fill="var(--muted)">読解・外部 IF・論点・スケジュール</text>
  <line x1="460" y1="168" x2="460" y2="196" stroke="var(--muted)"/>
  <line x1="200" y1="196" x2="720" y2="196" stroke="var(--muted)"/>
  <line x1="200" y1="196" x2="200" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="460" y1="196" x2="460" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="720" y1="196" x2="720" y2="222" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 基準 3 本 -->
  <g>
    <rect x="120" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="200" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">PJ 運営ガイド</text>
    <text x="200" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">どう進めるか</text>
    <text x="200" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">体制・ゲート・完了判定</text>
  </g>
  <g>
    <rect x="380" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="460" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">インプリメント設計</text>
    <text x="460" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">どう作るか</text>
    <text x="460" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">仕組み 28 項目・標準化</text>
  </g>
  <g>
    <rect x="640" y="226" width="160" height="86" rx="10" fill="var(--bg2)" stroke="var(--border)"/>
    <text x="720" y="250" text-anchor="middle" font-size="13" font-weight="600" fill="var(--text)">成果物一覧</text>
    <text x="720" y="272" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">何を出すか</text>
    <text x="720" y="294" text-anchor="middle" font-size="10.5" fill="var(--muted)">33 件 / 1 月必須 18</text>
  </g>

  <line x1="200" y1="312" x2="200" y2="340" stroke="var(--muted)"/>
  <line x1="460" y1="312" x2="460" y2="340" stroke="var(--muted)"/>
  <line x1="720" y1="312" x2="720" y2="340" stroke="var(--muted)"/>
  <line x1="200" y1="340" x2="720" y2="340" stroke="var(--muted)"/>
  <line x1="460" y1="340" x2="460" y2="364" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 未決事項台帳 -->
  <rect x="300" y="368" width="320" height="58" rx="10" fill="var(--bg3)" stroke="#f59e0b" stroke-width="2"/>
  <text x="460" y="391" text-anchor="middle" font-size="14" font-weight="600" fill="var(--text)">未決事項台帳</text>
  <text x="460" y="410" text-anchor="middle" font-size="11.5" fill="var(--muted)">何が決まっていないか — 未決 28 / 決定 6</text>
  <text x="460" y="443" text-anchor="middle" font-size="10.5" fill="var(--muted)">載っていない未決は「決まった」ものとして扱われる</text>
  <line x1="460" y1="455" x2="460" y2="478" stroke="var(--muted)"/>
  <line x1="280" y1="478" x2="640" y2="478" stroke="var(--muted)"/>
  <line x1="280" y1="478" x2="280" y2="500" stroke="var(--muted)" marker-end="url(#ah)"/>
  <line x1="640" y1="478" x2="640" y2="500" stroke="var(--muted)" marker-end="url(#ah)"/>

  <!-- 成果 -->
  <rect x="170" y="504" width="220" height="56" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="280" y="527" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--text)">要件定義書 v1.0</text>
  <text x="280" y="546" text-anchor="middle" font-size="11" fill="var(--muted)">合意・投資判断・開発指示</text>
  <rect x="530" y="504" width="220" height="56" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="640" y="527" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--text)">概要設計書 v1.0</text>
  <text x="640" y="546" text-anchor="middle" font-size="11" fill="var(--muted)">方式・データモデル</text>

  <rect x="790" y="504" width="120" height="56" rx="10" fill="none" stroke="#ef4444" stroke-dasharray="4 3"/>
  <text x="850" y="528" text-anchor="middle" font-size="12" font-weight="700" fill="#ef4444">2027-01-31</text>
  <text x="850" y="546" text-anchor="middle" font-size="10.5" fill="var(--muted)">締切</text>
</svg>

**3 本の基準文書は「どう進めるか / どう作るか / 何を出すか」で割れています。**
本書は左の「どう進めるか」にあたります。必要な図の一覧は[図の棚卸し](diagram-inventory.md)を参照してください。

---

## 1. 体制と役割

### 1.1 人と AI の分担

| 区分 | 担当 | 具体 |
|---|---|---|
| **決める** | 人 | 範囲、優先順位、トレードオフ、投資判断、顧客合意 |
| **確かめる** | 人 + 仕組み | 証拠の確認、受入判定、統制系変更のレビュー |
| **作る** | AI | 調査、設計案、実装、文書、図、テスト |
| **回す** | 仕組み | CI、レビュー、公開、記録 |

> **人の仕事は減りますが、難しくなります。** 「どこまでを AI に任せ、どこで引き取るか」の設計が主業務になるため、**判断の質がそのまま成果物の質**になります。

### 1.2 ロール定義の置き場所

| ロール記述 | 置き場所 | 版管理 |
|---|---|---|
| AI の役割 | Subagent 定義（`.claude/agents/*.md`） | Git |
| 工程の手順 | Skill（`SKILL.md`） | Git |
| 守らせたい制約 | `CLAUDE.md` / `rules/` | Git |
| 人の役割 | 本ガイド §1.1 + 体制図 | Git（MD 原本） |

**人の体制図と AI の体制定義を別管理にしないこと。** 片方だけ更新されると、誰も気づかないまま分担がズレます。

---

## 2. 進め方

### 2.1 フェーズとゲート

| # | フェーズ | 主な成果物 | 抜けるための条件（ゲート） |
|---|---|---|---|
| 0 | 立ち上げ | リポジトリ初期構成、ルール、体制 | 標準資産が配置され、AI が規約どおりに動くことを 1 件で確認 |
| 1 | 要件定義 | 要件定義書、外部 IF 一覧、未決台帳 | **スコープの対象外が書かれている** |
| 2 | 概要設計 | アーキ方針、データモデル、方式 | 未検証事項が列挙されている |
| 3 | 詳細設計 | 詳細設計書、IF 定義 | 受入条件が書けている |
| 4 | 実装 | コード、テスト | CI 緑 + 受入条件の証拠 |
| 5 | リリース | デプロイ、手順 | ロールバック手順が実在する |
| 6 | 運用 | 監視、ポストモーテム | — |

> **ゲート条件を「できていること」ではなく「書かれていること」で定義しています。** 曖昧な完了宣言を止めるためです（§6）。

### 2.2 スコープの扱い

**対象を書くだけでは足りず、対象外を明記します。** 本件のように案件が未確定で製品構想が大きい場合、境界を書かないと要件は際限なく広がります。

---

## 3. 意思決定と未決管理

### 3.1 未決事項は隠さず台帳にする

未決事項は [未決事項台帳](open-questions.md) に一元管理し、**HTML で公開**します。

| 列 | 意味 |
|---|---|
| ID | 追跡用 |
| 問い | **疑問形で書く**（「〜の検討」ではなく「〜をどうするか」） |
| なぜ要るか | これが決まらないと何が止まるか |
| 決める人 | 空欄にしない |
| 期限 | 空欄にしない |
| 状態 | 未決 / 決定 / 保留（理由つき） |

### 3.2 決まったことは決定記録に残す

決定は台帳から消さず、**決定日・決定者・理由**とともに残します。理由が無いと同じ議論を繰り返すためです。

### 3.3 未決のまま次工程へ進んでよい

**未決がはみ出すことは許容します。** ただし次の 2 つを満たすこと。

1. 台帳に載っていること
2. その未決が**どの成果物の前提になっているか**が分かること

載っていない未決は、「決まった」ものとして扱われます。

---

## 4. ドキュメント運用

### 4.1 原本は Markdown、Git 管理

| 形式 | 役割 |
|---|---|
| **Markdown** | **原本**。Git で差分管理 |
| HTML | 読む用。MD から自動生成。GitHub Pages |
| MS365 | 承認・社外提示用。MD から書き出す |

**手で二重管理しないこと。** MS365 側を直接編集すると原本が 2 つになり、必ず食い違います。

### 4.2 使い分け

| 文書 | 形式 | 理由 |
|---|---|---|
| 技術文書・標準・台帳 | HTML | 更新が頻繁。差分が要る |
| 要件定義書 | MD 原本 → Word | 承認が要る |
| 企画・投資判断資料 | MD 原本 → PowerPoint | 社内提示 |
| 一覧・集計 | MD/YAML 原本 → Excel | 既に `/company-sheet` がある |

> **Word / PowerPoint の生成は未整備です。** 現状 Office 系は Excel（xlsx）のみで、実績も 1 本です。**Q-10 / Q-11 として台帳に載せました。**

### 4.3 文書の鮮度

**更新されない文書は害になります。** 「いつ時点の情報か」を全文書の冒頭に置き、古いものは古いと分かるようにします。

---

## 5. GitHub 運用

### 5.1 原則

- 操作は **`gh` コマンド**で行う（画面操作は再現性が無く、AI も実行できない）
- ファイル生成を伴う作業は**ブランチ + PR**
- ブランチ名・コミットメッセージは規約に従う（AI が守れる形で書く）
- Issue / Projects でタスクを可視化する

### 5.2 PR に必ず書くこと

| 項目 | 理由 |
|---|---|
| 何を変えたか | — |
| **何を確認していないか** | §6 |
| レビュー結果（機械 / 構造 / 内容） | 判断の根拠 |
| 関連 Issue | 追跡 |

### 5.3 自動マージの条件

レビューを通さずに自動マージしないこと。**ただし「レビュー通過 = 実用可」ではありません**（§6）。

---

## 6. レビューと完了判定

### 6.1 完了は主張ではなく証拠で判定する

> AI の「終わりました」は事実ではなく、ただの主張である。

**実測（2026-08-16）**: 本リポジトリの `status: completed` のタスク記録 **237 件のうち、未検証事項を書いていたのは 18 件（7.6%）**。**92.4% が、確認していないことを書かないまま「完了」と記録していました。**

対策として、完了報告に次を必須とします。

| 必須項目 | 内容 |
|---|---|
| 証拠 | テスト結果、実行ログ、生成物のパス |
| **未検証事項** | 確認していないことを**独立した項目として**書く |
| 既知の制約 | 動くが使えない条件 |

**「未検証事項: なし」と書く場合は、なぜ無いと言えるかを書くこと。**

### 6.2 不確実さを分量で埋めない

自信のない箇所ほど説明が長くなる傾向があります。**丁寧な説明は検証の証ではありません。** 確認していないことは、説明を足すのではなく一行で申告します。

### 6.3 人が見るべき変更

**全部を人が見るのは不可能で、全部を AI に任せるのも危険です。** 線引きを定義します。

| 必ず人が見る | 理由 |
|---|---|
| ルール・規約・エージェント定義の変更 | **AI の挙動そのものが変わる** |
| 権限・認証・秘密情報に関わる変更 | 取り返しがつかない |
| データモデル・マイグレーション | 後から戻せない |
| 外部に出る変更（公開・送信・課金） | 影響が外部に及ぶ |

> **実測（2026-08-09）**: 統制系（hooks / rules / CLAUDE.md / skills）を含む PR が 60 件中 10 件（16.7%）あり、**そのすべてが機械レビューも人間レビューも通っていませんでした**。AI が自分を縛るルールを自分で書き換えている状態です。

---

## 7. 進捗の可視化

| 単位 | 方法 | 頻度 |
|---|---|---|
| 日 | 作業記録（タスクログ） | 都度 |
| 週 | 進捗・決定事項・未決の更新を HTML 配信 | 週次 |
| フェーズ | ゲート判定 | フェーズ末 |

**週次配信には「今週決まったこと」と「今週も決まらなかったこと」を両方載せること。** 後者が溜まっているときほど、進んでいるように見えて止まっています。

---

## 8. コスト管理

| 対象 | 考え方 |
|---|---|
| AI 実行コスト | 並列実行は便利だが消費が大きい。既定は単体、並列は明示指定時 |
| クラウド | AWS / Vercel の選択基準は[インプリメント設計](system-implementation-design.md) §6 |
| 人のコスト | **レビュー待ちが最大のコスト**。判断の期限を台帳に入れる |

---

## 9. 標準化資産の管理

AI 駆動開発では、Skill・Subagent・ルール・Memory 自体が**成果物であり資産**です。

| 資産 | 管理 |
|---|---|
| Skill / Subagent | Git。真ソースとランタイムの同期を定期確認 |
| ルール | Git。変更は人のレビュー必須（§6.3） |
| Memory | 事実のみ。古くなったら消す |
| Plugin | 版を付けて配布 |

> **実測（2026-12-07）**: 本リポジトリは真ソース（`plugins/`）とランタイム（`.claude/skills/`）が **3 件ずれて**います。**「同期する」と規約に書いてあるのに守られていません。** 手動コピーに頼る設計自体を見直す必要があります（Q-07）。

詳細は[システムインプリメント設計](system-implementation-design.md)。

---

## 10. このガイドで確認していないこと

1. **社内の既存 PJ 運営ルール・標準を確認していない**。本ガイドと衝突する可能性がある
2. 実際の**体制（人員・役割・決裁者）を聞いていない**。§1 は一般論に留まる
3. MS365 の運用環境（SharePoint / Teams / 承認フロー）を**確認していない**
4. §6.1・§6.3 の実測値は**本リポジトリのもの**で、GrowthNow 開発には別途計測が要る
5. 工数・コストの実績値を**持っていない**。§8 は方針のみ
6. 本ガイドは**運用して検証していない**。v0.1 素案

---

## 関連

- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [要件定義で必要な成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
