# 06 AI 駆動開発の将来像 — 業務とデータの知識から、データモデルとアプリ構成を作る

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 将来像（素案。**決まったものではありません**）。実装は [インプリメント設計 02](../implementation/02-knowledge-generation.md) |
| 対象 | Claude Code に業務・メタデータ・データモデルの知識を渡し、案件に合ったデータモデルとアプリ構成を作らせる仕組み。GitHub での作業とソース管理を含むブループリント |
| 前提 | [05 データ管理の将来像](05-data-future.md)（意味の正本を GitHub に置く）、[04 データアーキテクチャ](04-data.md)（63 エンティティの仕分け） |
| 関連 | [システムインプリメント設計](../system-implementation-design.md)（サブ [02](../implementation/02-knowledge-generation.md) / [03 GitHub](../implementation/03-github.md) / [04 クラウド](../implementation/04-cloud.md)） / [未決事項台帳](../open-questions.md) |

> **05 との違い**: 05 は「用語・定義・判定理由を、誰がどこで管理するか」の話です。本書は、**その同じ知識を AI 駆動開発の入力として使う**話です。管理の仕組み（05）と使う仕組み（本書）は同じ GitHub のリポジトリに載ります。

---

## 0. 先に結論

1. **05 で整理した「意味の正本」は、そのまま Claude Code の入力になります。** 業務用語・エンティティ台帳・判定ルール・決定と未決を Claude Code が読み、案件ごとにデータモデル案とアプリ構成案を作ります（§2）
2. **知識は GitHub に置き、生成物は Pull Request の差分として出します。** 決めるのは人です。承認された差分だけが main に入り、次の案件の入力になります（還流。§4）
3. **品質は知識の形と機械検査で守ります。** 04 の判定基準（2 つ以上のアプリが、業務の処理中に同じ値を使うか）などを検査 V1〜V8 にして、PR ごとに Actions で走らせます。LLM の判断だけには頼りません（[インプリメント設計 02](../implementation/02-knowledge-generation.md) §5）
4. **最初の検証は GrowthNow 自身で行います。** 知識から 04 の仕分けを作り直させ、手で書いた 04 と突き合わせます（再現テスト。[インプリメント設計 02](../implementation/02-knowledge-generation.md) §8）。差が出たところが、知識に書けていないことです
5. **本書の段階は G1〜G3 と呼び、05 の段階 1〜3 と区別します**（§6 に対応表）。**G1・G2 は GitHub と Claude Code だけで始められます。** AWS（Glue Data Catalog）を使うのは G3（= 05 の段階 2 以降）で、05 の段階 2 の前提であるクラウドの選定（Q-20）を待ちます
6. **決めることは 5 つです**（N10〜N14。§9）。前提として 05 の N7（定義の原本を GitHub に置くか）が要ります

---

## 1. 何をしたいか

### 1.1 いまの作り方と、目指す作り方

| | いま（2026-12-15） | 目指す形 |
|---|---|---|
| 入力 | 人の頭の中と、既存の文書（00〜05） | **knowledge/ の構造化された知識** + 案件の入力（Issue） |
| データモデル | 人と Claude Code が対話で書く（04 の 63 行） | Claude Code が台帳の差分として**提案**する |
| 判定の根拠 | 文書の本文に書く | 台帳の項目（使うアプリ・処理中か）に書き、**検査が読む** |
| 確かめ方 | L2 の独立レビュー（04 は 1 回目 0.84 で不合格） | 機械検査 V1〜V8 + L2 + 人の承認 |
| 次の案件 | 文書を読み直す | **承認済みの知識をそのまま読む** |

04 の初版は、独立レビューで**判定基準と仕分けの食い違い**を指摘されました。2 つ以上のアプリが関わるのに理由なく個別にしたものが 7 件ありました（いまは [04](04-data.md) §3.2 に理由の表があります）。全行を基準に当てる確認は、人が書くと漏れます。目指す形では、これを検査 V3 の (b)（個別なのに複数のアプリが処理中に使う行には理由を必須にする）にします。

### 1.2 AI に任せること・任せないこと

| 任せる（提案まで） | 任せない（人が決める） |
|---|---|
| 業務とエンティティの対応づけの候補 | 区分（ゴールデン／個別）の**確定**（データスチュワード） |
| 区分の判定案と、その根拠（使うアプリ・処理中か） | 未決事項（Q-NN）の決定（台帳の「決める人」） |
| ER 図・DDL の案 | main へのマージ |
| アプリ構成案（どのスキーマに置くか・イベント・API） | 顧客の業務データ（値）を読ませるか — **読ませない**（§3.3） |
| ADR の下書き（採った案・捨てた案） | 知識の削除 |
| 検査結果の要約、未検証事項の列挙 | |

---

## 2. ブループリント（全体図）

<!-- diagram:a-10 -->

<svg viewBox="0 0 1260 656" role="img" aria-label="AI 駆動開発のブループリント。縦に観点（人・AI＝Claude Code・ソリューション＝GitHub と AWS）、横に段階（1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流）を取った表。PM が Issue に書き、Skill が Issue と knowledge/ を読み、Subagent がデータモデル案と構成案を作り PR を出す。Actions が検査 V1〜V8 と L2 を走らせ、人が結果を読んで承認するか差し戻す。差し戻しは AI が直して同じ PR に push する。承認はルールセットと CODEOWNERS で必須にし、main にマージされた差分が knowledge/ に還流して次の案件で読まれる。AWS（Glue Data Catalog の検索、Aurora への DDL 適用とカタログ同期）は G3 から点線で示す。" style="width:100%;height:auto;min-width:min(100%,1033px);max-width:1260px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA100" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA102" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA10" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <rect x="14" y="80" width="1232" height="104" rx="3.12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <rect x="14" y="214" width="1232" height="124" rx="3.72" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <rect x="14" y="368" width="1232" height="240" rx="7.2" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <text x="20" y="24.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">知識は GitHub に置き、作るのは AI、決めるのは人。承認された差分だけが知識に戻る</text>
  <rect x="20" y="40" width="120" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="80" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">観点 ＼ 段階</text>
  <rect x="160" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="235" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">① 依頼する</text>
  <rect x="346" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="421" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">② 知識を読む</text>
  <rect x="532" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="607" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">③ 作る</text>
  <rect x="718" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="793" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">④ 確かめる</text>
  <rect x="904" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="979" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑤ 決める</text>
  <rect x="1090" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1165" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑥ 反映・還流</text>
  <rect x="20" y="90" width="120" height="84" rx="8.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><text x="80" y="128.2" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">人</text><text x="80" y="144.5" text-anchor="middle" font-size="11.2" fill="var(--muted)">決める・承認する</text>
  <rect x="20" y="224" width="120" height="104" rx="10.4" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="2"/><text x="80" y="264.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AI</text><text x="80" y="280.3" text-anchor="middle" font-size="11.2" fill="var(--muted)">Claude Code</text><text x="80" y="296.6" text-anchor="middle" font-size="11.2" fill="var(--muted)">読む・作る・確かめる</text>
  <rect x="20" y="378" width="120" height="220" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="2"/><text x="80" y="398.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ソリューション</text><text x="80" y="414.3" text-anchor="middle" font-size="11.2" fill="var(--muted)">置く・つなぐ・守る</text>
  <rect x="30" y="404" width="100" height="52" rx="5.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><text x="80" y="426.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">GitHub</text><text x="80" y="441.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">いま使える</text>
  <rect x="30" y="516" width="100" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="80" y="538.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">AWS</text><text x="80" y="553.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">G3（点線）</text>
  <rect x="160" y="90" width="150" height="84" rx="8.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><text x="235" y="121.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">PM</text><text x="235" y="136.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">案件・要求を</text><text x="235" y="150.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue に書く</text>
  <rect x="346" y="90" width="150" height="84" rx="8.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><text x="421" y="121.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">業務の担当</text><text x="421" y="136.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">用語・業務フローを</text><text x="421" y="150.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">knowledge/ に PR で直す</text>
  <rect x="718" y="90" width="150" height="84" rx="8.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><text x="793" y="121.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">レビュー</text><text x="793" y="136.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">差分と検査結果、</text><text x="793" y="150.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">未検証事項を読む</text>
  <rect x="904" y="90" width="150" height="84" rx="8.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><text x="979" y="121.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">承認</text><text x="979" y="136.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">データ: スチュワード</text><text x="979" y="150.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">構成: アーキ担当</text>
  <rect x="1090" y="90" width="150" height="84" rx="8.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><text x="1165" y="121.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">次の案件</text><text x="1165" y="136.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">還流した知識から</text><text x="1165" y="150.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">始める</text>
  <rect x="196" y="224" width="114" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="253" y="257.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Skill model-gen</text><text x="253" y="272.5" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue を読み</text><text x="253" y="287.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブランチを切る</text><text x="253" y="302.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">（gh コマンド）</text>
  <rect x="346" y="224" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="421" y="265.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Skill が読む範囲を決める</text><text x="421" y="280.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CLAUDE.md・ルール</text><text x="421" y="294.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">読んだ一覧を記録</text>
  <rect x="532" y="224" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="607" y="252.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Subagent が作る</text><text x="607" y="266.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">data-architect:</text><text x="607" y="279.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">台帳差分・ER・DDL</text><text x="607" y="293.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">system-architect:</text><text x="607" y="306.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">構成・ADR</text>
  <rect x="718" y="224" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="793" y="257.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Hooks・検査</text><text x="793" y="272.5" text-anchor="middle" font-size="10.2" fill="var(--muted)">V1〜V8 を手元で</text><text x="793" y="287.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">claude-code-action</text><text x="793" y="302.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">で L2 レビュー</text>
  <rect x="944" y="224" width="110" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="999" y="265.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">直す</text><text x="999" y="280.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">指摘を反映</text><text x="999" y="294.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">自動は 1 回まで</text>
  <rect x="1090" y="224" width="110" height="104" rx="10.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><text x="1145" y="257.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">記録</text><text x="1145" y="272.5" text-anchor="middle" font-size="10.2" fill="var(--muted)">task-log・Memory に</text><text x="1145" y="287.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">読んだ知識の版と</text><text x="1145" y="302.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">未検証事項</text>
  <rect x="160" y="378" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="235" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Issues・Projects</text><text x="235" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue テンプレート</text><text x="235" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">案件ボード</text>
  <rect x="346" y="378" width="120" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="406" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">knowledge/</text><text x="406" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">main が正本</text><text x="406" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">タグで知識の版</text>
  <rect x="532" y="378" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="607" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">ブランチ・PR</text><text x="607" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">proposals/{案件}/</text><text x="607" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">本文に前提・未検証</text>
  <rect x="718" y="378" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="793" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="793" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">validate（V1〜V8）</text><text x="793" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">review（L2）</text>
  <rect x="904" y="378" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="979" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">ルールセット</text><text x="979" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CODEOWNERS</text><text x="979" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">承認と検査合格が必須</text>
  <rect x="1090" y="378" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><text x="1165" y="412.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">main・Pages</text><text x="1165" y="427.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">知識の更新</text><text x="1165" y="441.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">台帳と ER を公開</text>
  <rect x="376" y="504" width="120" height="76" rx="7.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA10)"/><text x="436" y="531.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Glue Data Catalog</text><text x="436" y="546.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">検索 API で引く</text><text x="436" y="560.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">（東京は未確認）</text>
  <rect x="1120" y="504" width="120" height="76" rx="7.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA10)"/><text x="1180" y="531.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Aurora・Glue</text><text x="1180" y="546.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">DDL の適用</text><text x="1180" y="560.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">カタログ同期</text>
  <text x="182" y="202.6" text-anchor="start" font-size="10" fill="var(--muted)">起票</text>
  <text x="258" y="364.6" text-anchor="start" font-size="10" fill="var(--muted)">読む</text>
  <text x="411" y="364.6" text-anchor="start" font-size="10" fill="var(--muted)">読む</text>
  <text x="486" y="489.6" text-anchor="start" font-size="10" fill="var(--muted)">G3 で検索</text>
  <text x="587" y="364.6" text-anchor="start" font-size="10" fill="var(--muted)">PR を出す</text>
  <text x="773" y="364.6" text-anchor="start" font-size="10" fill="var(--muted)">L2</text>
  <text x="823" y="202.6" text-anchor="start" font-size="10" fill="var(--muted)">結果</text>
  <text x="1009" y="202.6" text-anchor="start" font-size="10" fill="var(--warn)">差し戻し</text>
  <text x="657" y="361.6" text-anchor="start" font-size="10" fill="var(--warn)">直して push</text>
  <text x="928" y="202.6" text-anchor="start" font-size="10" fill="var(--muted)">承認</text>
  <text x="1056" y="416.2" text-anchor="start" font-size="9" fill="var(--muted)">マージ</text>
  <text x="1185" y="489.6" text-anchor="start" font-size="10" fill="var(--muted)">反映</text>
  <text x="532" y="589.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--accent2)">還流: 承認された差分が knowledge/ に入り、次の案件の ② で読まれる</text>
  <text x="1194" y="202.6" text-anchor="start" font-size="10" fill="var(--muted)">次へ</text>
  <rect x="20" y="622" width="124" height="22" rx="2.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="82" y="636.6" text-anchor="middle" font-size="10" fill="var(--text)">人</text>
  <rect x="160" y="622" width="124" height="22" rx="2.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="222" y="636.6" text-anchor="middle" font-size="10" fill="var(--text)">AI（Claude Code）</text>
  <rect x="300" y="622" width="124" height="22" rx="2.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><text x="362" y="636.6" text-anchor="middle" font-size="10" fill="var(--text)">GitHub</text>
  <rect x="440" y="622" width="124" height="22" rx="2.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="502" y="636.6" text-anchor="middle" font-size="10" fill="var(--text)">AWS（G3）</text>
  <text x="590" y="636.6" text-anchor="start" font-size="10" fill="var(--muted)">実線 = 流れ　橙の点線 = 差し戻し　紫の太線 = 還流　青の点線 = G3（AWS を使う段階）</text>
  <path d="M178,174 L178,378" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M253,378 L253,328" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M310,276 L346,276" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M406,378 L406,328" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M481,504 L481,328" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA101)"/>
  <path d="M496,276 L532,276" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M582,328 L582,378" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M682,423 L718,423" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M768,378 L768,328" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M818,224 L818,174" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M868,132 L904,132" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1004,174 L1004,224" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA102)"/>
  <path d="M1024,328 L1024,347 L652,347 L652,378" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA102)"/>
  <path d="M924,174 L924,378" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1054,423 L1090,423" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1180,468 L1180,504" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA101)"/>
  <path d="M1105,468 L1105,596 L361,596 L361,468" fill="none" stroke="var(--accent2)" stroke-width="2.5" marker-end="url(#arA100)"/>
  <path d="M1220,378 L1220,174" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
</svg>

<!-- /diagram:a-10 -->

**縦が観点（人・AI・ソリューション）、横が段階（①〜⑥）です。** 1 つの段階で、誰が何をし、どのソリューションの上で起きるかを同じ列に並べました。

| 段階 | 人（決める・承認する） | AI＝Claude Code（読む・作る・確かめる） | ソリューション（置く・つなぐ・守る） |
|---|---|---|---|
| ① 依頼する | PM が案件・要求を Issue に書く | Skill `model-gen` が Issue を読み、`gh` でブランチを切る | **GitHub Issues・Projects**（Issue テンプレート・案件ボード） |
| ② 知識を読む | 業務の担当が用語・業務フローを PR で直す（ふだんの保守） | Skill が読む範囲を決め、**読んだファイルの一覧を記録する**。CLAUDE.md とルールも読む | **リポジトリの `knowledge/`**（main が正本、タグで版）。G3 で **AWS Glue Data Catalog** の検索 API |
| ③ 作る | — | Subagent `data-architect` が台帳差分・ER・DDL を作り、PR を出す。データモデルの承認後に `system-architect` が構成・ADR を別の PR で作る（§7.2） | **ブランチと Pull Request**（`proposals/{案件}/`、本文に前提・未検証事項） |
| ④ 確かめる | 差分・検査結果・未検証事項を読む | Hooks で検査を手元で走らせる（V1〜V3 は G1、V4〜V8 は G2 以降）。`claude-code-action` で L2 レビュー | **GitHub Actions**（`validate` = V1〜V8、`review` = L2） |
| ⑤ 決める | 承認（データはスチュワード、構成はアーキ担当）か差し戻し | 差し戻しを直して同じ PR に push（自動の直しは 1 回まで） | **ルールセット・CODEOWNERS**（承認と検査合格が無いと main に入らない） |
| ⑥ 反映・還流 | 次の案件は還流した知識から始める | task-log・Memory に、読んだ知識の版と未検証事項を残す | **main・GitHub Pages**（知識の更新・台帳と ER の公開）。G3 で **Amazon Aurora**（DDL 適用）と **Glue Data Catalog**（同期） |

**表と図は、すべての部品が揃ったとき（G2 以降）の姿です。** いまはどれも作っていません（§11）。それぞれの設定は、AI 側が [インプリメント設計 01](../implementation/01-claude-code.md)・[インプリメント設計 02](../implementation/02-knowledge-generation.md)、GitHub が [03](../implementation/03-github.md)、AWS が [04](../implementation/04-cloud.md) です。

図の原本は draw.io です（[a-10-blueprint.drawio](drawio/a-10-blueprint.drawio)）。draw.io で開いて直し、`tools/visual/gen-erp-diagrams.py` で SVG にして本文に差し込みます。

**ソリューションの下段（点線）の AWS は G3 です**（§6。05 の段階 2〜3 に当たる）。Claude Code から Glue を引くのは、Skill から検索 API を呼ぶ形を想定しています（05 §0 の 3）。MCP でつなぐ AWS Context は東京に提供されていません。Glue Data Catalog の業務文脈の機能が東京で使えるかは未確認で、Aurora のテーブルの中身の取り込みはプレビューです（[05](05-data-future.md) §6.1）。

---

## 3. Claude Code に渡す知識

### 3.1 知識の一覧

| # | 知識 | 中身 | いまある場所 | 目標の形（案） | 持ち主 |
|---|---|---|---|---|---|
| K1 | 業務 | 業務プロセス・業務用語 | [01 ビジネス](01-business.md)、[入門シリーズ](../basics/00-curriculum.md)の用語集 | `knowledge/business/*.yaml` | 業務の担当 |
| K2 | データの型 | 5 層 × 4 主題、ゴールデンの共通の型 | [04](04-data.md) §1・§2.2 | `knowledge/model/metamodel.yaml` | アーキ担当 |
| K3 | エンティティ台帳 | 63 行（区分・決める人・正本・履歴・範囲） | 04 §3.3 | `knowledge/model/entities/*.yaml`（1 件 1 ファイル） | データスチュワード |
| K4 | 判定ルール | ゴールデンの条件、命名、テナント | 04 §3.2・§1.3 | `knowledge/rules/*.yaml` + 検査（[インプリメント設計 02](../implementation/02-knowledge-generation.md) §5） | アーキ担当 |
| K5 | アーキ標準 | アプリ・スキーマ・イベント・API の決まり | [02 システム構成](02-system.md)、[03 インフラ](03-infrastructure.md) | `knowledge/arch/` | アーキ担当 |
| K6 | 決定と未決 | D-NN・Q-NN・ADR | [未決事項台帳](../open-questions.md) | `knowledge/decisions/` | PM |
| K7 | 案件の入力 | 対象業務・規模・既存システム・期限 | （無し） | Issue テンプレート | PM |
| K8 | 実物の形 | 動いている DB のスキーマ | （まだ無い） | マイグレーションのファイル。G3 で Glue Data Catalog | 開発 |

**K1〜K6 は、いまは Markdown の文章です。** Claude Code は文章も読めますが、検査（V1〜V8）が読めるのは項目に分かれた形だけです。そのため K3・K4 から YAML にします（G1）。

### 3.2 知識のつながり（メタモデル）

<!-- diagram:a-11 -->

<svg viewBox="0 0 1110 560" role="img" aria-label="Claude Code に渡す知識のメタモデルを ER 風に描いた図。業務の知識（案件、要求、業務プロセス、業務用語）、データの知識（分類、利用、エンティティ、属性、ビジネスルール、関連）、アーキの知識（アプリ）、判断の知識（決定・未決、ADR）の 13 個。要求は案件を指し、要求と業務プロセス、業務用語と業務プロセスは多対多。案件とアプリは多対多（導入する）。エンティティは分類を指し、属性はエンティティと業務用語を指す。利用はアプリとエンティティを結び、ゴールデンマスタかどうかの判定に使う。関連はエンティティどうしを結び、ビジネスルールはエンティティを制約する。決定・未決はアプリとルールを決め、エンティティは未決に依存することがある。ADR は決定を記録する。" style="width:100%;height:auto;min-width:min(100%,910px);max-width:1110px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">Claude Code に渡す知識のつながり。「利用」がゴールデンマスタの判定を、「関連」と「ルール」がデータモデルの骨格を決める</text>
  <path d="M250,98 L202,98" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="98.0" x2="250.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="98.0" x2="250.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="98.0" x2="250.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M420,98 L470,98" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="429.0" y1="98.0" x2="420.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="98.0" x2="420.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="98.0" x2="420.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><text x="445" y="90" text-anchor="middle" font-size="9.5" fill="var(--muted)">対象</text>
  <path d="M690,98 L640,98" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="681.0" y1="98.0" x2="690.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="98.0" x2="690.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="98.0" x2="690.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><text x="665" y="90" text-anchor="middle" font-size="9.5" fill="var(--muted)">使う</text>
  <path d="M600,216 L600,186 L995,186 L995,148" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="600.0" y1="207.0" x2="605.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="600.0" y1="207.0" x2="600.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="600.0" y1="207.0" x2="595.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="880" y="180" text-anchor="middle" font-size="9.5" fill="var(--muted)">分類される</text>
  <path d="M775,216 L775,148" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="775.0" y1="207.0" x2="780.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="775.0" y1="207.0" x2="775.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="775.0" y1="207.0" x2="770.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="800" y="208" text-anchor="middle" font-size="9.5" fill="var(--muted)">表す</text>
  <path d="M690,264 L642,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="681.0" y1="264.0" x2="690.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="264.0" x2="690.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="264.0" x2="690.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M420,264 L468,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="429.0" y1="264.0" x2="420.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="264.0" x2="420.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="264.0" x2="420.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M250,264 L202,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="264.0" x2="250.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="264.0" x2="250.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="264.0" x2="250.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M706,382 L706,346 L612,346 L612,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="706.0" y1="373.0" x2="711.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="706.0" y1="373.0" x2="706.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="706.0" y1="373.0" x2="701.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M726,382 L726,356 L628,356 L628,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="726.0" y1="373.0" x2="731.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="726.0" y1="373.0" x2="726.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="726.0" y1="373.0" x2="721.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="668" y="340" text-anchor="middle" font-size="9.5" fill="var(--muted)">元・先</text>
  <path d="M540,382 L540,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="540.0" y1="373.0" x2="545.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="373.0" x2="540.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="373.0" x2="535.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="535.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="540.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="545.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="576" y="350" text-anchor="middle" font-size="9.5" fill="var(--muted)">制約する</text>
  <path d="M115,146 L115,216" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="155.0" x2="110.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="155.0" x2="115.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="155.0" x2="120.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="120.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="115.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="110.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><text x="150" y="186" text-anchor="middle" font-size="9.5" fill="var(--muted)">導入する</text>
  <path d="M115,382 L115,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="373.0" x2="120.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="373.0" x2="115.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="373.0" x2="110.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="110.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="115.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="120.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="146" y="350" text-anchor="middle" font-size="9.5" fill="var(--muted)">決める</text>
  <path d="M115,478 L115,500 L555,500 L555,478" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="487.0" x2="110.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="487.0" x2="115.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="487.0" x2="120.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="550.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="555.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="560.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><text x="335" y="516" text-anchor="middle" font-size="9.5" fill="var(--muted)">決める</text>
  <path d="M250,430 L202,430" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="430.0" x2="250.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="430.0" x2="250.0" y2="430.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="430.0" x2="250.0" y2="435.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M185,382 L185,358 L490,358 L490,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="185.0" y1="373.0" x2="190.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="185.0" y1="373.0" x2="185.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="185.0" y1="373.0" x2="180.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="485.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="490.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="495.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="330" y="352" text-anchor="middle" font-size="9.5" fill="var(--muted)">依存する</text>
  <rect x="30" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M30,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="30" y1="76" x2="200" y2="76" stroke="var(--border2)"/><text x="40" y="68" font-size="11.5" font-weight="700" fill="var(--text)">案件</text><text x="192" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="40" y="94" font-size="9.8" fill="var(--text)">案件 ID・顧客（テナント）</text><text x="40" y="111" font-size="9.8" fill="var(--text)">規模・既存システム</text><text x="40" y="128" font-size="9.8" fill="var(--text)">対象の業務</text>
  <rect x="250" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M250,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="250" y1="76" x2="420" y2="76" stroke="var(--border2)"/><text x="260" y="68" font-size="11.5" font-weight="700" fill="var(--text)">要求</text><text x="412" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="260" y="94" font-size="9.8" fill="var(--text)">要求 ID・内容</text><text x="260" y="111" font-size="9.8" fill="var(--text)">優先度</text><text x="260" y="128" font-size="9.8" fill="var(--text)">案件 ID</text>
  <rect x="470" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M470,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="470" y1="76" x2="640" y2="76" stroke="var(--border2)"/><text x="480" y="68" font-size="11.5" font-weight="700" fill="var(--text)">業務プロセス</text><text x="632" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="480" y="94" font-size="9.8" fill="var(--text)">プロセス ID・名前</text><text x="480" y="111" font-size="9.8" fill="var(--text)">部門・頻度</text><text x="480" y="128" font-size="9.8" fill="var(--text)">入力と出力</text>
  <rect x="690" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M690,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="690" y1="76" x2="860" y2="76" stroke="var(--border2)"/><text x="700" y="68" font-size="11.5" font-weight="700" fill="var(--text)">業務用語</text><text x="852" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="700" y="94" font-size="9.8" fill="var(--text)">用語・定義</text><text x="700" y="111" font-size="9.8" fill="var(--text)">同義語・使う部門</text><text x="700" y="128" font-size="9.8" fill="var(--text)">出典</text>
  <rect x="910" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M910,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="910" y1="76" x2="1080" y2="76" stroke="var(--accent)"/><text x="920" y="68" font-size="11.5" font-weight="700" fill="var(--text)">分類</text><text x="1072" y="68" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="920" y="94" font-size="9.8" fill="var(--text)">層（5）・主題（4）</text><text x="920" y="111" font-size="9.8" fill="var(--text)">区分（ゴールデン等）</text><text x="920" y="128" font-size="9.8" fill="var(--text)">04 §1・§3.1</text>
  <rect x="30" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/><path d="M30,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/><line x1="30" y1="242" x2="200" y2="242" stroke="var(--accent2)"/><text x="40" y="234" font-size="11.5" font-weight="700" fill="var(--text)">アプリ</text><text x="192" y="234" text-anchor="end" font-size="9" fill="var(--muted)">アーキ</text><text x="40" y="260" font-size="9.8" fill="var(--text)">アプリ ID・スキーマ</text><text x="40" y="277" font-size="9.8" fill="var(--text)">持ち主の部門</text><text x="40" y="294" font-size="9.8" fill="var(--text)">販売・生産・HCM…</text>
  <rect x="250" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M250,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="250" y1="242" x2="420" y2="242" stroke="var(--accent)"/><text x="260" y="234" font-size="11.5" font-weight="700" fill="var(--text)">利用</text><text x="412" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="260" y="260" font-size="9.8" fill="var(--text)">アプリ × エンティティ</text><text x="260" y="277" font-size="9.8" fill="var(--text)">読む・書く・正本</text><text x="260" y="294" font-size="9.8" fill="var(--text)">処理中か・同じ値か</text>
  <rect x="470" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M470,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="470" y1="242" x2="640" y2="242" stroke="var(--accent)"/><text x="480" y="234" font-size="11.5" font-weight="700" fill="var(--text)">エンティティ</text><text x="632" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="480" y="260" font-size="9.8" fill="var(--text)">エンティティ ID・名前</text><text x="480" y="277" font-size="9.8" fill="var(--text)">分類・決める人</text><text x="480" y="294" font-size="9.8" fill="var(--text)">正本・履歴・範囲</text>
  <rect x="690" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M690,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="690" y1="242" x2="860" y2="242" stroke="var(--accent)"/><text x="700" y="234" font-size="11.5" font-weight="700" fill="var(--text)">属性</text><text x="852" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="700" y="260" font-size="9.8" fill="var(--text)">属性名・型・必須</text><text x="700" y="277" font-size="9.8" fill="var(--text)">用語</text><text x="700" y="294" font-size="9.8" fill="var(--text)">個人情報か</text>
  <rect x="30" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/><path d="M30,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/><line x1="30" y1="408" x2="200" y2="408" stroke="var(--warn)"/><text x="40" y="400" font-size="11.5" font-weight="700" fill="var(--text)">決定・未決</text><text x="192" y="400" text-anchor="end" font-size="9" fill="var(--muted)">判断</text><text x="40" y="426" font-size="9.8" fill="var(--text)">D-NN・Q-NN・N-NN</text><text x="40" y="443" font-size="9.8" fill="var(--text)">決める人・期限</text><text x="40" y="460" font-size="9.8" fill="var(--text)">状態</text>
  <rect x="250" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/><path d="M250,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/><line x1="250" y1="408" x2="420" y2="408" stroke="var(--warn)"/><text x="260" y="400" font-size="11.5" font-weight="700" fill="var(--text)">ADR</text><text x="412" y="400" text-anchor="end" font-size="9" fill="var(--muted)">判断</text><text x="260" y="426" font-size="9.8" fill="var(--text)">採った案</text><text x="260" y="443" font-size="9.8" fill="var(--text)">捨てた案と理由</text><text x="260" y="460" font-size="9.8" fill="var(--text)">決定 ID</text>
  <rect x="470" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M470,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="470" y1="408" x2="640" y2="408" stroke="var(--accent)"/><text x="480" y="400" font-size="11.5" font-weight="700" fill="var(--text)">ビジネスルール</text><text x="632" y="400" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="480" y="426" font-size="9.8" fill="var(--text)">ルール ID・条件・値</text><text x="480" y="443" font-size="9.8" fill="var(--text)">有効期間</text><text x="480" y="460" font-size="9.8" fill="var(--text)">対象のエンティティ</text>
  <rect x="690" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M690,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="690" y1="408" x2="860" y2="408" stroke="var(--accent)"/><text x="700" y="400" font-size="11.5" font-weight="700" fill="var(--text)">関連</text><text x="852" y="400" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="700" y="426" font-size="9.8" fill="var(--text)">元・先のエンティティ</text><text x="700" y="443" font-size="9.8" fill="var(--text)">多重度</text><text x="700" y="460" font-size="9.8" fill="var(--text)">有効期間の有無</text>
  <rect x="900" y="216" width="190" height="262" rx="10" fill="none" stroke="var(--border2)" stroke-dasharray="5 4"/>
  <text x="912" y="240" font-size="10.5" font-weight="700" fill="var(--text)">どの知識が何を決めるか</text>
  <text x="912" y="258" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="276" font-size="9.8" font-weight="400" fill="var(--text)">利用 → ゴールデンか個別か</text>
  <text x="912" y="294" font-size="9.8" font-weight="400" fill="var(--muted)">（処理中に同じ値を使うか）</text>
  <text x="912" y="312" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="330" font-size="9.8" font-weight="400" fill="var(--text)">関連 → 外部キーと多重度</text>
  <text x="912" y="348" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="366" font-size="9.8" font-weight="400" fill="var(--text)">ルール → アプリに残す処理</text>
  <text x="912" y="384" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="402" font-size="9.8" font-weight="400" fill="var(--text)">決定・未決 → 仮置きの印</text>
  <text x="912" y="420" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="438" font-size="9.8" font-weight="400" fill="var(--text)">業務用語 → テーブル・列の名前</text>
  <rect x="20" y="524" width="18" height="13" rx="3" fill="var(--bg3)" stroke="var(--border2)"/><text x="44" y="534" font-size="10.5" fill="var(--text)">業務</text>
  <rect x="110" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)"/><text x="134" y="534" font-size="10.5" fill="var(--text)">データ</text>
  <rect x="200" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)"/><text x="224" y="534" font-size="10.5" fill="var(--text)">アーキ</text>
  <rect x="290" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))" stroke="var(--warn)"/><text x="314" y="534" font-size="10.5" fill="var(--text)">判断</text>
  <line x1="380" y1="530" x2="420" y2="530" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="389.0" y1="530.0" x2="380.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="389.0" y1="530.0" x2="380.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="389.0" y1="530.0" x2="380.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><text x="428" y="534" font-size="10.5" fill="var(--text)">多対 1（矢印の先が 1）</text>
  <path d="M580,530 L620,530" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="589.0" y1="530.0" x2="580.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="589.0" y1="530.0" x2="580.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="589.0" y1="530.0" x2="580.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><text x="628" y="534" font-size="10.5" fill="var(--text)">多対多</text>
  <text x="690" y="534" font-size="10" fill="var(--muted)">項目は例。形式はインプリメント設計 02 §3（N10 で決める）</text>
</svg>

<!-- /diagram:a-11 -->

| 知識 | 生成で何を決めるか |
|---|---|
| **利用**（アプリ × エンティティ。読む・書く・正本・処理中か・同じ値か） | ゴールデンマスタか個別アプリか（04 §3.2 の判定基準） |
| **関連**（元・先・多重度・有効期間） | 外部キーと、関係テーブルの形 |
| **ビジネスルール** | アプリに残す処理と、表の形（04 §6.3 で汎用の表にしないと推奨） |
| **決定・未決** | 仮置きにする箇所。未決に依存する列や表に印を付ける |
| **業務用語** | テーブル名・列名。用語集に無い名前は使わない（V7） |
| **分類**（層・主題・区分） | 履歴の型、置くスキーマ（履歴は 04 §5.3、スキーマは 04 §5.1） |

**「利用」が一番効きます。** 04 の判定は「2 つ以上のアプリが、業務の処理中に**同じ値を**使うか」が中心で、そのうえで「書くか」「同じものだと識別する必要があるか」も問うていました（04 §3.2）。この項目が知識に無いと、生成は名前の印象で区分を決めることになります。

### 3.3 渡さないもの

| 渡さない | 理由 |
|---|---|
| 顧客の業務データの値（取引・個人情報） | 生成に要るのは形（メタデータ）だけ。マルチテナントの製品で、顧客のデータを他の顧客の設計に使わないため（04 §1.3） |
| 秘密情報（接続文字列・鍵） | [システムインプリメント設計](../system-implementation-design.md) X-06 |
| 決まっていないことを、決まったものとして書いた文書 | 生成が確定扱いで広げる。未決は K6 で印を付けて渡す |

例が要るときは、作ったサンプルデータを使います（想定。**作り方は決めていません**）。

---

## 4. 生成の流れ

<!-- diagram:a-12 -->

<svg viewBox="0 0 1190 452" role="img" aria-label="AI でデータモデルとアプリ構成を作る 9 手順を、人・GitHub・Claude Code・Actions の 4 レーンに置いた図。1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、5 PR を作る、6 Actions が検証（L0 と L2）、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。6 の不合格や 7 の差し戻しは 3 に戻る。8 でマージした知識は次の案件の 2 で読まれる。" style="width:100%;height:auto;min-width:min(100%,975px);max-width:1190px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">1 件の案件を、Issue から main まで 9 手順で通す。AI が書くのは 2〜5、決めるのは 7 の人</text>
  <rect x="14" y="44" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="44" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="78" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">人</text>
  <text x="66" y="96" text-anchor="middle" font-size="9.2" fill="var(--muted)">PM・スチュワード</text>
  <rect x="14" y="124" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="124" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="164" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="14" y="204" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="204" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="244" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)">Claude Code</text>
  <rect x="14" y="284" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="284" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="318" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">Actions</text>
  <text x="66" y="336" text-anchor="middle" font-size="9.2" fill="var(--muted)">検証・反映</text>
  <rect x="130" y="52" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA12)"/><text x="182" y="71" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Issue を起票</text><text x="182" y="86" text-anchor="middle" font-size="8.8" fill="var(--muted)">案件・要求</text><text x="182" y="99" text-anchor="middle" font-size="8.8" fill="var(--muted)"></text>
  <circle cx="134" cy="54" r="9" fill="var(--warn)"/><text x="134" y="57.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">1</text>
  <rect x="246" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="298" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">知識を選ぶ</text><text x="298" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">Skill が読む範囲</text><text x="298" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">を決める</text>
  <circle cx="250" cy="214" r="9" fill="var(--accent2)"/><text x="250" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="362" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="414" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">データモデル案</text><text x="414" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">data-architect</text><text x="414" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">台帳差分・ER・DDL</text>
  <circle cx="366" cy="214" r="9" fill="var(--accent2)"/><text x="366" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="478" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="530" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">アプリ構成案</text><text x="530" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">system-architect</text><text x="530" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">スキーマ・イベント</text>
  <circle cx="482" cy="214" r="9" fill="var(--accent2)"/><text x="482" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">4</text>
  <rect x="594" y="132" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--text)" stroke-width="1.6" filter="url(#shA12)"/><text x="646" y="151" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">PR を作る</text><text x="646" y="166" text-anchor="middle" font-size="8.8" fill="var(--muted)">差分・検証結果</text><text x="646" y="179" text-anchor="middle" font-size="8.8" fill="var(--muted)">・理由を添える</text>
  <circle cx="598" cy="134" r="9" fill="var(--text)"/><text x="598" y="137.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">5</text>
  <rect x="710" y="292" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA12)"/><text x="762" y="311" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">検証</text><text x="762" y="326" text-anchor="middle" font-size="8.8" fill="var(--muted)">L0（V1〜V8）</text><text x="762" y="339" text-anchor="middle" font-size="8.8" fill="var(--muted)">L2 独立レビュー</text>
  <circle cx="714" cy="294" r="9" fill="var(--accent)"/><text x="714" y="297.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">6</text>
  <rect x="826" y="52" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA12)"/><text x="878" y="71" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">レビュー・承認</text><text x="878" y="86" text-anchor="middle" font-size="8.8" fill="var(--muted)">CODEOWNERS</text><text x="878" y="99" text-anchor="middle" font-size="8.8" fill="var(--muted)">の担当が判断</text>
  <circle cx="830" cy="54" r="9" fill="var(--warn)"/><text x="830" y="57.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">7</text>
  <rect x="942" y="132" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--text)" stroke-width="1.6" filter="url(#shA12)"/><text x="994" y="151" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">main へマージ</text><text x="994" y="166" text-anchor="middle" font-size="8.8" fill="var(--muted)">knowledge/ と</text><text x="994" y="179" text-anchor="middle" font-size="8.8" fill="var(--muted)">製品のコード</text>
  <circle cx="946" cy="134" r="9" fill="var(--text)"/><text x="946" y="137.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">8</text>
  <rect x="1058" y="292" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA12)"/><text x="1110" y="311" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">反映</text><text x="1110" y="326" text-anchor="middle" font-size="8.8" fill="var(--muted)">DDL・カタログ</text><text x="1110" y="339" text-anchor="middle" font-size="8.8" fill="var(--muted)">（G3）</text>
  <circle cx="1062" cy="294" r="9" fill="var(--accent)"/><text x="1062" y="297.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">9</text>
  <path d="M234,80 L298,80 L298,210" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M350,240 L360,240" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M466,240 L476,240" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M582,240 L646,240 L646,190" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M698,160 L762,160 L762,290" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M814,320 L878,320 L878,110" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M930,80 L994,80 L994,130" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M1046,160 L1110,160 L1110,290" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M762,348 L762,368 L402,368 L402,270" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arWA12)"/>
  <text x="576.0" y="384" text-anchor="middle" font-size="9.8" fill="var(--warn)">不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）</text>
  <path d="M982,188 L982,424 L298,424 L298,270" fill="none" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arAA12)"/>
  <text x="316" y="418" font-size="9.8" fill="var(--accent2)">還流: 次の案件の 2 は、承認済みの知識から読む</text>
</svg>

<!-- /diagram:a-12 -->

| # | 誰が | 何をする | 出るもの |
|---|---|---|---|
| 1 | PM | Issue を起票する（対象業務・規模・既存システム・期限） | Issue（ラベル `ai:model-gen`） |
| 2 | Claude Code（Skill） | 案件の業務から K1 → K3 → K4・K6 を辿り、関係する知識だけ読む | 読んだファイルの一覧 |
| 3 | Claude Code（data-architect） | 台帳の差分（追加・変更・区分の判定と根拠）、ER、DDL 案 | `proposals/{案件}/entities-diff.yaml` ほか |
| 4 | Claude Code（system-architect） | どのアプリ・スキーマに置くか、イベント、API | `arch.md`・`adr.md` |
| 5 | Claude Code | 手元で検査を走らせ、ブランチに置いて PR を出す | PR（読んだ知識・前提・未検証事項つき） |
| 6 | Actions | 検査 V1〜V8 と L2 の独立レビュー | PR のチェック結果とコメント |
| 7 | 人 | レビューして承認、または差し戻す | 承認（CODEOWNERS） |
| 8 | GitHub | main へマージする | knowledge/ の更新 |
| 9 | Actions（G3） | DDL の適用、カタログへの同期 | — |

**3 と 4 を分けて、それぞれ別の PR にする案を推します**（§7.2）。データモデルが決まらないうちにアプリ構成を作ると、差し戻しのたびに両方を作り直すことになるためです。

---

## 5. インプリメント設計（サブ設計へ移しました）

**本書の旧 §5 は、2026-12-15 に [システムインプリメント設計](../system-implementation-design.md) のサブ設計へ移しました。** 中身は同じです。本書は「何を作りたいか」、サブ設計は「どう作るか」を持ちます。

| 旧 | 中身 | 移した先 |
|---|---|---|
| 5.1 | リポジトリの構成 | [インプリメント設計 02](../implementation/02-knowledge-generation.md) §2 |
| 5.2 | エンティティ台帳の項目 | インプリメント 02 §3 |
| 5.3 | Skill と Subagent | インプリメント 02 §4 |
| 5.4 | 機械検査 V1〜V8 | インプリメント 02 §5 |
| 5.5 | GitHub の設定（CODEOWNERS・ルールセット・Actions と、本リポジトリでの実績） | [インプリメント設計 03 GitHub](../implementation/03-github.md) §3 |
| 5.6 | 人の役割 | インプリメント 02 §7 |
| 5.7 | 再現テスト | インプリメント 02 §8 |
| （新） | AWS を使うところ（G3） | [インプリメント設計 04 クラウド](../implementation/04-cloud.md) §3 |

---

## 6. 段階（G1〜G3）

05 の段階 1〜3 と区別するため、本書の段階は G（生成の段階）を付けて呼びます。

| 本書 | 05 の段階との対応 |
|---|---|
| G1 | 05 の段階 1 と同じ作業（台帳の YAML 化・CODEOWNERS・Actions の検査） |
| G2 | 05 の段階 1 の範囲の中（AWS を使わない） |
| G3 | 05 の段階 2〜3（Glue Data Catalog。AWS Context は東京に無く、使うかは 05 の N9 次第） |

| 段階 | 時期（案） | やること | 前提 |
|---|---|---|---|
| **G1** | 要件定義中（〜1 月） | 04 の表を YAML 台帳にする（`knowledge-import`）。V1〜V3 を Actions で動かす。CODEOWNERS とルールセットを仮の承認者で試す（正式な承認者は N14） | **N7**（定義の原本を GitHub に置くか）、N10、N11 |
| **G2** | 要件定義の後半〜概要設計 | `model-gen` を作り、再現テスト（[インプリメント 02](../implementation/02-knowledge-generation.md) §8）。L2 を Actions で。V4〜V8 | G1、N13、N14 |
| **G3** | 概要設計以降 | 他の案件・顧客の導入へ（Plugin で配る）。DDL の適用、Glue Data Catalog への同期（05 の段階 2〜3） | Q-20（クラウドの選定。05 の段階 2 の前提）、Glue の業務文脈・検索が東京で使えること（未確認）、N12 |

**G1 は 05 の段階 1 と同じ作業です。** 台帳の YAML は、管理（05）にも生成（本書）にも使います。

---

## 7. 選択肢と、採らなかった案

**判断の列は案です。**

### 7.1 知識をどう渡すか

| 案 | 中身 | 判断（案） |
|---|---|---|
| **A ファイル + Skill で選ぶ** | Skill が案件から辿って、読むファイルを決める | **推す**。読んだものを PR に記録でき、レビューと再現ができる |
| B ベクトル検索（RAG） | 知識を細切れにして、似た文を検索する | 採らない。台帳の行や判定ルールは、似た文でなく**決まった項目**で引くほうが確実。何を読んだかも追いにくい |
| C Glue Data Catalog の検索 | カタログの業務文脈を検索する | G3。東京で使えるかは未確認（05 §9） |

### 7.2 1 度に作るか、分けるか

| 案 | 判断（案） |
|---|---|
| A データモデルとアプリ構成を 1 度に作る | 採らない。差し戻しのたびに両方を作り直す |
| **B データモデル → 承認 → アプリ構成** | **推す**。人の判断を間に挟む |

### 7.3 何を正本にするか

| 案 | 判断（案） |
|---|---|
| **A YAML 台帳を正本にし、DDL は台帳から作る** | **推す**。判定の根拠（利用・例外の理由）は DDL に書けない |
| B DDL を正本にし、台帳を後から作る | 採らない。区分や決める人が DDL から読み取れない |

### 7.4 知識をどのリポジトリに置くか（N11）

| 案 | 良い点 | 弱い点 |
|---|---|---|
| A 製品リポジトリの `knowledge/` | コードと知識が同じ PR で変わる | 業務の担当が触るには、製品のコードが多すぎる |
| B 知識専用のリポジトリ | 業務の担当・スチュワードが触りやすい。他案件でも使い回せる | 製品のコードとの整合を、リポジトリをまたいで確かめる必要がある |

**こちらからは推しません。** 業務の担当がどれだけ GitHub を触るか（05 §5.1 の弱点）で変わるため、オーナーに決めていただきます。

---

## 8. 注意点

| 注意 | 対策（案） |
|---|---|
| 生成物の誤りは、もっともらしい形で出る | 機械検査と人の承認。PR 本文に未検証事項を必ず書かせる |
| モデルや知識の版で、同じ入力から違う出力が出る | 読んだ知識の版（タグ）とモデル名を PR に記録する |
| 未決を決定として広げる | V8。未決に依存する箇所に印 |
| 知識が古くなる | 知識を変える経路を、マージだけにする（§4 の 8） |
| 顧客 A の用語や決まりが、顧客 B の生成に混ざる | 製品の標準と顧客の追加を分けて置く（N12） |
| AI の実行費用 | **試算していません** |

---

## 9. 未決と、この文書が出す論点

### 9.1 依存する未決

| ID | 中身 | 本書で効くところ |
|---|---|---|
| Q-20 | クラウドの選定 | G3（05 の段階 2 の前提） |
| Q-31 | 購買・在庫が対象か | 再現テストの比較の基準（04 §3.3 の「使うアプリ」） |
| Q-39 | 会計が GrowthNow の中にあるか | 同上 |
| Q-32 | 分析基盤 | A-10 の分析基盤の箱 |
| N9（05） | メタデータや照会を東京の外で扱ってよいか | G3 で AWS Context を使うか |
| Q-03 | テナント分離の方式 | V5 |
| Q-05 | 履歴の持ち方 | V6 |
| Q-06 | BI ツール不要の水準 | N12（顧客ごとの知識） |
| Q-40 | MDM にどこまで上げるか | K3 の区分そのもの |
| N7（05） | 定義の原本を GitHub に置くか | 本書の全体の前提 |

### 9.2 起票していない候補

| # | 問い | 決まらないと何が止まるか | 決める人（案） | 期限（案） |
|---|---|---|---|---|
| N10 | 知識の形式（YAML + JSON Schema）を標準にするか | G1 の台帳と検査 V1 が作れない | アーキ | 1/9 |
| N11 | 知識を製品リポジトリに置くか、専用のリポジトリにするか（§7.4） | リポジトリの構成と CODEOWNERS が決まらない | オーナー | 1/9 |
| N12 | 顧客ごとの知識（顧客が足した用語・区分）をどう分けて置くか | G3（他の案件・顧客への展開）が始められない | 企画 + アーキ | 1/16 |
| N13 | 再現テストの合格の基準をどうするか | G2 の終わりが判定できない | オーナー | 1/16 |
| N14 | データスチュワード（台帳の差分を承認する人）を誰にするか | CODEOWNERS が書けず、承認の流れ（§4 の 7）が回らない | オーナー + 業務 | 1/9 |

---

## 10. 用語

| 用語 | 意味 |
|---|---|
| ブループリント | 本書では、人・AI（Claude Code）・ソリューション（GitHub・AWS）の役割を段階ごとに並べた全体の型（A-10） |
| 知識（knowledge/） | Claude Code に渡す、業務・データ・アーキ・判断の構造化された情報。本書の §3 |
| メタモデル | 知識どうしのつながり（何が何を指すか）の型。A-11 |
| 提案 | Claude Code が作り、PR で出す差分。承認されるまでは正本ではない |
| 還流 | 承認された差分が知識に戻り、次の案件の入力になること |
| 再現テスト | 仕分け結果を伏せて知識から作り直させ、手で書いたものと比べる確かめ方 |
| CODEOWNERS | GitHub で、パスごとにレビューする人を決めるファイル |
| ルールセット | GitHub で、main への変更の条件（PR 必須・検査必須など）を決める設定 |

---

## 11. このドキュメントで確認していないこと

1. **本書の仕組みは、どれも作っていません。** Skill・検査・Actions・リポジトリの構成はすべて案です
2. **Claude Code に知識を渡して、04 と同じ水準の仕分けができるかは確かめていません。** それを確かめるのが再現テスト（[インプリメント設計 02](../implementation/02-knowledge-generation.md) §8）です
3. CODEOWNERS とルールセットを本リポジトリで使ったことがありません（[インプリメント設計 03](../implementation/03-github.md) §3）。承認の流れが実際に回るかは未確認です
4. GitHub の機能（CODEOWNERS・ルールセット・Projects・Issue テンプレート）の最新の仕様を、公式の文書で確かめていません
5. Claude Code の機能（Skill・Subagent・Hooks・MCP・Plugin）は本リポジトリで使っているものですが、他の案件・顧客へ配るときの Plugin の運用は試していません
6. ベクトル検索（§7.1 の B）を採らない判断は、比べて試した結果ではありません
7. 1 件 1 ファイルの台帳で、エンティティが何百件になったときに読みやすいかは確かめていません
8. 検査 V4〜V6 は DDL を読む必要があり、どう作るか（DDL の解析か、台帳からの生成か）は決めていません
9. サンプルデータの作り方（§3.3）は決めていません
10. AI の実行費用は試算していません
11. 業務の担当が YAML を直接直せるかは確かめていません（05 §5.1 と同じ弱点）
12. 図 A-10〜A-12 と、04 の A-04 の描き直しはこちらの整理で、決まったものではありません
13. **`in_process`・`same_value`・`identity_needed` の 3 項目で、04 §3.2 の判定（同じ値を使うか・書くか・識別が要るか）をすべて表せるかは確かめていません**
14. 本書の段階（G1〜G3）と 05 の段階（1〜3）の対応は §6 の表に書きましたが、05 の側には書いていません
15. A-12 は手順 3（データモデル）と 4（アプリ構成）を 1 回の流れに描いていますが、推す案（§7.2、インプリメント 02 §4 の `arch-gen`）はデータモデルの承認後に別の PR で構成を作ります。図はその 2 周を 1 周に縮めた簡略で、2 周に描き分けるかは決めていません
16. A-10 の SVG は draw.io の原本を自前のスクリプト（`tools/visual/drawio2svg.py`）で変換したものです。draw.io で開いたときの見た目（文字の折り返し・角の丸み）と一致するかは、draw.io 側では確かめていません

---

## 関連

- [インプリメント設計 02 知識からの生成](../implementation/02-knowledge-generation.md) — 本書の実装（台帳・検査・再現テスト）
- [インプリメント設計 03 GitHub](../implementation/03-github.md) / [04 クラウド](../implementation/04-cloud.md) — ブループリントのソリューション
- [05 データ管理の将来像](05-data-future.md) — 意味の正本を誰がどこで管理するか
- [04 データアーキテクチャ](04-data.md) — 台帳の中身（63 エンティティ）と判定基準
- [02 システム構成](02-system.md) — アプリとスキーマ
- [システムインプリメント設計](../system-implementation-design.md) — AI 駆動開発の標準化（L-05・L-07・X-03・X-11）
- [未決事項台帳](../open-questions.md)
