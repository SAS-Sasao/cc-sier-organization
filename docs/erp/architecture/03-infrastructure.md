# 03 — インフラ構成（システム全体構成・仮案）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.2 仮案） |
| 対象 | 使う技術とサービス、外部とのつなぎ方、ファイルのやり取り、データの流れ |
| 位置づけ | [全体図](00-overview.md)を **AWS のサービス単位まで**落としたもの |
| 関連 | [全体像](00-overview.md) / [システム構成](02-system.md) / [ビジネスアーキテクチャ](01-business.md) / [未決事項台帳](../open-questions.md) |

---

## 0. この文書の前提 — 仮置きしたもの

**未決のまま構成を描いています。** 決まるのを待つと何も描けないので、推奨案を仮置きしました。
**下の 7 つが変わると、図は描き直しになります。**

| 仮置き | 置いた内容 | 台帳 | 変わるとどうなるか |
|---|---|---|---|
| クラウド | AWS 一本（Vercel を使わない） | Q-20 | 入口と画面の配信が変わる |
| テナント分離 | 1 つの DB を共有し、行レベルセキュリティで分ける | Q-03 / Q-36 | DB の数・バックアップ単位が変わる |
| イベント配信 | Outbox + EventBridge + SQS | Q-33 / Q-34 | 統合層の作りが変わる |
| 分析基盤 | S3（Iceberg）+ Redshift Serverless | Q-32 | 右下の破線枠が丸ごと変わる |
| 言語 | Python を第一候補 | Q-38 | コンテナの中身が変わる。構成は変わらない |
| 会計 | GrowthNow の中にある | Q-39 | 仕訳ゲートウェイの相手が外部になる |
| 既存アプリの載せ方 | 販売管理・生産管理・HCM を同じ実行基盤・同じ DB に載せた**移行後の形** | Q-30 / Q-37 / Q-02 | 連携だけにとどめるなら、既存アプリは図の外に出て、間にアダプタが入る |

**移行期の部品は描いていません。** 既存アプリを包む層と、移行期限定の CDC（[システム構成](02-system.md) §5）は、この図の外です。

---

## 1. システム全体構成

<!-- diagram:e-01 -->

<svg viewBox="0 0 1412 884" role="img" aria-label="GrowthNow のシステム全体構成（AWS サービスレベルの仮案）。左に利用者と外部システム、入口に CloudFront と WAF、Cognito、Transfer Family、S3 の取込・出力バケット。業務アプリは ECS on Fargate で動き、ALB と自作の API ゲートウェイを通る。統合層にハブサービス、仕訳ゲートウェイ、EventBridge と SQS、Outbox リレー。データは Aurora PostgreSQL に 7 つのスキーマで置き、行レベルセキュリティでテナントを分離する。ファイルは取込ワーカーと出力・外部連携ワーカーが扱う。右に証憑用の S3 Object Lock、横断サービス、未決の分析基盤。データの流れを 13 本の番号つきの線で示している。" style="width:100%;height:auto;min-width:min(100%,1157px);max-width:1412px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="mapiE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker>
  <marker id="mevtE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="mfileE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="manaE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="msqlE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shE1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="16" y="26" font-size="15" font-weight="700" fill="var(--text)">システム全体構成（AWS サービスレベル・仮案）</text>
  <text x="16" y="46" font-size="11" fill="var(--muted)">番号は本文 §2 の「データの流れ」と対応する。破線の箱は未確認・未着手・未決</text>
  <rect x="222" y="60" width="1184" height="762" rx="16" fill="none" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="8 6"/>
  <text x="236" y="80" font-size="11.5" font-weight="700" fill="var(--muted)">AWS（東京リージョンを想定・単一リージョン）</text>
  <rect x="12" y="88" width="184" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="24" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">利用者・外部<tspan font-weight="400" fill="var(--muted)" font-size="10">　</tspan></text>
  <rect x="20" y="119" width="168" height="46" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <circle cx="44" cy="142" r="14" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.6"/><g fill="none" stroke="var(--muted)" stroke-width="1.91" stroke-linecap="round"><circle cx="44" cy="138.3544" r="2.9512"/><path d="M38.6184,148.2496 a5.3816,5.0344 0 0 1 10.7632,0"/></g>
  <text x="66" y="140" font-size="11.5" font-weight="700" fill="var(--text)">利用者</text>
  <text x="66" y="154" font-size="9.5" fill="var(--muted)">ブラウザ</text>
  <rect x="20" y="187" width="168" height="46" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <circle cx="44" cy="210" r="14" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.6"/><g fill="none" stroke="var(--muted)" stroke-width="1.56" stroke-linejoin="round"><path d="M44,203.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="66" y="208" font-size="11.5" font-weight="700" fill="var(--text)">顧客の ID 基盤</text>
  <text x="66" y="222" font-size="9.5" fill="var(--muted)">SAML / OIDC</text>
  <rect x="20" y="250" width="168" height="196" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="30" y="270" font-size="10.5" font-weight="700" fill="var(--text)">API でつなぐ相手</text>
  <circle cx="33" cy="290" r="2.2" fill="var(--muted)"/>
  <text x="41" y="294" font-size="10" fill="var(--text)">決済代行</text>
  <circle cx="33" cy="312" r="2.2" fill="var(--muted)"/>
  <text x="41" y="316" font-size="10" fill="var(--text)">電子インボイス（Peppol）</text>
  <circle cx="33" cy="334" r="2.2" fill="var(--muted)"/>
  <text x="41" y="338" font-size="10" fill="var(--text)">行政の電子申請（将来）</text>
  <circle cx="33" cy="356" r="2.2" fill="var(--muted)"/>
  <text x="41" y="360" font-size="10" fill="var(--text)">銀行 API（将来）</text>
  <rect x="20" y="560" width="168" height="188" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="30" y="580" font-size="10.5" font-weight="700" fill="var(--text)">ファイルでつなぐ相手</text>
  <circle cx="33" cy="600" r="2.2" fill="var(--muted)"/>
  <text x="41" y="604" font-size="10" fill="var(--text)">顧客の現行システム（移行）</text>
  <circle cx="33" cy="622" r="2.2" fill="var(--muted)"/>
  <text x="41" y="626" font-size="10" fill="var(--text)">銀行（振込・入金明細）</text>
  <circle cx="33" cy="644" r="2.2" fill="var(--muted)"/>
  <text x="41" y="648" font-size="10" fill="var(--text)">行政（e-Tax・eLTAX・e-Gov）</text>
  <circle cx="33" cy="666" r="2.2" fill="var(--muted)"/>
  <text x="41" y="670" font-size="10" fill="var(--text)">会計事務所（仕訳）</text>
  <circle cx="33" cy="688" r="2.2" fill="var(--muted)"/>
  <text x="41" y="692" font-size="10" fill="var(--text)">取引先（EDI）</text>
  <rect x="228" y="88" width="188" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="240" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">入口<tspan font-weight="400" fill="var(--muted)" font-size="10">　VPC の外</tspan></text>
  <path d="M253,119.0 H391 L404,142.0 L391,165.0 H253 L240,142.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322.0" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">CloudFront + AWS WAF</text>
  <text x="322.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">画面の配信・防御</text>
  <circle cx="399" cy="122.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="240" y="187.0" width="164" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322.0" y="208" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Amazon Cognito</text>
  <text x="322.0" y="221" text-anchor="middle" font-size="9.5" fill="var(--muted)">利用者認証・企業 SSO</text>
  <circle cx="399" cy="190.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M253,583.0 H391 L404,606.0 L391,629.0 H253 L240,606.0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="322.0" y="604" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">AWS Transfer Family</text>
  <text x="322.0" y="617" text-anchor="middle" font-size="9.5" fill="var(--muted)">SFTP の受け口</text>
  <circle cx="399" cy="586.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240,652.0 a82.0,9 0 0 1 164,0 l-14.8,28 a67.2,7.6 0 0 1 -134.5,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/><ellipse cx="322.0" cy="652.0" rx="82.0" ry="9" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="322.0" y="679" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 取込バケット</text>
  <circle cx="399" cy="646.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240,708.0 a82.0,9 0 0 1 164,0 l-14.8,28 a67.2,7.6 0 0 1 -134.5,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/><ellipse cx="322.0" cy="708.0" rx="82.0" ry="9" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="322.0" y="735" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 出力バケット</text>
  <circle cx="399" cy="702.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="322" y="284" text-anchor="middle" font-size="9.5" fill="var(--muted)">画面の静的ファイルは</text>
  <text x="322" y="298" text-anchor="middle" font-size="9.5" fill="var(--muted)">S3 から CloudFront で配信</text>
  <rect x="440" y="88" width="390" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">業務アプリ<tspan font-weight="400" fill="var(--muted)" font-size="10">　ECS on Fargate</tspan></text>
  <rect x="450" y="119.0" width="106" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="503.0" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ALB</text>
  <text x="503.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">負荷分散</text>
  <circle cx="551" cy="122.0" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="450" y="323.0" width="106" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="503.0" y="344" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">NAT Gateway</text>
  <text x="503.0" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">外向きの通信</text>
  <circle cx="551" cy="326.0" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <path d="M585,119.0 H805 L818,142.0 L805,165.0 H585 L572,142.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="695.0" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">API ゲートウェイ（自作の薄い層）</text>
  <text x="695.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">認証の検証・テナント確定・監査・計測</text>
  <circle cx="813" cy="122.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,187.0 H680 A10,10 0 0 1 690,197.0 V223.0 A10,10 0 0 1 680,233.0 H582 A10,10 0 0 1 572,223.0 V197.0 A10,10 0 0 1 582,187.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M572,201.0 H690" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="592" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="631.0" y="215" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="631.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">Python・ベータ版</text>
  <circle cx="685" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,187.0 H808 A10,10 0 0 1 818,197.0 V223.0 A10,10 0 0 1 808,233.0 H710 A10,10 0 0 1 700,223.0 V197.0 A10,10 0 0 1 710,187.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M700,201.0 H818" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="720" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="759.0" y="215" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="759.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">PoC・言語未確認</text>
  <circle cx="813" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,255.0 H680 A10,10 0 0 1 690,265.0 V291.0 A10,10 0 0 1 680,301.0 H582 A10,10 0 0 1 572,291.0 V265.0 A10,10 0 0 1 582,255.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M572,269.0 H690" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="262.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="592" cy="262.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="631.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="631.0" y="296" text-anchor="middle" font-size="9.5" fill="var(--muted)">ほぼ完成・言語未確認</text>
  <circle cx="685" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,255.0 H808 A10,10 0 0 1 818,265.0 V291.0 A10,10 0 0 1 808,301.0 H710 A10,10 0 0 1 700,291.0 V265.0 A10,10 0 0 1 710,255.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M700,269.0 H818" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="262.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="720" cy="262.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="759.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="759.0" y="296" text-anchor="middle" font-size="9.5" fill="var(--muted)">有無が未確認 Q-39</text>
  <circle cx="813" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,323.0 H680 A10,10 0 0 1 690,333.0 V359.0 A10,10 0 0 1 680,369.0 H582 A10,10 0 0 1 572,359.0 V333.0 A10,10 0 0 1 582,323.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M572,337.0 H690" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="330.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="592" cy="330.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="631.0" y="351" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="631.0" y="364" text-anchor="middle" font-size="9.5" fill="var(--muted)">有無が未確認 Q-31</text>
  <circle cx="685" cy="326.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,323.0 H808 A10,10 0 0 1 818,333.0 V359.0 A10,10 0 0 1 808,369.0 H710 A10,10 0 0 1 700,359.0 V333.0 A10,10 0 0 1 710,323.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><path d="M700,337.0 H818" stroke="var(--accent)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="330.5" r="2.4" fill="var(--accent)" opacity=".7"/><circle cx="720" cy="330.5" r="2.4" fill="var(--accent)" opacity=".45"/>
  <text x="759.0" y="351" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">拡張・AI</text>
  <text x="759.0" y="364" text-anchor="middle" font-size="9.5" fill="var(--muted)">顧客改修・エージェント</text>
  <circle cx="813" cy="326.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="700" y="391" width="118" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <circle cx="813" cy="394" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="759" y="411" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--text)">AWS Lambda（拡張実行）</text>
  <text x="759" y="426" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--text)">Amazon Bedrock（AI）</text>
  <rect x="846" y="88" width="214" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="858" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">統合（連携層）<tspan font-weight="400" fill="var(--muted)" font-size="10">　</tspan></text>
  <path d="M872,187.0 H1038 A10,10 0 0 1 1048,197.0 V223.0 A10,10 0 0 1 1038,233.0 H872 A10,10 0 0 1 862,223.0 V197.0 A10,10 0 0 1 872,187.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><path d="M862,201.0 H1048" stroke="var(--accent)" stroke-width="1.2" opacity=".55"/><circle cx="873" cy="194.5" r="2.4" fill="var(--accent)" opacity=".7"/><circle cx="882" cy="194.5" r="2.4" fill="var(--accent)" opacity=".45"/>
  <text x="955.0" y="215" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="955.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">共通マスタの正本・採番</text>
  <circle cx="1043" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M875,255.0 H1035 L1048,278.0 L1035,301.0 H875 L862,278.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="955.0" y="276" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="955.0" y="289" text-anchor="middle" font-size="9.5" fill="var(--muted)">仕訳の唯一の経路</text>
  <circle cx="1043" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="870" y="315.0" width="178" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.1" opacity=".55"/><rect x="866" y="319.0" width="178" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.1" opacity=".55"/><rect x="862" y="323.0" width="178" height="46" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="955.0" y="344" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">EventBridge → SQS</text>
  <text x="955.0" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">イベントバス・購読ごとのキュー</text>
  <circle cx="1043" cy="326.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="862" y="391.0" width="186" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="955.0" y="412" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Outbox リレー</text>
  <text x="955.0" y="425" text-anchor="middle" font-size="9.5" fill="var(--muted)">未送信イベントを取り出して送る</text>
  <circle cx="1043" cy="394.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="440" y="454" width="620" height="152" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="473" font-size="11.5" font-weight="700" fill="var(--accent2)">データ<tspan font-weight="400" fill="var(--muted)" font-size="10">　隔離サブネット。すべてのサービスが接続し、スキーマごとに所有者を分ける</tspan></text>
  <path d="M572,493 a238.0,11 0 0 1 476,0 v94 a238.0,11 0 0 1 -476,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="810.0" cy="493" rx="238.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <circle cx="1043" cy="493" r="5" fill="var(--ng)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="810" y="524" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">Amazon Aurora PostgreSQL</text>
  <text x="810" y="541" text-anchor="middle" font-size="10" fill="var(--muted)">書き込み 1 + 読み取り 1（複数 AZ）／行レベルセキュリティでテナントを分離</text>
  <rect x="583" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="613" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">hub</text>
  <rect x="648" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="678" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">sales</text>
  <rect x="713" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="743" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">production</text>
  <rect x="778" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="808" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">hcm</text>
  <rect x="843" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="873" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">accounting</text>
  <rect x="908" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="938" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">integration</text>
  <rect x="973" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1003" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">ext</text>
  <text x="506" y="561" text-anchor="middle" font-size="9.5" fill="var(--muted)">スキーマ</text>
  <text x="506" y="575" text-anchor="middle" font-size="9.5" fill="var(--muted)">（7 つ・仮）</text>
  <rect x="440" y="614" width="620" height="140" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="633" font-size="11.5" font-weight="700" fill="var(--accent2)">ワーカー<tspan font-weight="400" fill="var(--muted)" font-size="10">　ECS on Fargate</tspan></text>
  <rect x="572" y="643.0" width="180" height="46" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="662.0" y="664" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="662.0" y="677" text-anchor="middle" font-size="9.5" fill="var(--muted)">件数・合計を照合して登録</text>
  <circle cx="747" cy="646.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="868" y="643.0" width="180" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="958.0" y="664" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ジョブワーカー</text>
  <text x="958.0" y="677" text-anchor="middle" font-size="9.5" fill="var(--muted)">締め・集計などの非同期処理</text>
  <circle cx="1043" cy="646.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="700" y="699.0" width="210" height="46" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="805.0" y="720" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">出力・外部連携ワーカー</text>
  <text x="805.0" y="733" text-anchor="middle" font-size="9.5" fill="var(--muted)">ファイル生成・外部 API 呼び出し</text>
  <circle cx="905" cy="702.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="1076" y="88" width="324" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1088" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">保存・横断・分析<tspan font-weight="400" fill="var(--muted)" font-size="10">　</tspan></text>
  <path d="M1092,128.0 a148.0,9 0 0 1 296,0 l-26.6,28 a121.4,7.6 0 0 1 -242.7,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="1240.0" cy="128.0" rx="148.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="1240.0" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">S3 証憑・帳票バケット（Object Lock）</text>
  <circle cx="1383" cy="122.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="1088" y="176" width="300" height="270" rx="10" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="1100" y="196" font-size="10.5" font-weight="700" fill="var(--text)">横断（全体にかかる）</text>
  <rect x="1098" y="206" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS CloudTrail</text>
  <text x="1166" y="241" text-anchor="middle" font-size="9.5" fill="var(--muted)">操作の記録</text>
  <rect x="1242" y="206" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon CloudWatch</text>
  <text x="1310" y="241" text-anchor="middle" font-size="9.5" fill="var(--muted)">監視・ログ</text>
  <rect x="1098" y="264" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS KMS</text>
  <text x="1166" y="299" text-anchor="middle" font-size="9.5" fill="var(--muted)">暗号鍵</text>
  <rect x="1242" y="264" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Secrets Manager</text>
  <text x="1310" y="299" text-anchor="middle" font-size="9.5" fill="var(--muted)">接続情報</text>
  <rect x="1098" y="322" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="342" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS Backup</text>
  <text x="1166" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">復元は全テナント単位</text>
  <rect x="1242" y="322" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="342" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon GuardDuty</text>
  <text x="1310" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">脅威の検知</text>
  <rect x="1098" y="380" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="400" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">EventBridge Scheduler</text>
  <text x="1166" y="415" text-anchor="middle" font-size="9.5" fill="var(--muted)">定期ジョブの起動</text>
  <rect x="1242" y="380" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="400" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon SES</text>
  <text x="1310" y="415" text-anchor="middle" font-size="9.5" fill="var(--muted)">メール送信</text>
  <rect x="1088" y="462" width="300" height="284" rx="10" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 5"/>
  <text x="1100" y="482" font-size="10.5" font-weight="700" fill="var(--info)">分析基盤（Q-32 未決）</text>
  <path d="M1100,506.0 a138.0,9 0 0 1 276,0 l-24.8,28 a113.2,7.6 0 0 1 -226.3,0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/><ellipse cx="1238.0" cy="506.0" rx="138.0" ry="9" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="1238.0" y="533" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">S3 データレイク（Iceberg）＋ AWS Glue</text>
  <circle cx="1371" cy="500.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1100,587.0 a138.0,11 0 0 1 276,0 v46 a138.0,11 0 0 1 -276,0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/><ellipse cx="1238.0" cy="587.0" rx="138.0" ry="11" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="1238.0" y="623" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Amazon Redshift Serverless</text>
  <text x="1238.0" y="636" text-anchor="middle" font-size="9.5" fill="var(--muted)">集計済みのデータ</text>
  <circle cx="1371" cy="579.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M1238,545 L1238,573" fill="none" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4" marker-end="url(#manaE1)"/>
  <text x="1238" y="676" text-anchor="middle" font-size="10" fill="var(--text)">組み込み分析の画面は</text>
  <text x="1238" y="692" text-anchor="middle" font-size="10" fill="var(--text)">API ゲートウェイ経由でここを照会する</text>
  <text x="1238" y="718" text-anchor="middle" font-size="9.5" fill="var(--muted)">BI ツールを別に持たない前提</text>
  <path d="M190,142 L238,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="214" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">1</text>
  <path d="M190,210 L238,210" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="214" cy="210" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="213.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">2</text>
  <path d="M406,142 L448,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="427" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="427" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">3</text>
  <path d="M558,142 L570,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M695,167 L695,183" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M820,210 L860,210" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="840" cy="210" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="840" y="213.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">4</text>
  <path d="M631,371 L631,480" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <circle cx="631" cy="436" r="10" fill="var(--muted)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="631" y="439.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">5</text>
  <path d="M955,480 L955,439" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <circle cx="955" cy="460" r="10" fill="var(--accent2)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="955" y="463.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">6</text>
  <path d="M955,389 L955,371" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <path d="M955,313 L955,303" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <path d="M860,278 L820,278" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="840" cy="278" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="840" y="281.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">7</text>
  <path d="M759,371 L759,389" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M190,606 L238,606" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="214" cy="606" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="609.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">8</text>
  <path d="M322,631 L322,641" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M406,666 L570,666" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="492" cy="666" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="492" y="669.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">9</text>
  <path d="M662,641 L662,600" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M958,641 L958,600" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)" marker-start="url(#msqlE1)"/>
  <path d="M810,600 L810,697" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M698,722 L406,722" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="556" cy="722" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="556" y="725.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">10</text>
  <path d="M238,722 L190,722" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M448,346 L190,346" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="214" cy="346" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="349.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">11</text>
  <path d="M820,142 L1090,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="955" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="955" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">12</text>
  <path d="M1050,520 L1098,520" fill="none" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4" marker-end="url(#manaE1)"/>
  <circle cx="1070" cy="520" r="10" fill="var(--info)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="1070" y="523.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">13</text>
  <rect x="12" y="770" width="1388" height="44" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="28" y="797" font-size="11.5" font-weight="700" fill="var(--accent2)">開発・リリース</text>
  <rect x="140" y="779" width="160" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="220.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">GitHub（原本）</text>
  <rect x="330" y="779" width="260" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="460.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">GitHub Actions（OIDC で AWS に入る）</text>
  <path d="M304,792 L326,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <rect x="620" y="779" width="230" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="735.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">Amazon ECR（コンテナイメージ）</text>
  <path d="M594,792 L616,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <rect x="880" y="779" width="190" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="975.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">ECS on Fargate へ配置</text>
  <path d="M854,792 L876,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <text x="1100" y="796" font-size="10.5" fill="var(--muted)">構成のコード化（IaC）の方式は未決</text>
  <path d="M16,848 L50,848" stroke="var(--accent)" stroke-width="2.0"/>
  <text x="58" y="852" font-size="10.5" fill="var(--text)">同期 API（HTTPS）</text>
  <path d="M206.5,848 L240.5,848" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4"/>
  <text x="248.5" y="852" font-size="10.5" fill="var(--text)">非同期イベント</text>
  <path d="M334.0,848 L368.0,848" stroke="var(--warn)" stroke-width="2.8"/>
  <text x="376.0" y="852" font-size="10.5" fill="var(--text)">ファイル</text>
  <path d="M430.0,848 L464.0,848" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4"/>
  <text x="472.0" y="852" font-size="10.5" fill="var(--text)">分析への抽出</text>
  <path d="M547.0,848 L581.0,848" stroke="var(--muted)" stroke-width="1.5"/>
  <text x="589.0" y="852" font-size="10.5" fill="var(--text)">SQL</text>
  <text x="652.5" y="852" font-size="10.5" font-weight="700" fill="var(--muted)">右上の点 = 置き場所</text>
  <circle cx="784.5" cy="848" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="794.5" y="852" font-size="10.5" fill="var(--text)">公開サブネット</text>
  <circle cx="884.0" cy="848" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="894.0" y="852" font-size="10.5" fill="var(--text)">プライベートサブネット</text>
  <circle cx="1025.5" cy="848" r="5" fill="var(--ng)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="1035.5" y="852" font-size="10.5" fill="var(--text)">隔離サブネット</text>
  <circle cx="1125.0" cy="848" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="1135.0" y="852" font-size="10.5" fill="var(--text)">VPC の外</text>
</svg>

<!-- /diagram:e-01 -->

**細かい図なので、右上の「拡大」で開いて見てください。**

### 1.1 読み方

| 見るところ | 意味 |
|---|---|
| **列** | 左から、利用者・外部 → 入口 → 業務アプリ → 統合 → 保存・分析。データは左から右へ入り、ファイルは下段を通る |
| **線の種類** | 青の実線＝同期 API ／ 紫の破線＝非同期イベント ／ 橙の太線＝ファイル ／ 水色の点線＝分析への抽出 |
| **箱の右上の点** | 置き場所。橙＝公開サブネット ／ 青＝プライベートサブネット ／ 赤＝隔離サブネット ／ 白抜き＝VPC の外（AWS が運用する） |
| **破線の箱** | 未確認・未着手・未決 |

### 1.2 この構成で仮に置いていること

**決定ではありません。** 図を描くために置いた前提です。

| # | 置いたこと | 理由 | 依存する未決 |
|---|---|---|---|
| 1 | **サーバ（EC2）を 1 台も持たない** | ホスト OS の更新を自分の仕事にしない（**コンテナイメージの中の更新は残る**）。@8,000 円/月では運用対象の数がそのまま粗利を削る | — |
| 2 | **入口は画面・API とファイルの 2 系統だけ** | 入口が増えるほど、認証・監査・課金計測の取りこぼしが増える | — |
| 3 | **ファイルは必ず S3 に一度置く** | 受け取った原本を残し、取込の失敗をやり直せるようにする | — |
| 4 | **DB は 1 つ。スキーマで所有者を分ける** | 伝票登録とマスタ整合の検査を同じトランザクションでできる（[システム構成](02-system.md) §3） | Q-03 / Q-36 / Q-30 |
| 5 | **分析だけは最初から外に出す** | 会計データは消せず増え続けるので、後から剥がすのが最も高くつく | Q-32 |

---

## 2. データの流れ（13 本）

図の番号と対応します。

| # | 経路 | 方式・形式 | 流れるもの |
|---|---|---|---|
| 1 | 利用者 → CloudFront + WAF | HTTPS | 画面の表示、API 呼び出し |
| 2 | 顧客の ID 基盤 ⇔ Cognito | SAML 2.0 / OIDC | 企業のアカウントでのサインイン |
| 3 | CloudFront → ALB → API ゲートウェイ → 業務アプリ | HTTPS・JSON | 画面からの照会と更新。**ここでテナントを確定する** |
| 4 | 業務アプリ ⇔ ハブサービス | 内部 API・JSON | 採番、マスタの登録・更新。**照会は当面、`hub` スキーマを読み取り専用で直接読む**（[システム構成](02-system.md) §3 の配信方式 段階 1）。どちらの経路でも基準日を付ける（**直接読む経路でそれを強制する手段は未定**） |
| 5 | 業務アプリ → Aurora | SQL | 業務データの更新。**送るイベントも同じトランザクションで書く** |
| 6 | Aurora → Outbox リレー → EventBridge → SQS | JSON イベント | 受注確定・出荷確定・給与確定などの「確定した事実」 |
| 7 | 仕訳ゲートウェイ → 会計 | 内部 API・JSON | 仕訳。**会計へ書く経路はここだけ** |
| 8 | ファイルの相手 → Transfer Family → S3 取込バケット | SFTP | 移行データ、取引先からの受発注（入金明細は画面から上げる。下の表） |
| 9 | S3 取込バケット → 取込ワーカー → Aurora | ファイル読み込み → SQL | **件数と合計を照合してから**登録する |
| 10 | Aurora → 出力・外部連携ワーカー → S3 出力バケット → 相手 | ファイル | 振込データ、仕訳データ、行政への提出ファイル |
| 11 | 出力・外部連携ワーカー ⇔ NAT Gateway ⇔ API の相手 | HTTPS | 決済、電子インボイスの送受信（行政の電子申請と銀行の API 接続は将来） |
| 12 | 業務アプリ → S3 証憑・帳票バケット | HTTPS（AWS の API） | 請求書・領収書などの証憑、発行した帳票。**利用者はアプリ経由で上げ下ろしする**（ブラウザと S3 を直接つなぐかは未定） |
| 13 | Aurora → S3 データレイク → Redshift Serverless | 抽出（**方式は未決**） | 分析用のデータ |

> **図に線を引いていない経路が 4 つあります。** 線が増えると読めなくなるため、表で補います。
>
> | 経路 | 中身 |
> |---|---|
> | SQS → 各業務アプリ | イベントを受け取るのは仕訳ゲートウェイだけではない（在庫引当など） |
> | ハブサービス・ワーカー → Aurora | すべてのサービスが Aurora に接続する |
> | 画面 → S3 取込バケット / S3 出力バケット | SFTP を使わず、画面から上げ下ろしする経路（入金明細・仕訳データなど）。1 と同じ入口を通り、アプリが S3 に置く |
> | 外部からの通知（Webhook）→ ALB | 決済などの相手から呼ばれる経路。1 と同じ入口を通す |

---

## 3. 外部とのつなぎ方と、ファイルのやり取り

[プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)の外部 IF（B1〜B11）を、上の構成のどこで受けるかに割り当てました。

**ファイル形式の列は想定です。** 各制度・各機関の仕様書を確認していません（§9-3）。**「いつから」の列も案で、合意していません。**

| ID | 相手 | 向き | つなぎ方 | ファイル形式（想定） | 受け口 | いつから |
|---|---|---|---|---|---|---|
| B1 | 銀行（振込） | 出 | 振込ファイルを出力し、**利用者が自分でネットバンキングへ上げる** | 全銀フォーマット（固定長テキスト） | S3 出力バケット | 段階 2 |
| B1 | 銀行（入金明細） | 入 | 明細ファイルを画面から上げる | 全銀フォーマット / CSV | S3 取込バケット | 段階 2 |
| B2 | 電子インボイス | 双方向 | **接続事業者の API を呼ぶ**（自社では接続点にならない） | JP PINT（XML） | 出力・外部連携ワーカー | 段階 3（対応水準は Q-04） |
| B3 | 電子帳簿保存法 | 保存 | — | PDF・画像・XML | S3 証憑・帳票バケット | 段階 2（対応水準は Q-04。**Object Lock で保存要件を満たせるかは未確認**） |
| B4 | e-Tax / eLTAX | 出 | 提出用ファイルを出力し、利用者が提出する | 各システムの取込形式（CSV / XML） | S3 出力バケット | 段階 3 |
| B5 | e-Gov | 出 | 同上。API 接続は後回し | 同上 | S3 出力バケット | 段階 3 |
| B6 | 会計事務所・税理士 | 双方向 | 仕訳データの出力と取込 | CSV | S3 取込 / 出力バケット | 段階 2 |
| B7 | 販売・購買 EDI | 双方向 | **未確認**。SFTP を仮に置いたが、業種の標準手順に従う | 業種ごとの標準 | Transfer Family | **未定** |
| B8 | 決済 | 双方向 | 決済代行の API と通知 | JSON | ALB / NAT Gateway | **未定** |
| B9 | 現行システムからの移行 | 入 | 抽出ファイルを SFTP か画面で受ける | CSV / データベースの書き出し | Transfer Family / S3 取込バケット | 段階 2（段階 1 では試験データを S3 に直接置く） |
| B10 | 企業の ID 基盤 | 入 | SAML 2.0 / OIDC | — | Cognito | 段階 2 |
| B11 | GitHub | 入 | GitHub Actions から OIDC で AWS に入る | コンテナイメージ | ECR | 段階 1 |

### 3.1 最初は「人が運ぶ」で始める

**B1・B4・B5 は、相手のシステムに直接つながない形から始めます。** GrowthNow はファイルを作るところまでを受け持ち、
銀行や行政への提出は利用者が行います。

| | 直接つなぐ | **ファイルを作って人が運ぶ** |
|---|---|---|
| 相手ごとの接続契約・審査 | 要る | **要らない** |
| 障害時の切り分け | 相手との間で難しい | 手元のファイルを見れば分かる |
| 利用者の手間 | 無い | 1 回の上げ下ろしが残る |

[ビジネスアーキテクチャ](01-business.md) §1 の「二重入力をなくす」には反しません。打ち直しは無くなり、**残るのはファイルを 1 つ運ぶ操作だけ**です。

### 3.2 ファイル取込で守ること

| # | 決まり | 破るとどうなる |
|---|---|---|
| 1 | **受け取った原本を S3 に残す**（上書きしない） | 取込の不具合を後から検証できない |
| 2 | **件数と合計金額を照合してから登録する** | 途中で切れたファイルが気づかれずに入る |
| 3 | **同じファイルを 2 回入れても結果が変わらない**ようにする | 再実行のたびに二重登録が起きる |
| 4 | **1 ファイルは全部入るか、全部入らないか** | 半分だけ入った状態が残り、手で直すことになる |
| 5 | 取込の結果（成功・失敗・件数）を**利用者に返す** | 入ったかどうかを問い合わせる仕事が生まれる |

---

## 4. 使う技術 — OS / ミドルウェア / ソフトウェア

**ホストの OS は持ちません。** 持つのはコンテナイメージの中身（土台の Linux・ミドルウェア・載せるもの）で、
**イメージの中の更新は自分の仕事として残ります。**

| 部品 | 動かす場所 | OS | ミドルウェア・実行環境 | 載せるもの |
|---|---|---|---|---|
| 画面 | S3 + CloudFront | 持たない | — | 画面のプログラム（TypeScript。**枠組みは未決**） |
| API ゲートウェイ（自作） | ECS on Fargate | コンテナ内の Linux（**土台のイメージは未決**） | Python 3 系 + ASGI サーバ | 認証の検証、テナント確定、監査、利用量の計測 |
| 販売管理 | ECS on Fargate | 同上 | Python 3 系（**既存。枠組みは未確認**） | 既存のベータ版 |
| 生産管理 / HCM / 会計 / 店舗管理 | ECS on Fargate | 同上 | **Python か Java（既存の言語が未確認）** | 既存または新規 |
| ハブサービス / 仕訳ゲートウェイ / 各ワーカー | ECS on Fargate | 同上 | Python 3 系 | 新規 |
| 拡張の実行 | AWS Lambda | 持たない | Lambda の実行環境（Python） | 顧客が定義した処理。**時間制限とテナント別の上限をかける** |
| AI エージェント | Amazon Bedrock を呼ぶ | 持たない | — | エージェントの定義。**使うモデルは未決** |
| データベース | Aurora PostgreSQL | 持たない | PostgreSQL 互換（**版は未決**） | スキーマ 7 つ、行レベルセキュリティの定義 |
| イベント | EventBridge / SQS | 持たない | — | イベントの定義（JSON） |
| 分析 | S3 / Glue / Redshift Serverless | 持たない | Apache Iceberg / SQL | 変換の定義（**道具は未決**） |
| リリース | GitHub Actions | GitHub が用意する実行環境 | Docker | ワークフロー |

### 4.1 スキーマの割り当て（仮）

| スキーマ | 持ち主 | 中身 | 他からの扱い |
|---|---|---|---|
| `hub` | ハブサービス | 取引先・品目・組織・従業員、コードの対応、伝票どうしの連結、**共通トランザクション（在庫の移動と残高。範囲は Q-40）** | 読み取り専用で直接参照。書き込みは API 経由 |
| `sales` | 販売管理 | 見積・受注・出荷・請求 | 触らない |
| `production` | 生産管理 | 製造指示・実績 | 触らない |
| `hcm` | HCM | 人事・勤怠・給与・評価 | 触らない |
| `accounting` | 会計 | 仕訳・元帳・会計期間 | 触らない。**書くのは仕訳ゲートウェイ経由のみ** |
| `integration` | 統合層 | 送信待ちイベント（Outbox）、ジョブテーブル、取込の履歴 | 各アプリは自分のイベントを書くだけ |
| `ext` | 拡張機構 | 顧客が足した項目 | 本体のテーブルに列を足さない |

- **在庫は仮に `hub` へ置きました。** 販売・生産・店舗の 3 つが見るため、1 つのアプリの中には置けません（D-09 / [全体像](00-overview.md) §3）。
  どのトランザクションまで共通側に上げるかは Q-40 で決まります
- **在庫を `hub` に置くと、在庫の引当は受注登録と別のトランザクションになります。** どのサービスが引当を行うかは Q-40 と合わせて決めます
- **スキーマの呼び名は文書間で揃っていません。** 全体図は `mdm` / `ods` / `integration`、[システム構成](02-system.md)は `hub`。本書は後者に合わせました

**全テーブルに `tenant_id` を持たせ、行レベルセキュリティで絞ります。** 既存アプリのテーブルに
`tenant_id` があるかは未確認です（Q-35）。

---

## 5. AWS のサービス一覧

「段階」は §7 の 3 段階です。**1 = 最小（PoC）／ 2 = 検証 ／ 3 = 本番**。

| 区分 | サービス | 役割 | 置き場所 | 段階 |
|---|---|---|---|---|
| 入口 | Amazon Route 53 | 名前解決 | VPC の外 | 2 |
| 入口 | Amazon CloudFront | 画面の配信、API の前段 | VPC の外 | 2 |
| 入口 | AWS WAF | 不正なアクセスの遮断 | VPC の外 | 3 |
| 入口 | Amazon Cognito | 利用者認証、企業 SSO | VPC の外 | 2 |
| 入口 | Application Load Balancer | コンテナへの振り分け | 公開サブネット | **1** |
| 入口 | AWS Transfer Family | SFTP の受け口 | VPC の外 | 2 |
| 実行 | Amazon ECS on AWS Fargate | 業務アプリ・統合・ワーカー | プライベートサブネット（**段階 1 だけ公開サブネット**） | **1** |
| 実行 | Amazon ECR | コンテナイメージの置き場 | VPC の外 | **1** |
| 実行 | AWS Lambda | 顧客の拡張の実行 | VPC の外 | 3 |
| 実行 | Amazon Bedrock | 生成 AI の呼び出し | VPC の外 | 3 |
| データ | Amazon Aurora PostgreSQL | 業務データとマスタ | 隔離サブネット | **1**（最小は単一 AZ の RDS でよい） |
| データ | Amazon S3 | 取込・出力・証憑・データレイク | VPC の外 | **1**（最小は 1 本） |
| データ | S3 Object Lock | 証憑を消せない形で保存 | — | 2 |
| 統合 | Amazon EventBridge | イベントの配り先を決める | VPC の外 | 2 |
| 統合 | Amazon SQS | イベントの受け手ごとのキュー、失敗の退避（**ジョブには使わない**） | VPC の外 | 2 |
| 統合 | Amazon EventBridge Scheduler | 定期ジョブの起動 | VPC の外 | 2 |
| 分析 | AWS Glue | データレイクの目録と変換 | VPC の外 | 3 |
| 分析 | Amazon Redshift Serverless | 集計済みデータの照会 | プライベートサブネット | 3 |
| 通信 | NAT Gateway | 外部 API を呼ぶ出口 | 公開サブネット | 2 |
| 通信 | VPC エンドポイント | S3 などへ外に出ずにつなぐ | プライベートサブネット | 2 |
| 横断 | AWS CloudTrail | AWS 上の操作の記録 | — | 2 |
| 横断 | Amazon CloudWatch | 監視・ログ・警報 | — | **1** |
| 横断 | AWS KMS | 暗号鍵 | — | 2 |
| 横断 | AWS Secrets Manager | DB の接続情報 | — | **1** |
| 横断 | AWS Backup | バックアップと復元 | — | 2 |
| 横断 | Amazon GuardDuty | 脅威の検知 | — | 3 |
| 横断 | Amazon SES | メールの送信 | — | 2 |
| 横断 | AWS Organizations / IAM Identity Center | アカウントの分離と入り方 | — | 2 |

**段階 1 で使うのは 7 つです**（ALB / ECS on Fargate / ECR / PostgreSQL / S3 / CloudWatch / Secrets Manager）。
ここで確かめるのは 1 点、**行レベルセキュリティでテナントが本当に分かれるか**です。

**段階 1 だけは、コンテナを公開サブネットに置いてパブリック IP を付けます。** プライベートサブネットのコンテナが
ECR からイメージを取るには NAT Gateway か VPC エンドポイントが要り、どちらも段階 2 に回しているためです。
ALB からの通信だけを受ける設定にし、段階 2 でプライベートサブネットへ移します。

### 5.1 キューとイベントの使い分け

| 用途 | 使うもの | 理由 |
|---|---|---|
| ジョブ（締め・集計・取込の実行待ち） | **PostgreSQL のジョブテーブル**（`integration` スキーマ） | [システム構成](02-system.md) §3 のとおり。テナントごとの順番の制御を自分で書ける |
| モジュール間のイベント | Outbox → EventBridge → SQS（**仮置き。Q-34**） | 失敗の退避と再送を自作しないため |

**イベントも PostgreSQL だけで済ませる案とは比べていません**（§8）。

---

## 6. ネットワークとアカウント

### 6.1 ネットワーク

| 区画 | 置くもの | 外との通信 |
|---|---|---|
| 公開サブネット | ALB、NAT Gateway | 外から入れる |
| プライベートサブネット | コンテナ（業務アプリ・統合・ワーカー）、Redshift Serverless（段階 3） | 外からは入れない。外へは NAT Gateway 経由 |
| 隔離サブネット | Aurora | **外と通信しない**。コンテナからのみ |

複数の AZ にまたがって同じ区画を作ります。S3 など AWS のサービスへは VPC エンドポイントでつなぎ、
NAT Gateway を通る通信を外部 API の呼び出しだけに絞ります。

段階 1 だけは、コンテナも公開サブネットに置きます（§5）。

ALB は公開サブネットに置くため、**CloudFront を通らない直接のアクセスを塞ぐ設定**が別に要ります（方法は未確認）。

### 6.2 アカウント

| アカウント | 用途 | 段階 |
|---|---|---|
| 開発 | 日々の開発と PoC | 1 |
| 検証 | 本番と同じ構成での確認 | 2 |
| 本番 | 顧客のデータ | 3 |
| ログ保管 | 操作の記録を別の場所に集める | 2 |

**本番のデータを開発に持ち込まない**ために分けます。開発者が本番アカウントに常時入れる形にはしません。

---

## 7. クラウド配置の方針 — AWS 一本化を推奨

`cloud-engineer` の結論です。

| | 推奨 |
|---|---|
| 配置 | **AWS 一本化。** Vercel は画面層の高速反復が明確に必要になった時点で再検討 |
| テナント分離 | **インフラ層（RLS）で強制し、アプリ層はそれに乗る。** ベースはプール方式 |
| 最初の一歩 | **「RLS によるテナント分離 PoC」。インフラ選択より先に検証する価値がある** |

理由は 3 つです。①会計・監査証跡を持つ基幹は、法令対応機能（WORM・RLS・CloudTrail）が
ネイティブで揃う側に置くべき。Vercel 単独では DB・WORM ストレージ・テナント別ジョブ分離の
いずれも満たせず、**AWS 相当を外付けすることになって併用の利点が消える**。
②本リポジトリに **Vercel の標準が 0 件**で、1 月のスケジュールへの影響が大きい。
③Python / Java はいずれも AWS との親和性が高い。

> **@8,000 円/月で成立するかは未試算です。** 言えるのは構造だけで、
> AWS は固定費を 18 万ライセンスで希釈できる可能性がある一方、
> Vercel の使用量課金はトラフィック増で跳ねやすい、という理解にとどまります（**出典未確認**）。

<details>
<summary>詳細: バックアップ・復元で「できないこと」</summary>

プール方式を選ぶと、**構造的にできないことがあります**。

| 要求 | 答え |
|---|---|
| インフラ障害からの復旧 | PITR 等。**復元単位は全テナント。1 社だけの切り出し復元はできない** |
| 1 テナントの入力ミスを戻したい | **インフラの復元では対応しない。** 会計は追記専用なので、**アプリ機能として「訂正」を用意**する（戻すのではなく訂正を追記する運用に倒す） |
| 1 テナントの過去状態を見たい | `tenant_id` でフィルタした論理エクスポート（**本番への書き戻しではない**） |

**「顧客 A だけ昨日の状態に戻す」には、インフラのバックアップ機能だけでは応えられません。**
これは契約・SLA に関わるので、**関係者に先に明示しておく必要があります**（Q-36）。

</details>

<details>
<summary>詳細: 段階的に始める順序</summary>

| 段階 | 構成 | 検証すること |
|---|---|---|
| **1 最小（PoC）** | 単一 AWS アカウント / RDS PostgreSQL（Single-AZ）/ ECS Fargate 1 サービス / S3 1 本 | **RLS が実際に機能するか。Q-03 の判断材料にする** |
| 2 検証 | Multi-AZ / 環境分離（dev・staging アカウント）/ S3 Object Lock / CloudTrail | 電帳法・インボイス対応を**機能として**満たせるか |
| 3 本番 | 本番アカウント / WAF / テナント別ジョブキュー分離 / 監視強化 | 830 社・18 万ライセンス規模への移行 |

</details>

---

## 8. 採らなかった構成

| 案 | 採らなかった理由 | 見直す条件 |
|---|---|---|
| Amazon API Gateway を入口にする | コンテナの前段としては ALB で足りる。入口を自作の薄い層 1 つに寄せたい | 利用量に応じた課金や公開 API が要るとき |
| イベント配信も PostgreSQL だけで済ませる | **比べていない。** 「製品を足す前に設計で」（[システム構成](02-system.md) §3）に沿うのはこちら。EventBridge + SQS を置いたのは、失敗の退避と再送を自作しないため | Q-34 の費用試算の結果で決める |
| マネージド Kafka（Amazon MSK） | 常時動かす基盤が増える。**費用が単価に乗るか未試算**（Q-34） | イベントの量が SQS で捌けなくなったとき |
| Kubernetes（Amazon EKS） | 運用の対象が増える。今の規模では Fargate で足りる | コンテナの数や配置の制御が Fargate で足りなくなったとき |
| キャッシュ（Amazon ElastiCache） | マスタ履歴と時点がずれる事故を抱える（[システム構成](02-system.md) §3） | 実測で DB の読み取りが詰まったとき |
| 全文検索（Amazon OpenSearch Service） | PostgreSQL の機能で始められる | 検索の要件が PostgreSQL で満たせなくなったとき |
| テナントごとに DB を分ける | 830 社分の DB を運用することになる | 「顧客 A だけ昨日に戻す」に応えると決めたとき（Q-36） |
| 画面だけ Vercel に置く | 運用する基盤と標準が 2 つになる。本リポジトリに Vercel の標準が無い（§7）。**画面層だけなら技術的には素直に載る**（[システム構成](02-system.md) §4） | 画面の反復速度が明確に足りなくなったとき |
| EC2 にアプリを載せる | OS の更新が自分の仕事になる | Fargate で動かせないソフトウェアが出たとき |

---

## 9. このドキュメントで確認していないこと

1. **この構成は机上の案で、1 つも動かしていない**。段階 1 の PoC も未実施
2. **費用を試算していない**。@8,000 円/月で成立するかは分からない。ALB・NAT Gateway・Transfer Family・Aurora・常駐するコンテナ・インターフェイス型の VPC エンドポイントは、使わなくても時間で課金されるが、金額は取得していない
3. **§3 のファイル形式は想定**で、全銀フォーマット・JP PINT・e-Tax・eLTAX・e-Gov の仕様書を確認していない
4. **各サービスの仕様を公式ドキュメントで確認していない**。とくに次の 4 点は前提にしているが未確認
   - Aurora から分析基盤へデータを出す方式（候補を挙げていない）
   - 接続をまとめる仕組み（RDS Proxy など）と行レベルセキュリティの相性
   - Lambda で顧客の処理を安全に分離できる範囲
   - 東京リージョンで Bedrock の必要なモデルが使えるか
5. **既存アプリの言語・枠組み・DB の構造を見ていない**（Q-29 / Q-35）。§4 の「Python か Java」はそのため
6. **`tenant_id` が既存テーブルにあるかを確認していない**。無ければ §4.1 の前提が崩れ、移行の作業量が変わる
7. §0 の 7 つと §1.2 の 5 つは**仮置き**で、決定ではない
8. **性能・可用性・復旧時間の目標を置いていない**。複数 AZ にする以外の設計根拠が無い
9. §8 の「見直す条件」は目安で、数値の基準を決めていない
10. 災害対策（別リージョンへの退避）は扱っていない
11. 「Vercel の使用量課金はトラフィック増で跳ねやすい」（§7）は**出典未確認**
12. §7 の「830 社・18 万ライセンス」は**ブループリントの記載値**で、互いに噛み合っていない（Q-13 / Q-15 が未決）
13. **既存アプリがいま何の基盤・何の DB で動いているかを見ていない**。図は移行後の形で、移行期の部品（包む層・CDC）は描いていない
14. §3 の「いつから」と §5 の「段階」は**案で、合意していない**
15. **Cognito は、1 つのユーザープールにつなげる企業の ID 基盤の数に上限がある**（既定 300、引き上げて 1,000。Amazon Cognito Developer Guide「Quotas」を L2 レビュアーが 2026-12-10 に取得して確認）。830 社がそれぞれつなぐと既定値を超える。何社が SSO を使うかは未確認
16. **EventBridge と SQS がイベントの順序を保つかを確認していない**。会計のイベントが順序に依存するなら設計が変わる
17. S3 Object Lock で電子帳簿保存法の保存要件を満たせるかは未確認（Q-04）
18. イベント配信を PostgreSQL だけで済ませる案と比べていない（§5.1 / §8）
19. 取引先 EDI の接続手順、ALB への直接アクセスを塞ぐ方法は未確認
20. スキーマの呼び名（`hub` と `mdm` / `ods`）を文書間で揃えていない
21. 証憑の上げ下ろしをアプリ経由にした場合のファイルサイズの上限を見ていない

---

## 関連

- [全体像](00-overview.md)
- [ビジネスアーキテクチャ](01-business.md)
- [システム構成](02-system.md)
- [未決事項台帳](../open-questions.md)
