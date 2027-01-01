# システム構成（モノリス・モジュラーモノリス・サービスベース・マイクロサービス）

- 本数: 18（海外 11・国内 7）／読んだ日: 2027-01-01／要点は原文を写さず自分の言葉で書いた
- 「読んだ範囲」: 全文 = 本文を通して読んだ。要所 = 冒頭・結び・要点の節を読んだ（通読ではない）。書かれていない所まで当てはめない
- 「限界・反対の意見」には、原文や別の書き手の反対と、この蓄えを作った側の見立て（当てはめる時の注意）が混ざる
- 記事 1 本を決まりにしない。下のまとめも、別の書き手 2 本以上が言うことに限る

## 一致する点と割れる点

- 一致: 分散には上乗せの費用がある（Fowler・Tilkov・Segment・neoAI）。はっきりした理由が無いうちは分けない（Fowler・Tilkov・neoAI）。
- 一致: 境界は、技術の層ではなく業務の能力や領域で引く（microservices.io・Dehghani・Microsoft・Shopify）。データの持ち主も決める（Dehghani・Microsoft・Shopify）。
- 一致: 境界を誤ると、変更が複数の場所にまたがる。境界は後で見直す前提にする（Shopify・neoAI・SODA）。
- 割れる: 新規を何から始めるか。Fowler は「まずモノリス」、Tilkov は「分けることが目標なら、モノリスから始めるのはたいてい誤り」（対象をよく知っていることが前提）。
- 割れる: 中間の形。1 つの配備の中で区切る（モジュラーモノリス）と、配備は分けて DB は 1 つ（サービスベース）。選ぶ基準は独立配備の必要と整合性の要求である（この蓄えの見立て）。

## 記事

### AR01 まずモノリス

- 原題: MonolithFirst
- URL: https://martinfowler.com/bliki/MonolithFirst.html
- 言語: 英語／種別: 専門家の発信／書き手: Martin Fowler／日付: 2015-06-03／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 成功したマイクロサービスの話のほとんどは、大きくなったモノリスを分けたもので、著者が聞いた、最初から分けて作った例のほとんどは深刻な問題に陥った。新規は、役に立つかがまだ分からず境界も分からないので、モノリスで始める。
- 使う時: 新規開発の構成を決める時。
- 限界・反対の意見: 見聞きした事例の観察で、調査の数字ではない。後で分けるには最初から区切りの良い設計が要ると本文が認める。
- 引く語: モノリスファースト 新規開発 monolith first greenfield microservices

### AR02 モノリスから始めるな

- 原題: Don't start with a monolith
- URL: https://martinfowler.com/articles/dont-start-monolith.html
- 言語: 英語／種別: 専門家の発信／書き手: Stefan Tilkov／日付: 2015-06-09／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 目標がマイクロサービスなら、モノリスから始めるのはたいてい誤りだとする。モノリスの中では部品が密に結びつくので後から分けにくく、新しく作る時こそ分け方を考えるべきである。
- 使う時: AR01 の反対意見として、分ける前提の案件を検討する時。
- 限界・反対の意見: 対象の業務をよく知っていることが前提になる。
- 引く語: 最初から分割 境界 carve up boundaries greenfield

### AR03 マイクロサービスの損得

- 原題: Microservice Trade-Offs
- URL: https://martinfowler.com/articles/microservice-trade-offs.html
- 言語: 英語／種別: 専門家の発信／書き手: Martin Fowler／日付: 2015-07-01／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 得は、強い境界・独立した配備・技術の多様性。代償は、分散の難しさ（遅い呼び出しと失敗）・結果整合性・運用の複雑さ。配備を合わせる必要がある構成は、マイクロサービスになっていない。
- 使う時: 構成案の比較表の観点。
- 限界・反対の意見: 2015 年の整理で、実行基盤の今の状況は反映していない。
- 引く語: トレードオフ 独立デプロイ 結果整合性 trade-offs independent deployment eventual consistency

### AR04 モノリスの分け方

- 原題: How to break a Monolith into Microservices
- URL: https://martinfowler.com/articles/break-monolith-into-microservices.html
- 言語: 英語／種別: 専門家の発信／書き手: Zhamak Dehghani／日付: 2018-04-24／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 依存の少ない単純な能力で慣れ、モノリスへの逆依存を減らし、画面からデータまで縦に切って、事業にとって重要でよく変わる能力から出す。初めは大きめに切る。新しい方を作って終わりにせず、古い経路を消すまでを 1 歩とする。
- 使う時: 分割の順番を決める時。
- 限界・反対の意見: 大企業の長い取り組みが前提で、費用対効果の数字は無い。
- 引く語: 分割順序 業務能力 データ分離 decompose monolith vertical slice migration

### AR05 業務の能力で分ける

- 原題: Pattern: Decompose by business capability
- URL: https://microservices.io/patterns/decomposition/decompose-by-business-capability.html
- 言語: 英語／種別: 専門家の発信／書き手: Chris Richardson／日付: 記載未確認／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 事業が価値を出すために行うこと（注文管理、顧客管理など）を単位にサービスを分ける。業務の能力は比較的変わりにくいので構成が安定し、多くの変更が 1 サービスで済むことを狙う。1 チーム 6〜10 人で持てる大きさにする。
- 使う時: サービスやモジュールの区切りの初案。
- 限界・反対の意見: 能力の洗い出しには業務の理解が要る。頁には著者の講座や製品の案内がある。
- 引く語: 業務能力 境界 チーム規模 business capability bounded context decomposition

### AR06 モノリスの解体（モジュラーモノリスへ）

- 原題: Deconstructing the Monolith
- URL: https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity
- 言語: 英語／種別: 会社の技術ブログ／書き手: Kirsten Westeinde（Shopify）／日付: 2019-02-21／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 境界が無いため、小さな変更にも広い知識が要り、壊れやすく、テストは書きにくく遅くなった。マイクロサービスは配備の流れや基盤の手間が増え、呼び出しが網を渡るので選ばず、1 つのコードのまま部品の境界を定めて守る形を選んだ（機械で強制する方法は当時まだ検討中）。
- 使う時: モノリスの開発が重くなった時の選択肢の比較。
- 限界・反対の意見: Ruby on Rails と 1,000 人超の開発の歴史が前提である。
- 引く語: モジュラーモノリス コンポーネント境界 modular monolith componentization Rails

### AR07 解体の途中経過とやり直すなら

- 原題: Under Deconstruction: The State of Shopify's Monolith
- URL: https://shopify.engineering/shopify-monolith
- 言語: 英語／種別: 事例／書き手: Philip Müller（Shopify）／日付: 2020-09-16／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 280 万行超の一体のコードの部品化の途中報告。依存を切るだけを先にすると、まとまりの無いまま壊れた形を固めることがあった。一緒に変わるコードは同じ場所に置くことを重視する。境界の呼び方の型を全員に強いても力は付かなかった。
- 使う時: 境界を引き直す時の失敗の型の確認。
- 限界・反対の意見: 完了していない取り組みである。
- 引く語: 凝集度 依存グラフ 変更の局所性 cohesion coupling change locality packwerk

### AR08 さようならマイクロサービス

- 原題: Goodbye Microservices: From 100s of problem children to 1 superstar
- URL: https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices
- 言語: 英語／種別: 事例（戻した例）／書き手: Alexandra Noonan（Twilio Segment）／日付: 2018-07-10／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 送り先ごとにサービスを分けて失敗を隔てたが、数が増えると共有部品の版がばらけ、運用の負担が送り先の数に比例して増えた。140 超のサービスを 1 つに戻して開発が速くなった。代わりに失敗の隔離とキャッシュの効きを手放した。まとめて試験し配備する道具が足りなかったことも、本文は原因に挙げる。
- 使う時: 似た小さなサービスが増え続ける構成の見直し。
- 限界・反対の意見: 同じ形の処理が大量にある特殊な例である。冒頭の要約欄は AI 生成と明記されており、要点は本文から取った。
- 引く語: 戻した例 統合 共有ライブラリ monolith consolidation shared libraries operational overhead

### AR09 Prime Video の作り直し

- 原題: Prime Video Switched from Serverless to EC2 and ECS to Save Costs
- URL: https://www.infoq.com/news/2023/05/prime-ec2-ecs-saves-costs/
- 言語: 英語／種別: 事例（戻した例の紹介記事）／書き手: Rafał Gancarz（InfoQ）／日付: 2023-05-03／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 映像品質の点検の仕組みを、部品ごとのサーバーレスからコンテナ上のまとまった形へ作り直し、運用費を 90% 減らし、拡張の限界も解いた。
- 使う時: 「分ければ安く伸びる」という前提を点検する時。
- 限界・反対の意見: 1 つの処理系の事例で、会社全体がマイクロサービスをやめた話ではない。元の記事ではなく紹介記事を読んだ。
- 引く語: サーバーレス 費用 統合 serverless cost Prime Video monolith

### AR10 マイクロサービス型の解説

- 原題: Microservices architecture style
- URL: https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices
- 言語: 英語／種別: 会社の公式解説／書き手: Microsoft Azure Architecture Center／日付: 2025-06-30／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 小さなチームが独立して持つのが利点だが、全体は複雑になり、統制とデータの整合が課題になる。業務の領域で切り、データはサービスごとに持ち、DB の定義の共有を避ける。業務を理解せずに始める、DB の実体をそのまま事象にする、などは失敗の型である。
- 使う時: 採用する場合の設計の点検表。
- 限界・反対の意見: クラウド事業者の解説で、採らない場合の判断は薄い。
- 引く語: アンチパターン データ所有 antipatterns database per service DDD

### AR11 2 つの違いと使い分け

- 原題: What are the key architectural differences between microservices and modular monoliths, and when should each be used?
- URL: https://softwareengineering.stackexchange.com/questions/460928/what-are-the-key-architectural-differences-between-microservices-and-modular-mon
- 言語: 英語／種別: 質問と回答（CC BY-SA）／書き手: 質問 Suheb Multani・回答 candied_orange, Arseni Mourzenko（Software Engineering SE）／日付: 2026-02-26／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 違いの中心は、独立して配備できるか、通信が網を渡る呼び出しに限られるか、データを別に持つか（ふつうは別）である。小さなチームや数が少ない見込みならモジュラーモノリス、独立した拡張や技術選択が要る大きな系ならマイクロサービス。別の回答は、技術や部品間のつなぎ方の選び方を加え、いつ使うかは早く決めず、移り替えを楽にしておくよう勧める。
- 使う時: 用語の定義をそろえる時。
- 限界・反対の意見: 仮の例を挙げる回答はあるが、実例や数字の裏づけは無い。
- 引く語: 違い 定義 配備単位 difference deployment unit distributed monolith

### AR12 サービスベースアーキテクチャとは？

- 原題: サービスベースアーキテクチャとは？
- URL: https://qiita.com/OtsukaTomoaki/items/4a8e25c58f5176ca59ff
- 言語: 日本語／種別: 専門家の発信／書き手: 大塚友章（Qiita）／日付: 2024-12-07／読んだ範囲: 全文／読んだ日: 2027-01-01
- 要点: モノリスとマイクロサービスの間に位置する形で、業務の中くらいのまとまりのサービスに分けて個別に配備し、DB は基本 1 つのままにして、取引の一括と表の結合を保つ。他から参照されないデータは別の DB にしてもよい。分割は段階的に行う。
- 使う時: 3 つの型の違いを一覧で説明する時。
- 限界・反対の意見: 定義と比較表の整理で、実例や数字は無い。サービスベースの事例の記事は今回ほかに見つけられていない。
- 引く語: サービスベース 共有DB 粒度 service-based architecture shared database coarse-grained

### AR13 その先に進むためのモジュラーモノリス再入門

- 原題: その先に進むためのモジュラーモノリス再入門
- URL: https://zenn.dev/loglass/articles/d2ea268a7522be
- 言語: 日本語／種別: 会社の技術ブログ／書き手: Satoshi Kobayashi（ログラス）／日付: 2024-10-09／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: モジュラーモノリスの広まりの経緯をたどり、中規模の系に向き、結合を下げつつ網の遅延や分散の難しさを避ける形と位置づける。万能ではなく、系が育つと配備や拡張の限界が出るので、先の分割に備えてアプリと DB を分けられる状態にしておく（表を更新する区画を 1 つに定めるなど）。
- 使う時: 社内に言葉と出典を説明する時、分割に備えた DB の持ち方を考える時。
- 限界・反対の意見: 整理の記事で、実測は無い。
- 引く語: モジュラモノリス 縦割り 横割り modular monolith vertical slice layers

### AR14 モジュラモノリスで急成長SaaSをスケール - マイクロサービス移行の判断基準

- 原題: モジュラモノリスで急成長SaaSをスケール - マイクロサービス移行の判断基準
- URL: https://zenn.dev/neoai/articles/2b8ee68d99e545
- 言語: 日本語／種別: 事例／書き手: ka10uta（neoAI）／日付: 2026-02-20／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 機能ごとのメモリ消費の偏りで拡張に限界が出たが、顧客環境への配備もあるため全面の分割は見送り、モジュラーモノリスを基本に一部だけを別サービスにした。共有 DB の表結合は将来の分離の妨げになる。
- 使う時: 一部だけ切り出す判断の条件を考える時。
- 限界・反対の意見: 著者自身が、正しかったかはまだ分からないとする。
- 引く語: 判断基準 ハイブリッド リソース偏り selective extraction scaling hybrid

### AR15 8個のマイクロサービスを一つのモノリスへ還元した話

- 原題: 8個のマイクロサービスを一つのモノリスへ還元した話
- URL: https://zenn.dev/kenzan100/articles/c0afc2880baf92
- 言語: 日本語／種別: 事例（戻した例）／書き手: Yuta Okazaki／日付: 2024-12-08／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 開発者より多いサービスができ、境界をまたぐ改修で速度が落ちた。約 6 か月で統合を進め、8 割を 1 つのモノリスに吸収した。新旧の両方に書いて比べる中で、要らない書き込みも見つかった。
- 使う時: 小さなチームで乱立したサービスを畳む時。
- 限界・反対の意見: 小規模の 1 例で、統合後の境界の設計はこれからと書かれている。
- 引く語: 統合 戻した例 小規模チーム consolidation back to monolith small team

### AR16 SmartHRでのモジュラモノリス推進の振り返りと今後

- 原題: SmartHRでのモジュラモノリス推進の振り返りと今後
- URL: https://tech.smarthr.jp/entry/2026/05/18/160311
- 言語: 日本語／種別: 事例／書き手: kure（SmartHR）／日付: 2026-05-18／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 10 年超の労務系の一体のコードに、境界の検査の道具と公開の窓口を入れて、認知の負担を部分的に下げた。開発の手間は増え、業務そのものの複雑さは解けず、技術より組織の方が難しかったとする。
- 使う時: 導入の前に、得られない効果と費用を説明する時。
- 限界・反対の意見: 取り組みは継続中で、効果の定量化は課題と書かれている。
- 引く語: 認知負荷 境界検査 組織 cognitive load Packwerk enabling team HR

### AR17 分散サービスのトランザクションでアンチパターンを設計してしまった話　〜とその改善〜

- 原題: 分散サービスのトランザクションでアンチパターンを設計してしまった話　〜とその改善〜
- URL: https://zenn.dev/finatext/articles/481416ea9afa5c
- 言語: 日本語／種別: 事例（失敗）／書き手: engimeer（Finatext）／日付: 2025-12-16／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: DB の取引を開いたまま別のサービスを呼んだため、深刻な不具合を抱える設計になった（本文の影響の説明は想定の例）。取引の時間は短く保ち、即時の整合が要る物は 1 つのサービスと DB に寄せ、そうでなければ非同期・Outbox・Saga を使う。
- 使う時: サービスを分ける時の整合性の設計の点検。
- 限界・反対の意見: 認証と会員情報の 1 事例である。
- 引く語: 分散トランザクション 補償 distributed transaction saga outbox consistency

### AR18 拡大期のサービスのモジュラモノリス移行を考えたらチーム編成の難しさにぶつかりそうな話

- 原題: 拡大期のサービスのモジュラモノリス移行を考えたらチーム編成の難しさにぶつかりそうな話
- URL: https://zenn.dev/team_soda/articles/87f192a2f3a841
- 言語: 日本語／種別: 会社の技術ブログ／書き手: taumu（SODA）／日付: 2024-03-19／読んだ範囲: 要所／読んだ日: 2027-01-01
- 要点: 機能で区切ったモジュールは、事業の施策の単位と合わず、施策のたびにモジュールをまたぎそうだと分かった。業務の分析（イベントストーミング）で中核の領域に沿って切り直しつつ、チームの割り当ては別に考える必要がある。
- 使う時: モジュールとチームの対応を決める時。
- 限界・反対の意見: 構想の段階の記事で、結果は出ていない。
- 引く語: チーム編成 逆コンウェイ 境界 team topologies inverse Conway domain modeling
