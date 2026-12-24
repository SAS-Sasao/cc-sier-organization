# 知見の索引

このリポジトリに貯めた知見（日次ダイジェストの記事・知見の解析・採用判断のカタログ・ERP の文書）を、ほかのリポジトリの AI が語で引くための索引である。1 件 1 行の JSON Lines で、本文は持たない。

| 項目 | 内容 |
|---|---|
| 索引 | `index.jsonl`（1 件 1 行） |
| 件数と期間 | `meta.json`（`rows`・`kinds`・`digest_from`〜`digest_to`） |
| 作り方 | `python3 .claude/hooks/build-knowledge-index.py`（元の MD から作る。手で直さない）。`--check` で食い違いを見る |
| 作り直す時 | 毎朝の `daily-digest-automation` の Phase 6（当日のダイジェストと同じ PR。ERP・解析の文書の変更は次の朝に入る） |
| 取り方 | クラウドの環境にこのリポジトリを付けたなら、その写しの `docs/knowledge/index.jsonl`（本文も grep できる）。付けていない所からは `https://raw.githubusercontent.com/SAS-Sasao/cc-sier-organization/main/docs/knowledge/index.jsonl`（公開のファイル）か Pages の `knowledge/index.jsonl` |
| 書き込み | **ほかのリポジトリの作業からは読むだけ。** 写しに書き込み・commit・push をしない。直すのはこのリポジトリの作業（PC か PR）で行う |

## 行の形（schema 1）

| 欄 | 中身 |
|---|---|
| `date` | ダイジェストは最初に載った日。文書は頭の表の作成日。カタログは出典の日付 |
| `kind` | `digest`（日次ダイジェストの記事）・`analysis`（知見の解析）・`catalog`（採用判断のカタログの節）・`erp`（ERP の文書） |
| `title` | 記事か文書の題 |
| `url` | 記事の原文の URL。解析・ERP は Pages の頁。カタログは出典の記事（無ければカタログの頁） |
| `source` | 載っていた所（Zenn・Qiita・はてブ・DevelopersIO・流通ニュース など）か、文書の種類 |
| `section`・`theme` | ダイジェストの章と節（技術スタック / AI駆動開発・エージェント など）。文書は種別と H2 の見出しの並び |
| `summary` | 索引のための要約の 1 行（160 字まで） |
| `doc` | 元の MD のリポジトリの中のパス |
| `days` | ダイジェストに載った日数（同じ URL は 1 行にまとめる） |

## 使うときの決まり

- 索引は題・要約・見出しまでしか持たない。文書の本文の語は、写しを grep するか、汎用版の `tools/knowledge.py search 語 --body` で引く（1 行だけが指す文書の本文を読む）
- **索引の要約を出典にしない。** 要約はダイジェストを作った時の 1 行で、原文を確かめたものではない。当たった記事は `url` の原文を取り（curl）、読んでから使う。読んでいなければ「未確認」と書く
- ダイジェストの記事の多くは AI 駆動開発・クラウド・小売のニュースである。PJ 管理・移行などの古典的な方法の記事は少ないので、当たらなければ検索（Qiita・Zenn・はてブ）に進む
- 記事 1 本を決まりにしない。別々の書き手の記事が 2 本以上同じことを言うものを「実務で広く見られる」とする
