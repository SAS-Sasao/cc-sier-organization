# 方法の記事の蓄え

計画・設計・テスト・移行・業務システム・画面の方法を考えるときに、毎回 Web を探し直さず、国内外の実務の知恵を日本語でも英語でも引くための蓄えである。1 本ごとに原文の URL と、自分の言葉で書いた要点・使う時・限界を置く。原文は写していない。

記事 1 本を決まりにしない。各分野の頁の頭にある「一致する点と割れる点」は、別の書き手 2 本以上が言うことに限っている。

## 分野

| 分野 | 番号 | 本数 | 海外 | 国内 | 全文を読んだ | 要所を読んだ |
|---|---|---|---|---|---|---|
| [PJ 管理](pj-management.md) | PM | 18 | 12 | 6 | 1 | 17 |
| [テスト](testing.md) | TS | 18 | 11 | 7 | 0 | 18 |
| [移行](migration.md) | MG | 18 | 11 | 7 | 0 | 18 |
| [システム構成](architecture.md) | AR | 18 | 11 | 7 | 1 | 17 |
| [ERP](erp.md) | ER | 14 | 9 | 5 | 4 | 10 |
| [販売管理](sales-management.md) | SM | 15 | 8 | 7 | 3 | 12 |
| [生産管理](production-management.md) | PD | 15 | 9 | 6 | 3 | 12 |
| [HCM（人事・給与・勤怠）](hcm.md) | HR | 15 | 9 | 6 | 3 | 12 |
| [UI/UX](ui-ux.md) | UX | 15 | 8 | 7 | 4 | 11 |
| 計 | | 146 | 88 | 58 | 19 | 127 |

読んだ日は 2027-01-01 である。

## 1 本の欄の読み方

| 欄 | 中身 |
|---|---|
| 見出し | 番号と日本語の題 |
| 原題・URL | 原文の題と場所。使う前に URL の原文を読む |
| 言語・種別・書き手・日付 | 誰が、どの立場で、いつ書いたか。製品の提供元や支援を売る側の記事は、その立場を割り引いて読む。日付の「未確認」は頁から取れなかったもの |
| 読んだ範囲 | 全文 = 本文を通して読んだ。要所 = 冒頭・結び・要点の節を読んだ（通読ではない）。（ ）がある時は、そこに書いた範囲を読んだ（「要所（要約のみ）」は論文の要約だけ）。書かれていない所まで当てはめない |
| 要点・使う時 | 原文を写さず、自分の言葉で書いたもの |
| 限界・反対の意見 | 原文や別の書き手の反対と、この蓄えの側の見立て（当てはめる時の注意）が混ざる |
| 引く語 | 日本語と英語の検索の語 |

## 引き方

- 知見の索引（[docs/knowledge/](../knowledge/README.md)）に、1 本 = 1 行、`kind` が `method` の行として入る。`title`（日本語の題と原題）・`theme`（引く語）・`summary`（要点の 1 文目）・`section`（分野）・`source`（種別と書き手）が検索の対象である
- 汎用版の道具では `tools/knowledge.py search 並行稼働 --kind method` のように引く。語を 2 つ以上並べると、全部を含む行だけが当たる（どれかでよいときは `--any`）
- 写しがあれば `grep -rn 並行稼働 docs/methods/` で、要点や限界の文まで引ける
- 索引の道具の `--body`（本文の検索）は、1 つの頁に何本もあるこの蓄えには効かない。引く語に無ければ grep する
- 同じ文書の別の章を別の分野に載せた行は URL が同じになる（3 行が 1 つの URL）。URL で行をまとめる道具では、そのうち 1 行だけが出る
- Stack Exchange の頁は curl に 403 を返す。読むときは公式の API（`https://api.stackexchange.com/2.3/questions/<番号>?site=<サイト>&filter=withbody`。回答は `/answers` を足す）を使う。中身は CC BY-SA なので、使うときは URL と書き手を残す
- 索引の要約を出典にしない。当たった記事は原文を読んでから使い、読んでいなければ「未確認」と書く

## 足し方

1. 下の源から候補を探す。はてなブックマークの検索 RSS・Zenn の API・Qiita のタグの feed・Stack Exchange の API が使える
2. 原文を読む。robots.txt が `*` か AI 系の名（ClaudeBot・anthropic-ai）を拒む源と、`ai-input=no` を掲げる源は、ほかの名前で取れても使わない。403 や自動取得の確認画面は迂回しない
3. 分野の頁の末尾に `###` の節を 1 つ足す。欄は今の節と同じ形にし、番号は分野の続きにする。要点は自分の言葉で書き、原文を写さない。「読んだ範囲」は全文か要所にする。Stack Exchange の物は URL と、質問と回答の書き手の名前を必ず残す（書き手の欄は「質問 名前・回答 名前」）
4. 作った人と別の人が、全部の要約を原文と照らす
5. 点検を通して索引を作り直す

```bash
python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
python3 .claude/hooks/build-knowledge-index.py
```

道具が不合格にするもの: 欄の欠け・番号の重なり・同じ分野の中の URL の重なり・「引く語」に日本語か英語の片方が無い・「読んだ範囲」が全文でも要所でもない・Stack Exchange の物の書き手に回答者が無い・分野の中で海外（英語）が半分未満。手元の実行・`--check`・PR の CI では不合格になり、索引を作り直さない。毎朝の作り直し（`--keep-methods-on-error`）だけは止めずに警告を出し、前回の索引の method の行を残す（直すまで、記事の変更は索引に入らない）。

古くなった記事は消さず、「限界・反対の意見」の欄に書き足す。

### 回す間隔（案。自動の仕組みは置いていない）

- 週 1 回: 分野あたり 0〜2 本を読んで足す
- 月 1 回: 全部の URL の状態と robots.txt を確かめ直す
- 半年に 1 回: 公的な文書と本（Google の SRE・SWE の本、Shape Up、デジタル庁の指針）の版を確かめる

## 続けて見る源（推すもの）

分野の番号: 1 PJ 管理／2 テスト／3 移行／4 システム構成／5 ERP／6 販売管理／7 生産管理／8 HCM（人事・給与・勤怠）／9 UI/UX。「毎朝の巡回にもある」源は [情報収集先の一覧](../../.companies/domain-tech-collection/docs/info-source-master.md) にもあるので、重ねて巡回せず、方法の記事だけを拾う。確かめた日は 2027-01-01 である。

### 海外

| 名前 | URL | 分野 | 得られるもの | 取り方 | robots・条件の確かめ | ひとこと |
|---|---|---|---|---|---|---|
| Stack Exchange（PM・SQA・Software Engineering・DBA・UX） | https://api.stackexchange.com/docs | 1〜5・9 | 現場の判断と反対意見 | 公式 API。鍵なしは 1 日 300 回（実測 quota_max）、毎秒 30 回まで | サイトの頁と robots.txt は curl に 403。API の利用条件の頁も 403 で未確認。中身は CC BY-SA | API だけ |
| martinfowler.com（英語。毎朝の巡回にもある） | https://martinfowler.com | 1〜6・8 | 構成・移行・テストの型 | 頁（Atom あり。未確認） | 全部許可。FAQ は原文へのリンクつきの翻訳を認める |  |
| GOV.UK Service Manual・Guidance | https://www.gov.uk/service-manual | 1・3 | 公共の進め方の原則 | 頁 | 許可。Open Government Licence |  |
| NIST CSRC | https://csrc.nist.gov | 2 | テスト技法の研究 | 頁 | 許可（ccbot だけ拒否） |  |
| FCA（英国の金融当局） | https://www.fca.org.uk/news | 3 | 移行失敗の認定 | 頁 | 許可。条件は未確認 |  |
| arXiv | https://arxiv.org | 1〜4・7 | 数字のある調査 | 頁・PDF | 許可。条件は未確認 |  |
| Google SRE・SWE の本、Testing Blog | https://sre.google/books / https://abseil.io/resources/swe-book / https://testing.googleblog.com | 1〜3 | 大規模の実数 | 頁（増えないので年 1 回の確認で足りる） | 許可。SRE の本は CC BY-NC-ND 4.0 |  |
| GitHub・Stripe・Shopify・Notion・Spotify・Twilio の技術ブログ | https://github.blog/engineering ほか | 2〜4・6 | 移行と構成の実例 | 頁・RSS（未確認） | 許可。Twilio は ai-input=yes・ai-train=no。条件は未確認 |  |
| Joel on Software・Lethain・Jacob Kaplan-Moss・Erik Bernhardsson | https://www.joelonsoftware.com / https://lethain.com / https://jacobian.org / https://erikbern.com | 1・3 | 見積もりと移行の判断 | 頁 | 許可（lethain は robots.txt 無し）。条件は未確認 |  |
| Shape Up（Basecamp） | https://basecamp.com/shapeup | 1 | 時間の枠の考え方 | 頁（更新なし） | 許可。条件は未確認 | 読み切り |
| microservices.io | https://microservices.io | 4 | 分割の型の目録 | 頁 | 全部許可 |  |
| InfoQ（毎朝の巡回にもある） | https://www.infoq.com/architecture-design | 4 | 事例の紹介 | 頁・RSS（未確認） | 許可。間隔 3 秒の指定。条件は要約とリンクを認め全文転載を禁じる |  |
| Microsoft Architecture Center（毎朝の巡回にもある） | https://learn.microsoft.com/en-us/azure/architecture | 3・4 | 型と点検表 | 頁 | 許可。条件は個人・非商用の利用を前提とし複製を禁じる（要点とリンクに留める） | 参照 |
| Thoughtworks Technology Radar（毎朝の巡回にもある） | https://www.thoughtworks.com/radar | 4 | 技術の採否 | 頁（半年ごと） | 許可・ai-input=yes。条件の頁は 404。この蓄えには記事を載せていない | 参照 |
| ISTQB | https://www.istqb.org | 2 | 用語と体系 | 頁・PDF | 許可・ai-input=yes。条件の頁は 404。シラバスは未読 | 用語の参照 |
| Stack Overflow | https://api.stackexchange.com/docs | 6〜8 | DB の持ち方の型と反対意見 | 公式 API | 頁と robots.txt は curl に 403。中身は CC BY-SA。API だけを使う | API だけ |
| Microsoft Learn（Dynamics 365 の導入の手引き・製品の文書） | https://learn.microsoft.com/en-us/dynamics365/guidance | 5・8 | 標準に合わせる・展開・切り替え・組織の階層 | 頁（目次は `toc.json`） | 許可。利用の条件は Architecture Center の行と同じ（要点とリンクに留める） | 参照。売り手の立場 |
| Henrico Dolfing の失敗事例 | https://www.henricodolfing.ch/project-failure-case-studies/ | 5・7・8 | 費用と日数の入った失敗の経緯 | 頁（`wp-json` で検索） | 許可。間隔 10 秒の指定。条件は未確認 | 二次資料と断って |
| 英国会計検査院 NAO | https://www.nao.org.uk/reports/ | 5 | 大型の導入の評価と数字 | 頁・要約の PDF | 許可。条件は未確認 |  |
| ERPNext（Frappe）の文書 | https://docs.frappe.io/erpnext | 6・7 | 台帳・与信・部品表・ロット・能力の作り | 頁 | 許可。条件は未確認 | 1 製品の例 |
| Square の開発者ブログ | https://developer.squareup.com/blog | 6 | 書き換えない台帳 | 頁 | 許可。条件は未確認。この蓄えには記事を載せていない | 参照 |
| MIT OpenCourseWare | https://ocw.mit.edu | 7 | 生産の計画の基礎 | 頁・PDF | 許可。条件は未確認 |  |
| GS1 | https://www.gs1.org/standards | 7 | 追跡の項目と粒度 | 頁 | 許可。条件の頁に AI と自動収集の語は見つからず |  |
| NIST の刊行物 | https://nvlpubs.nist.gov | 8 | 個人の情報の守り方 | PDF | robots.txt なし（404）。条件は未確認 |  |
| OWASP Cheat Sheet | https://cheatsheetseries.owasp.org | 8 | 権限と記録の要点 | 頁 | 許可。条件は未確認 |  |
| PostgreSQL の文書 | https://www.postgresql.org/docs/current/ | 8 | 期間の重なりの防ぎ方 | 頁 | 許可。条件は未確認 | 参照 |
| Employment New Zealand | https://www.employment.govt.nz | 8 | 給与の計算の誤りと是正 | 頁・PDF | 許可。間隔 5 秒の指定。条件は未確認 |  |
| Nielsen Norman Group | https://www.nngroup.com/articles/ | 9 | 使いやすさの原則・フォーム・一覧・試験 | 頁（1 本ずつ 60 秒以上あける） | 許可（ccbot だけ拒否）。間隔 60 秒の指定。条件は出所を示した引用を認め、全文の転載を禁じる |  |
| GOV.UK Design System | https://design-system.service.gov.uk | 9 | 入力・誤り・完了の型 | 頁 | robots.txt なし（404）。Open Government Licence（頁ごとの確認はしていない） |  |

### 国内

| 名前 | URL | 分野 | 得られるもの | 取り方 | robots・条件の確かめ | ひとこと |
|---|---|---|---|---|---|---|
| デジタル庁 デジタル社会推進標準ガイドライン | https://www.digital.go.jp/resources/standard_guidelines | 1〜3 | 計画・審査・受入・移行の決まり | 頁と PDF（PDF の本文を抜き出して読めた） | 許可。PDL1.0 |  |
| IPA（アーカイブを含む） | https://www.ipa.go.jp | 1〜3 | 再構築・要件定義の手引き | 頁は読める。本体の PDF は暗号化か 8MB 超で読めていない | robots.txt なし（404）。条件の頁は未確認 | PDF を読む手段ができたら |
| 金融庁の行政処分 | https://www.fsa.go.jp/news | 3 | 障害と移行の認定 | 頁 | robots.txt なし（404）。条件は未確認 |  |
| Zenn（毎朝の巡回にもある） | https://zenn.dev/topics | 1〜4・6〜9 | 実例 | `/api/articles?topicname=…&order=liked_count` | `/api` は許可（`/search` は拒否）。条件は無断転載を禁じる |  |
| Qiita（毎朝の巡回にもある） | https://qiita.com/tags | 1〜4 | 実例 | タグの `feed`。`/api/*` は robots が拒否するので使わない | 記事とタグは許可 |  |
| はてなブックマークの検索 RSS（毎朝の巡回にあるのは人気欄） | https://b.hatena.ne.jp | 全 | 語と人気で探す | `/search/text?q=…&mode=rss&users=…` | 許可。間隔 5 秒の指定。条件は未確認 | 探す用 |
| DevelopersIO（毎朝の巡回にもある）・LayerX（毎朝の巡回にもある）・SmartHR（5〜9 では 8 の源）・Ubie・ログラス・TVer・Wantedly・ACES・kuniwak の各ブログ | https://dev.classmethod.jp ほか | 1〜4 | 実例と数字 | 頁・RSS（未確認） | 許可。条件は未確認 |  |
| フューチャー技術ブログ（毎朝の巡回にもある） | https://future-architect.github.io | 2 | 実装の実践 | 頁 | robots.txt なし（404） |  |
| ITmedia NEWS・MONOist | https://www.itmedia.co.jp/news/ / https://monoist.itmedia.co.jp | 5・7 | 障害の業績への影響・生産と部品表の解説 | 頁（Shift_JIS） | 許可。条件は無断の転載を禁じる |  |
| TECH+（マイナビ） | https://news.mynavi.jp/techplus/ | 5 | 導入の当事者の話 | 頁 | 許可。条件は無断の転載と著作権の侵害を禁じる | 催しの主催者の立場に注意 |
| MonotaRO・食べログ・メルカリの技術ブログ | https://tech-blog.monotaro.com / https://tech-blog.tabelog.com / https://engineering.mercari.com | 5・6 | 受注・請求・会計の実例 | 頁 | 許可。条件は未確認 |  |
| scrapbox の kawasima | https://scrapbox.io/kawasima/ | 5 | データの持ち方の型 | 頁 | 許可。条件は未確認 |  |
| hitohase blog | https://blog.hitohase.com | 7 | 生産管理の全体像と用語 | 頁 | 許可。条件は未確認 | 入口として |
| 国税庁 タックスアンサー | https://www.nta.go.jp/taxes/shiraberu/taxanswer/ | 6 | 端数・返品と値引きの税の扱い | 頁（Q&A の PDF は 読めず） | 許可。条件は未確認 |  |
| 厚生労働省 | https://www.mhlw.go.jp | 8 | 労働時間の記録の指針 | 頁・PDF | 許可。条件は未確認 |  |
| 個人情報保護委員会 | https://www.ppc.go.jp/personalinfo/legal/ | 8 | 安全管理の措置 | 頁 | 許可。条件は未確認 |  |
| soudai のブログ・ラクスの開発者ブログ | https://soudai.hatenablog.com / https://tech-blog.rakus.co.jp | 8 | 期間の持ち方・勤怠の分け方 | 頁 | 許可。条件は未確認 |  |
| SmartHR Design System | https://smarthr.design | 9 | 業務の画面の型（表・確認・通知） | 頁 | robots.txt なし（404）。条件は未確認 |  |
| デジタル庁デザインシステム | https://design.digital.go.jp/dads/ | 9 | 部品ごとの注意点 | 頁 | 許可。条件は未確認 |  |
| freee アクセシビリティー・ガイドライン | https://a11y-guidelines.freee.co.jp | 9 | 点検の項目（チェック ID つき） | 頁 | robots.txt なし（404）。CC BY 4.0 |  |
| U-Site（イード） | https://u-site.jp | 9 | 評価の方法 | 頁 | 許可。条件の頁は見つからず | 売り手の立場に注意 |

### 道具では取らず、人が読む源

- W3C WAI・ARIA APG（https://www.w3.org/WAI/、分野 9）: 頁が自動取得の確認画面（403）を返すので取らない
- 米国 GAO・Queensland 州の保健省と監査院・ニュージーランド政府の発表（https://www.gao.gov ほか、分野 5・8）: 403 や自動取得の確認画面で読めず（迂回していない）

## この蓄えで確かめたこと（2027-01-01）

- 146 本の要約（要点・使う時・限界）を、書いた側と別の読み手が原文と照らし、合わない所を直した。長い記事は該当の節を中心に照らした
- 146 本の URL が開くこと（135 本は頁、11 本は Stack Exchange の公式の API）
- 日本語の原文と 11 字以上同じ並びが無いかを機械で調べた。残っているのは固有名と用語である

## この蓄えで確かめていないこと

- 146 本のうち 127 本は要所だけを読んだ（通読は 19 本）。この 127 本のうち 2 本（PD02・PD03）は論文の要約だけを読んだ
- 146 本のうち 85 本は、載せた源の利用の条件の頁を読んでいないか、読めなかった。読んだ源にも、複製や転載を禁じるものがある。要点とリンクに留め、本文は置かない
- Stack Exchange の 11 本は、頁ではなく公式の API で読んだ。頁と API の利用の条件の頁は 403 で読んでいない
- 29 本は記事の日付が年月日まで分からない（うち 20 本は未確認）。索引の `date` は空になる
- 原文との照らし合わせでは、日付と書き手の欄を全部は突き合わせていない。長い記事の、該当しない節は読み直していない
- 原文の写しの点検は、日本語の原文と同じ並びを機械で探したものである。英語の原文の直訳に近い文かどうかは点検していない
- 事例の数字（費用・日数・削減の割合）は、載せた記事の書き手が示した値で、一次の資料では確かめていない
- 日本語の語と英語の語の全部で当たることは確かめていない。要点と分野の名が日本語なので、英語の語は日本語の語より当たる本数が少ない。当たらない語を見つけたら「引く語」に足す
