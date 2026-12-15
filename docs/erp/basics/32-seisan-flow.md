# 32 — 生産管理の業務フロー（だれが・いつ・何を）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 対象 | 初学者（業務・エンジニア両方）。[30 生産管理の業務](30-seisan-gyomu.md) を読んだ人 |
| 関連 | [ロードマップ](00-curriculum.md) / [30 生産管理の業務](30-seisan-gyomu.md) / [31 必要な機能](31-seisan-kinou.md) / [33 用語集](33-seisan-yogo.md) / [ビジネスアーキテクチャ](../architecture/01-business.md) / [未決事項台帳](../open-questions.md) |

> **この資料はモデルケースです。** 特定の会社の実際の流れではなく、「注文を受けてから作る組立型の中小メーカー」を想定して組み立てました（§2.1）。
> GrowthNow の顧客の業務も、既存の生産管理アプリ（PoC レベル）の画面の流れも見ていません（§7）。

---

## 1. ひとことで

**生産管理の業務は 9 つの立場の間を、26 の工程が行き来します。大事なのは工程そのものより、立場をまたぐ「受け渡し」です。**

[30](30-seisan-gyomu.md) では流れを 8 つに丸めました。このトピックではそれを **26 工程**に開き、
それぞれについて「**だれが・いつ・何を見て・何をして・何を残すか**」を並べます。

| 見方 | 分かること |
|---|---|
| 縦（立場ごと） | その人の 1 日・1 か月の仕事 |
| 横（時間の順） | 1 つの注文が、どの順にだれの手を通るか |
| 矢印が立場をまたぐ箇所 | 待ち・連絡漏れ・二重入力が起きやすい場所 |

---

## 2. 業務の視点

### 2.1 想定した会社

| 項目 | 想定 |
|---|---|
| 生産形態 | 受注生産。注文を受けてから作るが、共通の材料は先に手配しておく（[30 §2.3](30-seisan-gyomu.md)） |
| 作る物 | 部品を組み立てる製品（組立型） |
| 手配の方式 | 所要量計算（MRP）で、品目ごとにまとめて手配する |
| 外注 | 一部の加工を外の会社に出している |
| 部門 | 営業・生産管理・購買・製造・品質管理・倉庫・経理が分かれている |

**小さな会社では、1 人が複数の立場を兼ねます**（社長が営業と生産管理、製造の班長が倉庫と品質、など）。
図の横の帯は「部署」ではなく「役割」と読んでください。

### 2.2 前半 — 計画する・注文を受ける・手配する

<!-- diagram:b-10 -->

<svg viewBox="0 0 1200 736" role="img" aria-label="生産管理の業務フローの前半。月初に営業が販売見込みを出し、生産管理が生産計画を立てる。顧客から注文や内示が来ると、営業が受注を登録し、生産管理が納期を見積もり、営業が納期を回答する。生産管理が毎週、所要量計算を回し、社内で作る分は製造指図として確定し、買う物と外に出す物は購買が注文する。仕入先と外注先が納入し、倉庫が受け入れ、品質管理が受入検査をする。確定した指図と検査に合格した材料が、後半の工程 13 へ進む。" style="width:100%;height:auto;min-width:min(100%,983px);max-width:1200px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB10" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB10" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">業務フロー 前半 — 計画する・注文を受ける・手配する（工程 1〜12）</text>
  <rect x="754" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="776" y="26" font-size="10.5" fill="var(--muted)">生産管理の担当</text>
  <rect x="872" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="894" y="26" font-size="10.5" fill="var(--muted)">社内のほかの立場</text>
  <rect x="1002" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="4 3"/>
  <text x="1024" y="26" font-size="10.5" fill="var(--muted)">社外（顧客・仕入先・外注先）</text>
  <text x="71.0" y="60" text-anchor="middle" font-size="10.5" fill="var(--muted)">いつ</text>
  <rect x="126.0" y="42" width="168.3" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="210.2" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">計画する</tspan><tspan fill="var(--muted)" font-size="10.5">　月初・毎週</tspan></text>
  <rect x="302.3" y="42" width="344.7" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="474.7" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">注文を受ける</tspan><tspan fill="var(--muted)" font-size="10.5">　随時</tspan></text>
  <rect x="655.0" y="42" width="432.8" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="871.4" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">手配する</tspan><tspan fill="var(--muted)" font-size="10.5">　毎週。急ぎは随時</tspan></text>
  <rect x="1095.8" y="42" width="80.2" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1135.9" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">後半へ</tspan><tspan fill="var(--muted)" font-size="10.5">　</tspan></text>
  <rect x="20" y="80" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="117.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">顧客</text>
  <text x="71.0" y="132.0" text-anchor="middle" font-size="9" fill="var(--muted)">社外</text>
  <rect x="20" y="146" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="183.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">営業</text>
  <rect x="20" y="212" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="249.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">生産管理</text>
  <rect x="20" y="278" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="315.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">購買</text>
  <rect x="20" y="344" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="381.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">仕入先・外注先</text>
  <text x="71.0" y="396.0" text-anchor="middle" font-size="9" fill="var(--muted)">社外</text>
  <rect x="20" y="410" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="447.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製造</text>
  <rect x="20" y="476" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="513.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">品質管理</text>
  <rect x="20" y="542" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="579.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">倉庫</text>
  <rect x="20" y="608" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="645.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">経理</text>
  <line x1="122" y1="80" x2="122" y2="674" stroke="var(--border2)" stroke-width="1.2"/>
  <path d="M203.1,179.0 H210.2 V245.0 H215.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M379.4,113.0 H386.5 V179.0 H391.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M467.6,179.0 H474.7 V245.0 H479.8" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M555.8,245.0 H562.8 V179.0 H567.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M643.9,179.0 H651.0 V245.0 H656.1" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M732.1,245.0 H744.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M732.1,245.0 H739.2 V311.0 H744.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M820.2,311.0 H827.3 V377.0 H832.4" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M908.4,377.0 H915.5 V575.0 H920.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M996.6,575.0 H1003.7 V509.0 H1008.8" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M820.2,245.0 H1096.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M1084.8,509.0 H1091.8 V245.0 H1096.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <path d="M254.2,266.0 V272.0 H695.1 V268.0" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB10)"/>
  <text x="386.5" y="267.0" text-anchor="middle" font-size="10" fill="var(--muted)">生産計画</text>
  <text x="959.6" y="238.0" text-anchor="middle" font-size="10" fill="var(--muted)">確定した指図</text>
  <text x="1084.8" y="381.0" text-anchor="end" font-size="10" fill="var(--muted)">検査に合格した材料</text>
  <rect x="129.1" y="158.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="166.1" y="184.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">販売見込み</text>
  <circle cx="131.1" cy="157.0" r="10" fill="var(--accent2)"/>
  <text x="131.1" y="161.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">1</text>
  <rect x="217.2" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB10)"/>
  <text x="254.2" y="250.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">生産計画</text>
  <circle cx="219.2" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="219.2" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">2</text>
  <rect x="305.4" y="92.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 3" filter="url(#shB10)"/>
  <text x="342.4" y="118.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">注文・内示</text>
  <circle cx="307.4" cy="91.0" r="10" fill="var(--muted)"/>
  <text x="307.4" y="95.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">3</text>
  <rect x="393.6" y="158.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="430.6" y="184.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">受注登録</text>
  <circle cx="395.6" cy="157.0" r="10" fill="var(--accent2)"/>
  <text x="395.6" y="161.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">4</text>
  <rect x="481.8" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB10)"/>
  <text x="518.8" y="242.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">納期を</text>
  <text x="518.8" y="257.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">見積もる</text>
  <circle cx="483.8" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="483.8" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">5</text>
  <rect x="569.9" y="158.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="606.9" y="184.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">納期を回答</text>
  <circle cx="571.9" cy="157.0" r="10" fill="var(--accent2)"/>
  <text x="571.9" y="161.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">6</text>
  <rect x="658.1" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB10)"/>
  <text x="695.1" y="250.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">所要量計算</text>
  <circle cx="660.1" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="660.1" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">7</text>
  <rect x="746.2" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB10)"/>
  <text x="783.2" y="242.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">製造指図を</text>
  <text x="783.2" y="257.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">確定</text>
  <circle cx="748.2" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="748.2" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">8</text>
  <rect x="746.2" y="290.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="783.2" y="308.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">購買・外注</text>
  <text x="783.2" y="323.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">の注文</text>
  <circle cx="748.2" cy="289.0" r="10" fill="var(--accent2)"/>
  <text x="748.2" y="293.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">9</text>
  <rect x="834.4" y="356.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 3" filter="url(#shB10)"/>
  <text x="871.4" y="382.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">納入</text>
  <circle cx="836.4" cy="355.0" r="10" fill="var(--muted)"/>
  <text x="836.4" y="359.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">10</text>
  <rect x="922.6" y="554.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="959.6" y="580.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">受入</text>
  <circle cx="924.6" cy="553.0" r="10" fill="var(--accent2)"/>
  <text x="924.6" y="557.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">11</text>
  <rect x="1010.8" y="488.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB10)"/>
  <text x="1047.8" y="514.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">受入検査</text>
  <circle cx="1012.8" cy="487.0" r="10" fill="var(--accent2)"/>
  <text x="1012.8" y="491.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">12</text>
  <rect x="1098.9" y="224.0" width="74" height="42" rx="21" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" stroke-dasharray="4 3"/>
  <text x="1135.9" y="242.0" text-anchor="middle" font-size="10" fill="var(--muted)">13 指図を</text>
  <text x="1135.9" y="257.0" text-anchor="middle" font-size="10" fill="var(--muted)">現場へ出す</text>
  <rect x="20" y="688" width="1160" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/><text x="36" y="709" font-size="11" fill="var(--text)">横の帯は部署ではなく<tspan font-weight="700">役割</tspan>。小さな会社では 1 人が複数の帯を兼ねる。矢印が帯をまたぐところが<tspan font-weight="700">受け渡し</tspan>で、待ちと連絡漏れが起きやすい。製造と経理は前半には出てこない</text>
</svg>

<!-- /diagram:b-10 -->

### 2.3 後半 — 作る・出荷する・締める

<!-- diagram:b-11 -->

<svg viewBox="0 0 1200 736" role="img" aria-label="生産管理の業務フローの後半。生産管理が指図を現場へ出し、倉庫が材料を出庫し、製造が作って実績を記録する。生産管理が毎日進み具合を確認し、遅れていれば作る順番を見直す。品質管理が完成品を検査し、倉庫が製品を入庫する。営業が出荷を指示し、倉庫が出荷し、顧客が検収し、経理が売上を計上して請求する。月末に倉庫と製造が棚卸しをし、経理が受入の記録をもとに支払い、作業の実績と棚卸しの結果から原価を計算して月を締める。最後に生産管理が振り返り、翌月の計画へ反映する。" style="width:100%;height:auto;min-width:min(100%,983px);max-width:1200px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">業務フロー 後半 — 作る・出荷する・締める（工程 13〜26）</text>
  <rect x="754" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="776" y="26" font-size="10.5" fill="var(--muted)">生産管理の担当</text>
  <rect x="872" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="894" y="26" font-size="10.5" fill="var(--muted)">社内のほかの立場</text>
  <rect x="1002" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="4 3"/>
  <text x="1024" y="26" font-size="10.5" fill="var(--muted)">社外（顧客・仕入先・外注先）</text>
  <text x="71.0" y="60" text-anchor="middle" font-size="10.5" fill="var(--muted)">いつ</text>
  <rect x="126.0" y="42" width="432.8" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="342.4" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">作る</tspan><tspan fill="var(--muted)" font-size="10.5">　毎日</tspan></text>
  <rect x="566.8" y="42" width="256.5" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="695.1" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">出荷する</tspan><tspan fill="var(--muted)" font-size="10.5">　納期の日</tspan></text>
  <rect x="831.3" y="42" width="344.7" height="28" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1003.7" y="60" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">締める</tspan><tspan fill="var(--muted)" font-size="10.5">　月末〜月初</tspan></text>
  <rect x="20" y="80" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="117.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">顧客</text>
  <text x="71.0" y="132.0" text-anchor="middle" font-size="9" fill="var(--muted)">社外</text>
  <rect x="20" y="146" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="183.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">営業</text>
  <rect x="20" y="212" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="249.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">生産管理</text>
  <rect x="20" y="278" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="315.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">購買</text>
  <rect x="20" y="344" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="381.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">仕入先・外注先</text>
  <text x="71.0" y="396.0" text-anchor="middle" font-size="9" fill="var(--muted)">社外</text>
  <rect x="20" y="410" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="447.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製造</text>
  <rect x="20" y="476" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="513.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">品質管理</text>
  <rect x="20" y="542" width="1160" height="66" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="579.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">倉庫</text>
  <rect x="20" y="608" width="1160" height="66" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="71.0" y="645.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">経理</text>
  <line x1="122" y1="80" x2="122" y2="674" stroke="var(--border2)" stroke-width="1.2"/>
  <path d="M203.1,245.0 H210.2 V575.0 H215.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M291.2,575.0 H298.3 V443.0 H303.4" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M379.4,443.0 H386.5 V245.0 H391.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M379.4,443.0 H386.5 V509.0 H391.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M467.6,509.0 H474.7 V575.0 H479.8" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M555.8,575.0 H562.8 V179.0 H567.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M643.9,179.0 H651.0 V575.0 H656.1" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M732.1,575.0 H739.2 V113.0 H744.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M732.1,575.0 H739.2 V641.0 H744.2" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M908.4,575.0 H959.6 V641.0 H1008.8" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M1084.8,641.0 H1091.8 V245.0 H1096.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M959.6,596.0 V618.0" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <path d="M342.4,464.0 V668.0 H1047.8 V664.0" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB11)"/>
  <text x="518.8" y="663.0" text-anchor="middle" font-size="10" fill="var(--muted)">作業の実績・材料の消費</text>
  <path d="M430.6,224.0 V218.0 H180.1 V222.0" fill="none" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arWB11)"/>
  <text x="304.3" y="233.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">遅れたら順番を見直す</text>
  <text x="1135.9" y="204.0" text-anchor="middle" font-size="10" fill="var(--muted)">↑ 翌月の 1・2 へ</text>
  <path d="M871.4,464.0 V542.0" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="4 3"/>
  <rect x="129.1" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB11)"/>
  <text x="166.1" y="242.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">指図を</text>
  <text x="166.1" y="257.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">現場へ出す</text>
  <circle cx="131.1" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="131.1" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">13</text>
  <rect x="217.2" y="554.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="254.2" y="580.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">材料の出庫</text>
  <circle cx="219.2" cy="553.0" r="10" fill="var(--accent2)"/>
  <text x="219.2" y="557.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">14</text>
  <rect x="305.4" y="422.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="342.4" y="448.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">製造と記録</text>
  <circle cx="307.4" cy="421.0" r="10" fill="var(--accent2)"/>
  <text x="307.4" y="425.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">15</text>
  <rect x="393.6" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB11)"/>
  <text x="430.6" y="242.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">進み具合の</text>
  <text x="430.6" y="257.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">確認</text>
  <circle cx="395.6" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="395.6" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">16</text>
  <rect x="393.6" y="488.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="430.6" y="514.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">完成品検査</text>
  <circle cx="395.6" cy="487.0" r="10" fill="var(--accent2)"/>
  <text x="395.6" y="491.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">17</text>
  <rect x="481.8" y="554.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="518.8" y="580.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">製品の入庫</text>
  <circle cx="483.8" cy="553.0" r="10" fill="var(--accent2)"/>
  <text x="483.8" y="557.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">18</text>
  <rect x="569.9" y="158.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="606.9" y="184.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">出荷指示</text>
  <circle cx="571.9" cy="157.0" r="10" fill="var(--accent2)"/>
  <text x="571.9" y="161.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">19</text>
  <rect x="658.1" y="554.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="695.1" y="580.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">出荷</text>
  <circle cx="660.1" cy="553.0" r="10" fill="var(--accent2)"/>
  <text x="660.1" y="557.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">20</text>
  <rect x="746.2" y="92.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 3" filter="url(#shB11)"/>
  <text x="783.2" y="118.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">検収</text>
  <circle cx="748.2" cy="91.0" r="10" fill="var(--muted)"/>
  <text x="748.2" y="95.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">21</text>
  <rect x="746.2" y="620.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="783.2" y="646.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">売上・請求</text>
  <circle cx="748.2" cy="619.0" r="10" fill="var(--accent2)"/>
  <text x="748.2" y="623.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">22</text>
  <rect x="834.4" y="554.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="871.4" y="580.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">棚卸し</text>
  <circle cx="836.4" cy="553.0" r="10" fill="var(--accent2)"/>
  <text x="836.4" y="557.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">23</text>
  <rect x="922.6" y="620.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="959.6" y="646.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">支払</text>
  <circle cx="924.6" cy="619.0" r="10" fill="var(--accent2)"/>
  <text x="924.6" y="623.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">24</text>
  <rect x="1010.8" y="620.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB11)"/>
  <text x="1047.8" y="638.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">原価計算</text>
  <text x="1047.8" y="653.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">月の締め</text>
  <circle cx="1012.8" cy="619.0" r="10" fill="var(--accent2)"/>
  <text x="1012.8" y="623.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">25</text>
  <rect x="1098.9" y="224.0" width="74" height="42" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB11)"/>
  <text x="1135.9" y="250.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">振り返り</text>
  <circle cx="1100.9" cy="223.0" r="10" fill="var(--accent)"/>
  <text x="1100.9" y="227.0" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">26</text>
  <rect x="922.6" y="554.0" width="74" height="42" rx="21" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" stroke-dasharray="4 3"/>
  <text x="959.6" y="572.0" text-anchor="middle" font-size="10" fill="var(--muted)">11 の</text>
  <text x="959.6" y="587.0" text-anchor="middle" font-size="10" fill="var(--muted)">受入の記録</text>
  <rect x="834.4" y="422.0" width="74" height="42" rx="21" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.4" stroke-dasharray="4 3"/>
  <text x="871.4" y="440.0" text-anchor="middle" font-size="10" fill="var(--muted)">23 作りかけ</text>
  <text x="871.4" y="455.0" text-anchor="middle" font-size="10" fill="var(--muted)">も数える</text>
  <rect x="20" y="688" width="1160" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/><text x="36" y="709" font-size="11" fill="var(--text)"><tspan font-weight="700">15 の記録が遅れると、16 の判断と 25 の締めの両方が止まる。</tspan>完成（18）から出荷（20）までに営業を 1 回はさむ。売上と請求（22）は、会社によって出荷か検収のどちらかを起点にする</text>
</svg>

<!-- /diagram:b-11 -->

### 2.4 26 工程の一覧

「機能」の列は [31 §2.2](31-seisan-kinou.md) の番号です。括弧つきは生産管理の外（販売管理・会計）の仕事です。

#### 計画する（月次。週次で見直す）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 1 | 月初 | 営業 | 向こう数か月に、何がいくつ売れそうかを出す | 過去の受注、商談、内示 | 販売見込み | 5 |
| 2 | 月初。毎週見直す | 生産管理 | 製品ごとの生産量を、月別・週別に決める | 販売見込み、受けている注文、在庫、設備と人の能力 | 生産計画 | 5・7 |

#### 注文を受ける（随時）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 3 | 随時 | 顧客 | 注文する。先に予告（内示）が来て、あとで確定することもある | — | 注文書、内示 | — |
| 4 | 注文が届いたとき | 営業 | 受注を登録し、希望の納期を生産管理へ伝える | 注文書 | 受注 | （販売管理） |
| 5 | 受注の登録を受けて。当日〜翌日 | 生産管理 | 希望の納期で作れるかを見積もる | 製品と材料の在庫、設備と人の負荷、材料が届くまでの日数 | 回答する納期 | 7・11・14 |
| 6 | 見積もりを受けて | 営業 | 顧客に納期を回答し、合意する | 回答する納期 | 納期の決まった受注 | （販売管理） |

#### 手配する（週次。急ぎは随時）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 7 | 毎週。急ぎの注文があれば随時 | 生産管理 | 所要量計算を回し、出てきた手配の案を確かめる | 生産計画、受注、部品表、在庫、注文済みで未着の数 | 手配の案（作る物・買う物の一覧） | 6 |
| 8 | 案を確かめたあと | 生産管理 | 社内で作る分を、製造指図として確定する | 手配の案、工程の順序、負荷 | 製造指図 | 8 |
| 9 | 案を確かめたあと | 購買 | 買う物・外に出す物を注文する。取適法の対象になる外注では、内容・金額・支払期日などを書面や電子データで示す | 手配の案、仕入先ごとの単価と納入までの日数 | 注文書 | 9 |
| 10 | 注文した納期 | 仕入先・外注先 | 納入する | 注文書 | 納品書 | — |
| 11 | 納入のつど | 倉庫 | 受け取り、品目と数量を注文と照らし合わせる | 注文書、納品書 | 受入の記録 | 9・11 |
| 12 | 受入のあと | 品質管理 | 受入検査をする。合格して初めて、使える在庫になる | 検査の基準 | 検査の記録、入庫 | 12・11 |

#### 作る（毎日）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 13 | 作る日の前日まで | 生産管理 | 材料が揃ったことを確かめ、指図を現場へ出す。どの順に、どの設備で作るかを決める | 製造指図、材料の在庫、設備の空き | 作業の指示（作業票） | 8・7 |
| 14 | 前日〜当日の朝 | 倉庫 | 指図に必要な材料を揃えて、現場へ出す | 出庫の指示 | 出庫の記録 | 11 |
| 15 | 当日 | 製造 | 作る。始めた時刻・終えた時刻・できた数・不良の数を記録する | 作業票、図面 | 作業の実績 | 10 |
| 16 | 毎日（夕方など） | 生産管理 | 進み具合を確かめる。遅れていれば、順番の入れ替え・残業・外注への振り替えを決める | 作業の実績、指図の予定 | 見直した予定 | 14・7 |
| 17 | 完成のつど | 品質管理 | 完成品を検査する | 検査の基準 | 検査の記録 | 12 |
| 18 | 検査に合格したあと | 倉庫 | 製品を倉庫へ入れる。ここで製品の在庫が増える | 検査の記録 | 入庫の記録 | 11 |

#### 出荷する（納期の日）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 19 | 納期の前 | 営業 | 出荷を指示する | 受注、製品の在庫 | 出荷の指示 | （販売管理） |
| 20 | 出荷日 | 倉庫 | 梱包して出荷する。ここで製品の在庫が減る | 出荷の指示 | 出荷の記録、納品書 | 11・（販売管理） |
| 21 | 届いた日 | 顧客 | 受け取り、中身を確かめる（検収） | 納品書 | 検収 | — |
| 22 | 出荷または検収のあと | 経理 | 売上を計上し、請求する | 出荷の記録 | 請求書、売上の仕訳 | （販売管理・会計） |

#### 締める（月末〜月初）

| # | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|
| 23 | 月末 | 倉庫・製造 | 現物を数えて、帳簿の数と合わせる。作りかけの物も数える | 帳簿上の在庫 | 棚卸しの結果、差の調整 | 11 |
| 24 | 支払日。取適法の対象になる外注では、受け取った日から 60 日以内 | 経理 | 仕入先・外注先へ支払う | 受入の記録、請求書 | 支払の記録 | （会計） |
| 25 | 月末〜月初 | 経理 | 製品ごとの原価を計算し、月を締める | 作業の実績、材料の消費、棚卸しの結果 | 原価、仕訳 | 13 |
| 26 | 締めのあと | 生産管理 | 予定と実績の差（納期・数量・時間・原価）を振り返り、次の計画に反映する | 計画、実績、原価 | 見直した計画と標準 | 14 |

### 2.5 周期で見る — 月・週・日・随時

同じ 26 工程を「いつやるか」で並べ直すと、4 つの周期に分かれます。

<!-- diagram:b-12 -->

<svg viewBox="0 0 1040 432" role="img" aria-label="生産管理の 26 工程を周期で並べ直した図。月次は月初の販売見込みと生産計画、月末から月初の棚卸し、支払、原価計算と締め、振り返り。週次は計画の見直し、所要量計算、指図の確定、注文を毎週くり返す。日次は指図を出す、材料の出庫、製造と記録、進み具合の確認、完成品検査、製品の入庫を毎日くり返す。随時は、注文が来る、納入される、出荷する、の 3 種類で、注文と納期に合わせて起きる。" style="width:100%;height:auto;min-width:min(100%,852px);max-width:1040px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">同じ 26 工程を「いつやるか」で並べ直す（1 か月の例）</text>
  <line x1="140" y1="62" x2="1010" y2="62" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB12)"/>
  <line x1="140.0" y1="56" x2="140.0" y2="68" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="248.8" y="52" text-anchor="middle" font-size="10.5" fill="var(--muted)">第 1 週</text>
  <line x1="357.5" y1="56" x2="357.5" y2="68" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="466.2" y="52" text-anchor="middle" font-size="10.5" fill="var(--muted)">第 2 週</text>
  <line x1="575.0" y1="56" x2="575.0" y2="68" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="683.8" y="52" text-anchor="middle" font-size="10.5" fill="var(--muted)">第 3 週</text>
  <line x1="792.5" y1="56" x2="792.5" y2="68" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="901.2" y="52" text-anchor="middle" font-size="10.5" fill="var(--muted)">第 4 週</text>
  <text x="140" y="44" font-size="10.5" font-weight="700" fill="var(--text)">月初</text>
  <text x="1004" y="44" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--text)">月末 → 翌月初</text>
  <rect x="20" y="78" width="1000" height="76" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="71.0" y="114.0" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">月次</text>
  <text x="71.0" y="131.0" text-anchor="middle" font-size="9.5" fill="var(--muted)">日程が決まっている</text>
  <rect x="20" y="154" width="1000" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="71.0" y="190.0" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">週次</text>
  <text x="71.0" y="207.0" text-anchor="middle" font-size="9.5" fill="var(--muted)">変化をまとめて反映</text>
  <rect x="20" y="230" width="1000" height="76" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="71.0" y="266.0" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">日次</text>
  <text x="71.0" y="283.0" text-anchor="middle" font-size="9.5" fill="var(--muted)">現場が毎日回す</text>
  <rect x="20" y="306" width="1000" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="71.0" y="342.0" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">随時</text>
  <text x="71.0" y="359.0" text-anchor="middle" font-size="9.5" fill="var(--muted)">注文・納期しだい</text>
  <line x1="122" y1="78" x2="122" y2="382" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="144.0" y="92.0" width="196.0" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB12)"/>
  <text x="242.0" y="112.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">1</tspan> 販売見込み</text>
  <text x="242.0" y="127.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">2</tspan> 生産計画</text>
  <rect x="694.0" y="92.0" width="312.0" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB12)"/>
  <text x="850.0" y="112.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">23</tspan> 棚卸し　<tspan font-weight="700">24</tspan> 支払　<tspan font-weight="700">25</tspan> 原価計算・締め</text>
  <text x="850.0" y="127.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">26</tspan> 振り返り → 翌月の計画へ</text>
  <rect x="144.0" y="168.0" width="205.5" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shB12)"/>
  <text x="246.8" y="188.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">2</tspan> 計画の見直し　<tspan font-weight="700">7</tspan> 所要量計算</text>
  <text x="246.8" y="203.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">8</tspan> 指図の確定　<tspan font-weight="700">9</tspan> 注文</text>
  <rect x="361.5" y="168.0" width="205.5" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shB12)"/>
  <text x="464.2" y="188.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">2</tspan> 計画の見直し　<tspan font-weight="700">7</tspan> 所要量計算</text>
  <text x="464.2" y="203.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">8</tspan> 指図の確定　<tspan font-weight="700">9</tspan> 注文</text>
  <rect x="579.0" y="168.0" width="205.5" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shB12)"/>
  <text x="681.8" y="188.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">2</tspan> 計画の見直し　<tspan font-weight="700">7</tspan> 所要量計算</text>
  <text x="681.8" y="203.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">8</tspan> 指図の確定　<tspan font-weight="700">9</tspan> 注文</text>
  <rect x="796.5" y="168.0" width="205.5" height="48" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shB12)"/>
  <text x="899.2" y="188.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">2</tspan> 計画の見直し　<tspan font-weight="700">7</tspan> 所要量計算</text>
  <text x="899.2" y="203.0" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">8</tspan> 指図の確定　<tspan font-weight="700">9</tspan> 注文</text>
  <rect x="144" y="242" width="858" height="36" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2" filter="url(#shB12)"/>
  <text x="575.0" y="265" text-anchor="middle" font-size="10.5" fill="var(--text)"><tspan font-weight="700">13</tspan> 指図を出す → <tspan font-weight="700">14</tspan> 材料の出庫 → <tspan font-weight="700">15</tspan> 製造と記録 → <tspan font-weight="700">16</tspan> 進み具合の確認 → <tspan font-weight="700">17</tspan> 完成品検査 → <tspan font-weight="700">18</tspan> 製品の入庫</text>
  <circle cx="171.2" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="213.4" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="255.8" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="298.1" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="340.4" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="382.6" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="424.9" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="467.2" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="509.6" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="551.9" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="594.1" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="636.5" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="678.8" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="721.0" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="763.4" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="805.6" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="848.0" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="890.2" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="932.5" cy="288" r="3.2" fill="var(--ok)"/>
  <circle cx="974.9" cy="288" r="3.2" fill="var(--ok)"/>
  <text x="1002" y="308" text-anchor="end" font-size="9.5" fill="var(--muted)">点 1 つが 1 日。毎日くり返す</text>
  <path d="M186.2,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M316.7,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M368.9,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M586.4,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M743.0,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M777.8,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <path d="M943.1,317.0 h12 l-6,10 z" fill="var(--warn)"/>
  <rect x="239.4" y="329.0" width="10" height="10" fill="var(--accent2)"/>
  <rect x="422.1" y="329.0" width="10" height="10" fill="var(--accent2)"/>
  <rect x="535.2" y="329.0" width="10" height="10" fill="var(--accent2)"/>
  <rect x="683.1" y="329.0" width="10" height="10" fill="var(--accent2)"/>
  <rect x="839.7" y="329.0" width="10" height="10" fill="var(--accent2)"/>
  <circle cx="287.9" cy="346.0" r="5.5" fill="var(--accent)"/>
  <circle cx="479.3" cy="346.0" r="5.5" fill="var(--accent)"/>
  <circle cx="635.9" cy="346.0" r="5.5" fill="var(--accent)"/>
  <circle cx="714.2" cy="346.0" r="5.5" fill="var(--accent)"/>
  <circle cx="896.9" cy="346.0" r="5.5" fill="var(--accent)"/>
  <path d="M144.0,363.0 h12 l-6,10 z" fill="var(--warn)"/>
  <text x="162.0" y="372" font-size="10.5" fill="var(--text)">注文が来る（<tspan font-weight="700">3 → 4 → 5 → 6</tspan>）</text>
  <rect x="370.0" y="363.0" width="10" height="10" fill="var(--accent2)"/>
  <text x="386.0" y="372" font-size="10.5" fill="var(--text)">納入される（<tspan font-weight="700">10 → 11 → 12</tspan>）</text>
  <circle cx="590.0" cy="368.0" r="5.5" fill="var(--accent)"/>
  <text x="602.0" y="372" font-size="10.5" fill="var(--text)">出荷する（<tspan font-weight="700">19 → 20 → 21 → 22</tspan>）</text>
  <text x="1002" y="372" text-anchor="end" font-size="9.5" fill="var(--muted)">印の位置は例。日付は注文と納期で決まる</text>
  <text x="24" y="406" font-size="10.5" fill="var(--muted)">周期の長さは会社によって違う（所要量計算を毎日回す会社も、月 1 回の会社もある）。上の 3 段は自分たちで決められる周期、いちばん下は注文や納期に合わせて起きる仕事</text>
</svg>

<!-- /diagram:b-12 -->

| 周期 | 工程 | 特徴 |
|---|---|---|
| **月次** | 1・2（月初）、23・24・25・26（月末〜月初） | 日程が決まっている。締めに間に合わせる必要がある |
| **週次** | 2 の見直し、7・8・9 | 「先週からの変化」をまとめて反映する |
| **日次** | 13・14・15・16・17・18 | 現場が毎日回す。記録の遅れが翌日の判断を狂わせる |
| **随時** | 3・4・5・6、10・11・12、19・20・21・22 | 注文や納期に合わせて起きる。注文（3）はいつ来るか分からない。納入（10）と出荷（19）は日付を約束済みだが、相手の都合や遅れでずれる |

> **周期の長さは会社によって違います。** 所要量計算を毎日回す会社も、月に 1 度の会社もあります。
> ここで押さえたいのは「**自分たちで決められる周期の仕事**」と「**注文や納期に合わせて起きる随時の仕事**」が混ざっている、という点です。

### 2.6 予定どおりに進まないとき

実際の仕事の多くは、上の流れから外れたときの対応です（[30 §2.2](30-seisan-gyomu.md)）。

| 起きること | だれが気づく | だれが決める | やり直す工程 |
|---|---|---|---|
| 材料の納入が遅れる | 購買・倉庫 | 生産管理 | 作る順番の入れ替え（13）。間に合わなければ納期の再回答（5 → 6） |
| 不良が出て数が足りない | 製造・品質管理 | 生産管理 | 追加の指図（8）と、材料の手配（7 → 9） |
| 急ぎの注文が割り込む | 営業 | 生産管理（営業と相談） | 納期の見積もり（5）、ほかの指図の順番（13） |
| 設備が止まる | 製造 | 生産管理 | 別の設備・外注への振り替え（16）、日程の見直し |
| 注文の数量や納期が変わる | 営業 | 生産管理 | 所要量計算のやり直し（7）、確定済みの指図・注文の見直し（8・9） |
| 設計が変わる | 設計（図に無い立場） | 生産管理・購買 | 部品表の改版、注文済みの材料の扱い、指図の作り直し |

**どの行も「決める人」は生産管理です。** 気づいた人から生産管理へ、どれだけ早く・正確に伝わるかが、対応の速さを決めます。

### 2.7 立場ごとに見ると

| 立場 | 担当する工程 | 仕事の性格 |
|---|---|---|
| 営業 | 1・4・6・19 | 顧客との窓口。納期を約束する |
| 生産管理 | 2・5・7・8・13・16・26 | **計画を立て、ずれを直す。全体の調整役** |
| 購買 | 9 | 買う・外に出す。納入の催促 |
| 製造 | 15（と 23） | 作って、記録する |
| 品質管理 | 12・17 | 合否を判定する |
| 倉庫 | 11・14・18・20・23 | 物の出し入れを記録する。数を合わせる |
| 経理 | 22・24・25 | お金に直す。月を締める |

生産管理は 26 工程のうち 7 つを担当し、§2.6 のすべての行で判断役になります。

---

## 3. エンジニアの視点

### 3.1 工程ごとに、どのデータが生まれて、どう変わるか

| 工程 | 生まれる・変わるデータ | 状態の変化（[31 §3.4](31-seisan-kinou.md)） |
|---|---|---|
| 1・2 | 販売見込み、生産計画 | — |
| 4 | 受注 | 登録 |
| 6 | 受注 | 納期が確定 |
| 7 | 計画オーダ（手配の案） | 再計算のたびに作り直される |
| 8 | 製造指図 | 作成 → 見積 → 日程確定 |
| 9 | 購買の注文 | 確定 |
| 11・12 | 受入、検査、在庫の移動（入庫） | 注文の未着の数が減り、在庫が増える |
| 13 | 製造指図 | **リリース** |
| 14 | 在庫の移動（出庫） | 材料が倉庫から現場の置き場へ移る |
| 15 | 実績（時間・完成数・不良）、材料の消費 | 指図が着手。材料と作業時間の消費を計上し、作りかけ（仕掛品）が増える |
| 17・18 | 検査、在庫の移動（入庫） | 指図が**完了報告**。製品の在庫が増える |
| 20 | 在庫の移動（出庫）、出荷 | 製品の在庫が減る |
| 23 | 棚卸し、在庫の移動（調整） | 帳簿が現物に合う |
| 25 | 原価、仕訳 | 指図が**終了**。月が締まる |

### 3.2 「だれが」は、権限の設計になる

図の横の帯は、そのまま「だれがどのデータを作れるか」の表になります。

| データ | 作る・確定する | 見るだけ |
|---|---|---|
| 受注 | 営業 | 生産管理、経理 |
| 生産計画、製造指図 | 生産管理 | 営業、製造、購買 |
| 購買の注文 | 購買 | 生産管理、倉庫、経理 |
| 作業の実績 | 製造 | 生産管理、経理 |
| 検査の記録 | 品質管理 | 製造、生産管理 |
| 在庫の移動 | 倉庫 | 全員 |
| 原価、仕訳 | 経理 | 生産管理 |

**役割と人を 1 対 1 に固定しないこと。** §2.1 のとおり、小さな会社では 1 人が複数の役割を持ちます。
逆に、同じ人に「注文する」と「受け入れる」と「支払う」を全部持たせると、不正を防げません。
兼ねてよい組み合わせと、兼ねてはいけない組み合わせを分けて持つ必要があります。

### 3.3 「いつ」は、処理の種類になる

| 周期（§2.5） | システムの処理 | 設計で気にすること |
|---|---|---|
| 随時 | 画面からの登録と、その場での更新 | 速さ。ほかの人の画面にすぐ反映されること |
| 日次 | 一覧と集計（今日の作業、進み具合） | 記録が当日中に入る前提で作れるか |
| 週次 | 所要量計算のような、まとめて回す計算 | 計算の途中で受注や在庫が変わったらどうするか |
| 月次 | 締めの処理（棚卸し、原価、仕訳） | 締めたあとの訂正をどう扱うか（[02](02-kaikei.md)） |

### 3.4 帯をまたぐ矢印が、通知と連携になる

2 枚の図で、矢印が横の帯をまたぐ箇所は、**ある人の作業が終わったことを、別の人が知る必要がある箇所**です。

| またぎ | 伝わらないと何が起きるか | システムでの形 |
|---|---|---|
| 4 → 5（営業 → 生産管理） | 納期の回答が遅れる | 受注の登録を生産管理の一覧に出す |
| 7 → 9（生産管理 → 購買） | 手配が漏れる | 手配の案を購買の一覧に出す |
| 12 → 13（品質 → 生産管理） | 材料が揃ったことに気づかず、着手が遅れる | 指図ごとに「材料が揃ったか」を見せる |
| 15 → 16（製造 → 生産管理） | 遅れに気づくのが翌日以降になる | 実績を入れた時点で進み具合に反映する |
| 18 → 19（倉庫 → 営業） | 完成しているのに出荷されない | 製品が入庫したことを受注の側に見せる |
| 15・23 → 25（製造・倉庫 → 経理） | 原価が出ない。月が締まらない | 締めの前に、未入力の実績を一覧にする |

**画面を 1 つずつ作るだけでは、この受け渡しは良くなりません。** 「相手の一覧に自動で出る」ところまで作って初めて、連絡の手間が減ります。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 これは To-Be 業務フローの下敷きで、成果物そのものではない

要件定義の成果物に「To-Be 業務フロー」（B-3）があります。**本トピックの図はその下敷きにはなりますが、成果物ではありません。**
一般的なモデルケースであって、GrowthNow の対象とする生産形態（[30 §4.2](30-seisan-gyomu.md)。未起票）が決まっていないためです。

| | 本トピックの図 | 成果物 B-3 |
|---|---|---|
| 対象 | モデルケース（受注生産・組立型） | GrowthNow が相手にする生産形態 |
| 立場 | 一般的な 9 つ | 顧客の実際の体制 |
| 根拠 | 一般的な知識 | 既存アプリと顧客の確認（Q-29 / Q-15） |

なお、[成果物一覧](../requirements-deliverables.md) の B-3 の説明は「O2C / P2P / 月次決算 / 給与サイクル」で、**生産の流れが入っていません**。
販売管理・生産管理が対象に入ると決まった（D-07）のは、その一覧を書いたあとです。B-3 に生産のシナリオを足すかどうかは、まだ決めていません。

### 4.2 モジュールの境目は、図の中にある

26 工程をモジュールに割り振ると、境目が見えます。

| モジュール | 工程 | 未決との関係 |
|---|---|---|
| 販売管理 | 1・3・4・6・19・20・21・22 | ベータ版あり（D-08） |
| 生産管理 | 1・2・5・7・8・12・13・15・16・17・25・26 | PoC レベル（D-08） |
| 購買 | 9・10・11・24 | **対象かどうかが未決**（Q-31） |
| 在庫（共有する層） | 11・14・18・20・23 | **対象かどうか**（Q-31）と、**どこまで上げるか**（Q-40）が未決 |
| 会計 | 22・24・25 | **対象かどうかが未決**（Q-39） |

1 つの工程が複数のモジュールにまたがるものがあります。

| 工程 | またがり方 |
|---|---|
| 1 | 販売見込みは営業が出し（販売管理）、生産計画の入力になる（生産管理） |
| 11 | 注文に対する受入の確認は購買、在庫が増える記録は在庫 |
| 12 | 受入検査は品質の機能（[31 §2.2](31-seisan-kinou.md) の 12）として生産管理に置いた。購買に置く製品もある |
| 20 | 出荷の指示と記録は販売管理、製品の在庫が減る記録は在庫 |
| 22 | 売上と請求は販売管理、売上の仕訳は会計 |
| 24 | 支払の予定は購買、支払と仕訳は会計 |
| 25 | 製品ごとの原価計算は生産管理（31 の機能 13）、仕訳と月の締めは会計 |

**この割り振りは本書の整理です。** どのモジュールに何を持たせるかは、GrowthNow では決まっていません。

[ビジネスアーキテクチャ](../architecture/01-business.md) §1.1 が挙げた受け渡しのうち、生産に関わる 3 つは次の箇所に当たります。

| ビジネスアーキテクチャの箇所 | 本トピックの工程 |
|---|---|
| 1 受注 → 製造指示 | 4 → 5 → 7 → 8 |
| 2 製造・在庫 → 出荷 | 18 → 19 → 20 |
| 3 出荷 → 請求 | 20 → 22 |

**連携機能はどのモジュールでも未実装**（D-08）なので、いまはこの 3 か所が人の手で繋がれていると想定されます（確認はしていません）。

### 4.3 周期が、連携の方式を決める材料になる

モジュールの間でデータをどう渡すか（Q-33）は未決です。§2.5 の周期は、その判断材料になります。

| 受け渡し | 周期 | 要る速さ |
|---|---|---|
| 受注 → 生産管理（4 → 5） | 随時 | すぐ。納期の回答を待たせている |
| 完成 → 在庫 → 販売管理（18 → 19） | 随時 | すぐ。出荷できるかの判断に使う |
| 実績 → 原価 → 会計（15 → 25） | 月次 | 締めに間に合えばよい |

**すべてを即時にする必要はありません。** ただし「どれが随時で、どれが月次でよいか」は、対象の生産形態と顧客の運用で変わります。上の表はモデルケースでの整理です。

### 4.4 役割を人に固定しない

§3.2 のとおり、顧客が小さな会社であれば 1 人が複数の役割を持ちます。権限の設計（成果物 C-3）で、
「役割を部署に固定する」作りにすると、こうした会社で使えません。**既存 830 社の規模の分布を確認していない**（台帳に無い問い。前提になる「830 社は何のサービスの顧客か」は Q-15）ため、どちらに寄せるべきかは分かっていません。

### 4.5 生産形態が変わると、図のどこが変わるか

| 生産形態 | 図の変わる箇所 |
|---|---|
| 見込生産 | 3〜6 が流れの先頭ではなくなる。1 → 2 → 7 が主役になり、注文は「在庫から出す」だけになる |
| 個別受注設計 | 4 と 7 の間に「設計」が入る。部品表が注文ごとにできる。7 は品目ごとではなく注文ごとの手配になる |
| プロセス型 | 15 で複数の製品が同時にできる。12・17 の検査の結果で、ロットごとに使い道が変わる |

---

## 5. 用語

このトピックで初めて出る言葉は少なく、ほとんどは [30](30-seisan-gyomu.md)・[31](31-seisan-kinou.md) に出てきたものです。
**まとめて調べるときは [33 生産管理の用語集](33-seisan-yogo.md) を使ってください。**

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 作業票 | 現場へ出す作業の指示。指図をリリースした結果 | 紙でも画面でも役割は同じ |
| 検収 | 受け取った物が注文どおりだと認めること | 納入とは別の時点。多くの会社が支払や売上計上の起点にする。ただし取適法の対象になる外注では、支払期日は検収ではなく受け取った日から数える |
| 受入 | 届いた物を受け取り、数量を確かめること | 検査の前。まだ使える在庫ではない |
| 納期の回答 | 生産管理が見積もった「いつ納められるか」 | 顧客の希望納期とは別のデータ |
| 締め | その月の数字を確定させること | 締めたあとは原則として動かさない |
| 役割 | 業務上の立場。権限の単位 | 部署や人と 1 対 1 ではない |

---

## 6. 出典

| 内容 | 出典 | 取得方法 |
|---|---|---|
| 日程計画（月別・部門別・日々）、進捗管理、作業伝票の種類（作業票・出庫票・移動票・検査票）、内示、棚卸し | JIS Z 8141:2001 生産管理用語。[kikakurui.com の転載](https://kikakurui.com/z8/Z8141-2001-01.html) | curl で原文取得（46,227 字）。**旧版** |
| 指図のリリース・着手・完了報告・終了という状態と、品質検査・入庫がそのあとに続くこと | [Microsoft Learn: Production process overview](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) | curl で原文取得（13,718 字、英語版） |
| 外注先への明示と、受け取りから 60 日以内の支払期日 | [e-Gov 法令検索: 昭和三十一年法律第百二十号](https://laws.e-gov.go.jp/law/331AC0000000120)（取適法 第 3・4 条） | 法令 API で条文を取得（11,715 字） |
| D-07 / D-08 / Q-15 / Q-29 / Q-31 / Q-33 / Q-39 / Q-40、成果物 B-3・C-3 | [未決事項台帳](../open-questions.md) / [成果物一覧](../requirements-deliverables.md) | — |
| **§2.1 の想定、26 工程の区切り方と順序、だれが担当するか、いつ行うか（周期）、§2.4 の「機能」列の対応付け、§2.6、§2.7、§3、§4.2 のモジュールへの割り振り、§4.3、§4.5、§5 の説明** | **外部の一次情報を取得していない**。モデルの知識と、こちらの整理に基づく記述 | — |

出典は [30](30-seisan-gyomu.md)・[31](31-seisan-kinou.md) を書いたときに取得した原文を使っています。このトピックのために新しく取得したものはありません。

---

## 7. 未確認事項

1. **業務の流れそのものに、一次情報の裏付けがない。** 26 工程の区切り方、担当、周期は一般的な知識から組み立てたモデルケースで、特定の会社や文献で確かめていない
2. **顧客の実際の業務を見ていない。** 部門の分かれ方、兼務の実態、周期（所要量計算を週次で回しているか等）は未確認
3. **既存の生産管理アプリ（PoC）の画面の流れを見ていない**（Q-29）。26 工程のうち、どれが既に画面になっているか分からない
4. **立場が 9 つで足りるかは分からない。** 設計・生産技術・物流・外注管理を別の立場にしている会社もある。図には設計が入っていない（§2.6 に 1 行あるだけ）
5. **工程 22（売上の計上と請求）を経理の仕事にした**のは仮の置き方で、営業の事務が担う会社も多い。販売管理の入門（第 2 部）を書くときに見直す
6. **§3.2 の「兼ねてはいけない組み合わせ」は例を 1 つ挙げただけ**で、内部統制の基準と突き合わせていない
7. **§4.2 の「人の手で繋がれている」は想定**で、確認していない（[ビジネスアーキテクチャ](../architecture/01-business.md) §5 と同じ）
8. 成果物 B-3 に生産のシナリオを足すかどうかは**決めていない**。提案として書いただけで、成果物一覧は変更していない
9. 見込生産・個別受注設計・プロセス型の流れは**図にしていない**（§4.5 の表だけ）
10. **§4.2 のモジュールへの割り振りと、§2.4 の「機能」列の対応付けは本書の整理**で、GrowthNow の既存モジュールの範囲とは照らし合わせていない
11. 検査と入庫の順序（17 検査 → 18 入庫）は本書の想定。Dynamics 365 では完了報告で在庫が増え、品質検査はそのあとに行う流れも取れる。どちらにするかは製品の設計で決まる
