# 00 — アーキテクチャ全体像（ブループリント）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ |
| 文書 ID | **AR-00** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | B-1・E-1・E-8・G-3 |
| 対象 | GrowthNow の製品構造。何をどこに置き、どこが何の正本になるか |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ビジネスアーキテクチャ](01-business.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

---
## 0. この文書の立ち位置

**「どう作るか」のうち、製品の構造を扱う文書群。** 開発の仕組み（AI 駆動開発の標準化）は
[システムインプリメント設計](../system-implementation-design.md)、進め方は
[PJ 運営ガイド](../pj-operation-guide.md)が扱う。

<!-- diagram:o-01 -->

<svg viewBox="0 -28 1084 400" role="img" aria-label="ERP の文書の関係。左から、入力・計画・基準・状態・成果の順に読む。緑の太い枠が、いま開いている文書。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aPO" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bPO" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="176" height="326" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="222" y="0" width="190" height="326" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="458" y="0" width="222" height="326" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="726" y="0" width="150" height="326" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="922" y="0" width="162" height="326" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M166 180 L199 180 L199 98 L232 98" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M317 126 L317 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M402 180 L468 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M435 180 L435 58 L468 58" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M435 180 L435 116 L468 116" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M435 180 L435 232 L468 232" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M435 180 L435 290 L468 290" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M670 58 L703 58 L703 180 L731 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M670 116 L703 116 L703 180 L731 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M670 174 L703 174 L703 180 L731 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M670 232 L703 232 L703 180 L731 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M670 290 L703 290 L703 180 L731 180" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M871 180 L899 180 L899 122 L932 122" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <path d="M1003 156 L1003 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aPO)"/>
  <text x="88" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">入力</text>
  <text x="317" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">計画</text>
  <text x="569" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">基準</text>
  <text x="801" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">状態</text>
  <text x="1003" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">成果</text>
  <rect x="10" y="152" width="156" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="88" y="175.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="88" y="193.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ブループリント</text>
  <rect x="232" y="70" width="170" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="317" y="102.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">プログラム計画</text>
  <rect x="232" y="152" width="170" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="317" y="176" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">事前整理の計画</text>
  <text x="317" y="193" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM-02 2027-01-31 まで</text>
  <rect x="468" y="34" width="202" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="569" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PJ 運営ガイド</text>
  <text x="569" y="71" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM-01 どう進めるか</text>
  <rect x="468" y="92" width="202" height="48" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="569" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アーキテクチャ</text>
  <text x="569" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どう作るか: 製品の構造</text>
  <rect x="468" y="150" width="202" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="569" y="170" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
  <text x="569" y="187" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どう作るか: 開発の仕組み</text>
  <rect x="468" y="208" width="202" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="569" y="228" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">成果物一覧</text>
  <text x="569" y="245" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM-03 何を出すか</text>
  <rect x="468" y="266" width="202" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="569" y="286" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">図の棚卸し</text>
  <text x="569" y="303" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM-05 どんな図があるか</text>
  <rect x="731" y="146" width="140" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="801" y="167.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未決事項台帳</text>
  <text x="801" y="184.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM-04 決まったことと</text>
  <text x="801" y="201.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決まっていないこと</text>
  <rect x="932" y="88" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1003" y="109.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要件定義書</text>
  <text x="1003" y="126.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 月の PJ 開始後</text>
  <text x="1003" y="143.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">に書く</text>
  <rect x="932" y="204" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1003" y="225.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">概要設計書</text>
  <text x="1003" y="242.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件が固まった</text>
  <text x="1003" y="259.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">章から書く</text>
  <text x="10" y="354" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="342" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="354" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">いま開いている文書（シリーズの 1 本を含む）</text>
  <text x="1074" y="354" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)">台帳に載っていない未決は「決まった」ものとして扱われる</text>
</svg>

<!-- /diagram:o-01 -->

### このシリーズの構成

| # | 成果物名 | 記載概要 | 状態 |
|---|---|---|---|
| 00 | **全体像**（本書） | 全体イメージ詳細（図 A-20）とシステムアーキテクチャ全体図（図 A-01）、既存アプリの成熟度、製品構成 | 作成中 |
| 01 | [ビジネスアーキテクチャ](01-business.md) | 業務の何が減り、何が売上になるか | 作成中 |
| 02 | [システム構成](02-system.md) | 正本・連携・データベース・レイヤーの切り方 | 作成中 |
| 03 | [インフラ構成](03-infrastructure.md) | 使う技術とサービス、データの流れ | 作成中 |
| 04 | [データモデル — マスタと取引](04-data.md) | ゴールデンマスタにするマスタと各アプリに残すマスタ、共通にする取引と取引テーブルの汎化 | 作成中 |
| 05 | [データの置き場所と管理](05-data-future.md) | サービス HUB・データ HUB と同期 API、意味（メタデータ）の管理 | 作成中 |
| 06 | [AI 駆動開発の将来像](06-ai-driven-future.md) | 業務とデータの知識を Claude Code に渡し、データモデルとアプリ構成を作らせる仕組み | 作成中 |

全体イメージ詳細とシステムアーキテクチャ全体図は [PJ 運営ガイド](../pj-operation-guide.md) §1 にも載せた。詳細は本シリーズに書く。

---
## 1. アーキテクチャ全体図

GrowthNow の全体像を 2 枚の図で示す。

| 図 | 分かること |
|---|---|
| 全体イメージ詳細（図 A-20。§1.1） | 事業・製品・開発・請負が、どう支え合うか |
| システムアーキテクチャ全体図（図 A-01。§1.2） | 製品の中で、何をどこに置き、どこが何の正本になるか |

図には名前と関係だけを描き、細かい中身は図の後の表に書く。

### 1.1 全体イメージ詳細（図 A-20）

全体イメージ詳細は、GrowthNow のブループリント（オーナー提供の全体イメージ図）と同じ並びで、事業・製品・開発・請負と右列の数字（現状・目標・収益源）を 1 枚にした図だ。**下の段が上の段を支える。** 上から、ユーザー企業 → AX 化 → GrowthNow 本体 → データモデルと AI 駆動開発（作り方） → 開発 / インフラ環境 → 請負・受託・SES の順。各段の中身は §1.3 の表にまとめた。

**図 A-20** GrowthNow 全体イメージ詳細

<!-- diagram:a-20 -->

<svg viewBox="0 -28 1084 896" role="img" aria-label="GrowthNow の全体。下から、請負・受託・SES と開発の環境が GrowthNow 本体を支え、本体が AX 化を支え、ユーザー企業へ届く。右の列は事業の数字。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aOV" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bOV" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="846" height="72" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="104" width="846" height="132" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="268" width="846" height="296" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="596" width="846" height="70" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="680" width="846" height="70" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="764" width="846" height="70" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="878" y="0" width="206" height="834" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M216.25 350 L216.25 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M394.75 350 L394.75 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M573.25 350 L573.25 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M751.75 350 L751.75 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M367 430 L367 462" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M602 485 L642 485" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 104 L160 72" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 268 L160 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 596 L160 564" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 790 L856 790 L856 631 L846 631" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 808 L868 808 L868 407 L846 407" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M868 407 L868 170 L846 170" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <circle cx="18" cy="30" r="9.5" fill="var(--text)"/>
  <text x="18" y="34.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="34" y="35" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ユーザー企業</text>
  <text x="34" y="53" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">企業ごとに分離</text>
  <rect x="132" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="186.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">A 社</text>
  <rect x="251" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="305.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">B 社</text>
  <rect x="370" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="424.5" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="424.5" y="49" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者に数える</text>
  <rect x="489" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="543.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">C 社</text>
  <rect x="608" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="662.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">D 社</text>
  <rect x="727" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="781.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">E 社</text>
  <circle cx="18" cy="164" r="9.5" fill="var(--text)"/>
  <text x="18" y="168.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="34" y="169" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AX 化</text>
  <text x="34" y="187" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務を変える</text>
  <rect x="132" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="246" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <rect x="370" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="137" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ユーザー固有アドオン環境</text>
  <text x="484" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客ごとの改修を本体の外に置く</text>
  <rect x="608" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="722" y="137" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">公開 API・Webhook</text>
  <text x="722" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部の開発者の入口</text>
  <rect x="132" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="246" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ AI エージェント・AI フリー開発</text>
  <text x="246" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code で実施</text>
  <rect x="370" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="484" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ BI ツール不要・コンサル不要</text>
  <text x="484" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実体は組み込み BI</text>
  <rect x="608" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="722" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ キントーン化</text>
  <text x="722" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客がアプリを改修できる</text>
  <circle cx="18" cy="410" r="9.5" fill="var(--text)"/>
  <text x="18" y="414.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <text x="34" y="415" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="34" y="433" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">本体</text>
  <text x="132" y="288" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全業務アプリと全データを保有する（★）。中の構成は図 A-01</text>
  <rect x="132" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="216.25" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP</text>
  <text x="216.25" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売・生産・店舗・購買</text>
  <rect x="310.5" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="394.75" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="394.75" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の確定</text>
  <rect x="489" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="573.25" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM・GW</text>
  <text x="573.25" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人事・給与・評価</text>
  <rect x="667.5" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="751.75" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="751.75" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群の分け方は仮</text>
  <rect x="132" y="384" width="704" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="403" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB</text>
  <text x="484" y="420" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">複数のアプリがすぐに使う共通の処理。アプリどうしは直接つながない</text>
  <rect x="132" y="462" width="470" height="46" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="367" y="481" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">★ データ HUB</text>
  <text x="367" y="498" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社で唯一の正式なデータ</text>
  <rect x="642" y="462" width="194" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="739" y="481" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析・活用</text>
  <text x="739" y="498" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データレイク・組み込み BI</text>
  <rect x="132" y="520" width="704" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="541.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断: 認証・テナント ／ 監査・記録・法令 ／ 運用</text>
  <text x="375" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した結果</text>
  <circle cx="18" cy="631" r="9.5" fill="var(--text)"/>
  <text x="18" y="635.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <text x="34" y="636" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">作り方</text>
  <rect x="132" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="305.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データモデル</text>
  <text x="305.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタと取引の型をそろえる</text>
  <rect x="489" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="662.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="662.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が決め、Claude Code が作り、GitHub で確かめる</text>
  <circle cx="18" cy="709" r="9.5" fill="var(--text)"/>
  <text x="18" y="713.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <text x="34" y="714" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">環境</text>
  <text x="34" y="732" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">開発・本番</text>
  <rect x="132" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="198.4" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="198.4" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番</text>
  <rect x="274.8" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="341.2" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Vercel</text>
  <text x="341.2" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC 段階</text>
  <rect x="417.6" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="484" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本</text>
  <rect x="560.4" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="626.8" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Docker</text>
  <text x="626.8" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発環境</text>
  <rect x="703.2" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="769.6" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="769.6" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI の作業場</text>
  <circle cx="18" cy="793" r="9.5" fill="var(--text)"/>
  <text x="18" y="797.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <text x="34" y="798" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">請負・受託</text>
  <text x="34" y="816" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SES を含む</text>
  <rect x="132" y="774" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="198.4" y="794.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP</text>
  <text x="198.4" y="812.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">カスタマイズ</text>
  <rect x="274.8" y="774" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="341.2" y="794.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現行レガシーの</text>
  <text x="341.2" y="812.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX 移行</text>
  <rect x="417.6" y="774" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="803.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">他新規開発</text>
  <rect x="560.4" y="774" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="626.8" y="803.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SES</text>
  <rect x="703.2" y="774" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="769.6" y="803.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 受託開発</text>
  <text x="170" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート</text>
  <text x="170" y="257" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">製品の上で AI が業務を回す</text>
  <text x="170" y="585" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">作って反映する</text>
  <text x="840" y="761" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">業務の知識を渡す</text>
  <text x="840" y="585" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">将来の移行（中身は未決）</text>
  <text x="981" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">事業の数字</text>
  <rect x="888" y="34" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="59" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">市場</text>
  <text x="981" y="76" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法人 233 万社</text>
  <text x="981" y="93" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業 163 万社</text>
  <text x="981" y="110" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">労働者 7,000 万人</text>
  <rect x="888" y="170" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">目標</text>
  <text x="981" y="212" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">120 億 / 5 年以内</text>
  <text x="981" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@8,000 円（20 倍）</text>
  <text x="981" y="246" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社数・ライセンスは同じ</text>
  <rect x="888" y="306" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="331" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現状クラウドサービス</text>
  <text x="981" y="348" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">6 億（@400 円/月）</text>
  <text x="981" y="365" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万ライセンス</text>
  <text x="981" y="382" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年額かは未確認</text>
  <rect x="888" y="442" width="186" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="468" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">比較</text>
  <text x="981" y="485" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">D365 BC</text>
  <text x="981" y="502" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@20,000 円/月</text>
  <text x="981" y="519" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAS 初期 7,000 万円</text>
  <text x="981" y="536" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ランニング 1,000 万円</text>
  <text x="981" y="553" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（@16,000 円/月）</text>
  <rect x="888" y="614" width="186" height="110" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="639.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">収益源</text>
  <text x="981" y="656.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ライセンスフィー</text>
  <text x="981" y="673.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">初期移行費用</text>
  <text x="981" y="690.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受託追加開発</text>
  <text x="981" y="707.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX コンサルフィー</text>
  <text x="10" y="856" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="844" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">★ ブループリントの黄色の網掛け（1 月の主な対象）</text>
  <rect x="400.88" y="844" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="432.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <path d="M502.88 852 L536.88 852" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="542.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">支える・渡す</text>
  <path d="M636.88 852 L670.88 852" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <text x="676.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来の移行</text>
</svg>

<!-- /diagram:a-20 -->

ブループリントに無く、この図で足したもの: 横断の 3 つ、サービス HUB・データ HUB、データモデル、AI 駆動開発、購買・店舗（Q-31: 店舗管理・購買の扱い）、SES と業務の知識。

### 1.2 システムアーキテクチャ全体図（図 A-01）— 何をどこに置くか

システムアーキテクチャ全体図は、全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段を拡大し、何をどこに置き、どこが何の正本になるかを示した図だ。上から下へ、利用者の要求が通る順に読む。

**図 A-01** GrowthNow システムアーキテクチャ全体図

<!-- diagram:a-01 -->

<svg viewBox="0 -28 1084 906" role="img" aria-label="GrowthNow 本体の構成。利用者は入口を通って業務アプリを使う。アプリどうしは直接つながず、すぐに要る処理はサービス HUB、確定した取引とマスタはデータ HUB を通す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aAR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAR" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="66" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="98" width="1084" height="66" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="196" width="1084" height="128" rx="4" fill="var(--bg4)" stroke="none"/>
  <line x1="150" y1="222" x2="600" y2="222" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="612" y1="222" x2="754" y2="222" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="766" y1="222" x2="908" y2="222" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="920" y1="222" x2="1062" y2="222" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="384" width="1084" height="112" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="556" width="1084" height="112" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="700" width="1084" height="60" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="774" width="1084" height="60" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M298 57 L298 107" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M606 57 L606 107" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M914 57 L914 107" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M606 155 L606 196" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M252.75 324 L252.75 400" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M488.25 324 L488.25 400" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M959.25 400 L959.25 324" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M723.75 400 L723.75 340 L683 340 L683 308" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M856.5 440 L826.5 440" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M488.25 480 L488.25 526 L606 526 L606 572" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M1073 324 L1073 526 L914 526 L914 572" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M298 572 L298 526 L140 526 L140 324" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M606 652 L606 709" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="10" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="10" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <rect x="150" y="9" width="296" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="298" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">社員・店舗スタッフ</text>
  <text x="298" y="46" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面</text>
  <rect x="458" y="9" width="296" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="606" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客企業の利用者</text>
  <text x="606" y="46" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業 SSO</text>
  <rect x="766" y="9" width="296" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="914" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部システム・取引先</text>
  <text x="914" y="46" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API</text>
  <text x="10" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <text x="10" y="138" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口</text>
  <rect x="150" y="107" width="912" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="606" y="127" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ</text>
  <text x="606" y="144" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">すぐに返す処理の、ただ 1 つの入口（認証・テナント確定・監査・課金計測）</text>
  <rect x="987.2" y="98" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1022.6" y="111.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <text x="10" y="216" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="10" y="236" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="10" y="254" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <rect x="150" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="221" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="221" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <rect x="304" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="375" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="375" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <rect x="371.2" y="231" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="406.6" y="244.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="458" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="529" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="529" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="525.2" y="231" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="560.6" y="244.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="612" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="683" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="683" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="679.2" y="231" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="714.6" y="244.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="766" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="837" y="261" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人事・労務・評価</text>
  <text x="837" y="279" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与・タレント</text>
  <text x="837" y="296" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="920" y="240" width="142" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="991" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="991" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="987.2" y="231" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1022.6" y="244.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="152" y="216" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ERP</text>
  <text x="614" y="216" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">会計</text>
  <text x="768" y="216" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">HCM</text>
  <text x="922" y="216" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">勤怠・経費・明細</text>
  <text x="10" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="10" y="424" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="10" y="442" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <rect x="28.16" y="461" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="60.08" y="474.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <rect x="150" y="400" width="205.5" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="252.75" y="427.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="252.75" y="444.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリから</text>
  <text x="252.75" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">すぐに読み書きする</text>
  <rect x="385.5" y="400" width="205.5" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="488.25" y="427.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="488.25" y="444.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の照会・引当</text>
  <text x="488.25" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">与信・承認は候補</text>
  <rect x="621" y="400" width="205.5" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="723.75" y="427.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="723.75" y="444.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の結果を仕訳にして</text>
  <text x="723.75" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計へ渡す 1 本の道</text>
  <rect x="856.5" y="400" width="205.5" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="959.25" y="427.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="959.25" y="444.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">変更をアプリへ</text>
  <text x="959.25" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知らせる</text>
  <text x="10" y="576" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="10" y="596" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="10" y="614" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="10" y="632" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <rect x="150" y="572" width="296" height="80" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="298" y="599.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通マスタ（ハブサービス〈MDM〉）</text>
  <text x="298" y="616.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会社・所属部署・社員番号・取引先</text>
  <text x="298" y="633.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目・共通コード・コード対応表</text>
  <rect x="378.16" y="563" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="410.08" y="576.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <rect x="458" y="572" width="296" height="80" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="606" y="599.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">「両方」で持つデータの正式な記録</text>
  <text x="606" y="616.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の数・引当・与信の残りなど（案）</text>
  <text x="606" y="633.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">食い違えばここが正本</text>
  <rect x="766" y="572" width="296" height="80" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="914" y="599.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">確定した取引</text>
  <text x="914" y="616.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・出荷・請求・仕訳・給与・勤怠</text>
  <text x="914" y="633.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はアプリ。結果を同期する</text>
  <rect x="994.16" y="563" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1026.08" y="576.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N27</text>
  <text x="10" y="720" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <text x="10" y="740" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析（将来）</text>
  <rect x="150" y="709" width="912" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="606" y="734.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データレイク・DWH・組み込み BI・意味の目録</text>
  <rect x="987.2" y="700" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1022.6" y="713.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <text x="10" y="794" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="814" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全部の層に効く</text>
  <rect x="150" y="783" width="296" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="298" y="808.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <rect x="458" y="783" width="296" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="606" y="808.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <rect x="766" y="783" width="296" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="914" y="808.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="614" y="184" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">認証した要求だけを通す</text>
  <text x="260.75" y="358" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すぐに照会・更新</text>
  <text x="496.25" y="358" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">引当・残の更新</text>
  <text x="967.25" y="358" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">変更の知らせ</text>
  <text x="731.75" y="358" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を会計へ</text>
  <text x="614" y="545" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した分を同期</text>
  <text x="906" y="545" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">各アプリの確定した取引を同期</text>
  <text x="306" y="545" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">マスタを配信</text>
  <text x="614" y="690" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">写しを送る</text>
  <text x="10" y="858" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="846" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="858" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">正式なデータを置く所</text>
  <rect x="224.0" y="846" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="256" y="858" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="326.0" y="845" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="344.0" y="858.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="368" y="858" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決。番号は下の表</text>
  <path d="M498.0 854 L532.0 854" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aAR)"/>
  <text x="538" y="858" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐにやり取りする</text>
  <path d="M668.0 854 L702.0 854" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="708" y="858" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">時間・日次で写す</text>
  <text x="1074" y="858" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">L2・L7 は図 A-19</text>
</svg>

<!-- /diagram:a-01 -->

- **連携は 2 つの HUB を通す**。サービス HUB（SoE・リアルタイムの中継点）とデータ HUB（SoR・唯一の正式データ）だ（[データの置き場所と管理](05-data-future.md) §1.0）。アプリどうしは直接つながない
- **正本**: 「両方」で持つデータはデータ HUB（D-13）、個別の取引はアプリで、結果をデータ HUB へ同期する（D-14）。データ HUB には業務ロジックの結果だけを残す（D-15）。マスタもデータ HUB に置くのは、データの置き場所と管理 §1.0 からの解釈。マスタを登録・変更する場所は未決（N26）
- **未決**: サービス HUB の方式（N21）、マスタの登録の場所（N26）、データ HUB の置き場所と同期の間隔（N27）、DWH（Q-32）、テナント分離（Q-03）
- **技術前提**: Python / PostgreSQL。生産管理は Java と仮置き（Q-38: 言語を Python に統一するか）。図はマスタの持ち方（Q-02）と既存の販売管理（Q-29）を 1 つの形で描いている（[確認事項一覧](../verification-items.md) の AR-00-1）
- **連携機能はどのアプリでも未実装**（§2）。図は目指す構成を描いた
- **図に描いていないこと**: サービス HUB の中は、案 A・B に共通する機能の並びだけを描いた。サービスの切り方・入口の位置・MDM との関係は描いていない。顧客が改修する仕組み（L2。改修できる範囲は Q-01 で未決）は図 A-20 の AX 化の段にある

図の部品と、いま想定している技術。

| 部品 | 使う技術（想定） | 決まっていないこと |
|---|---|---|
| 画面 | TypeScript。S3 + CloudFront で配る | 画面の枠組み |
| 企業 SSO | Cognito（SAML / OIDC） | — |
| API ゲートウェイ | 自作と仮置き（[インフラ構成](03-infrastructure.md)） | テナント分離の方式（Q-03） |
| 販売管理 | Python | — |
| 生産管理 | Java と仮置き | 言語を Python に統一するか（Q-38） |
| 店舗管理・購買 | 未確認 | 既存の有無と中身、購買を対象にするか（Q-31） |
| 会計 | 未確認。仕訳を受ける側で、書けるのは仕訳ゲートウェイだけ | どの群に置くか（Q-39） |
| 勤怠・経費・明細 | 未確認 | どの群に置くか（Q-39） |
| 同期 API | REST + JSON・OpenAPI。認証は Cognito の JWT | サービス HUB の方式（N21: 案 A / B / 折衷） |
| 共通トランザクション | 7W2H で汎化（[データモデル](04-data.md) §5.6）。採番・冪等・引当・与信残 | 与信・承認を入れるか（N22・N3） |
| 仕訳ゲートウェイ | イベント → 仕訳ゲートウェイ → 会計の 1 経路だけ | — |
| イベント | Outbox → EventBridge・SQS（仮） | — |
| 共通マスタ | ハブサービス（MDM）と Aurora PostgreSQL の hub スキーマ | マスタの登録の場所（N26）、マスタの持ち方（Q-02） |
| 確定した取引 | Aurora PostgreSQL の 1 クラスタに、各アプリのスキーマ（sales・production・hcm・accounting・ext・integration）も同居と仮置き | 同じ DB か別か、同期の間隔（N27） |
| 原本（画像・動画・帳票） | S3。改ざん防止は S3 Object Lock | — |
| 分析（将来） | S3 データレイク（Iceberg）、Redshift Serverless が候補、Glue Data Catalog（意味の正本。原本は GitHub。N7）、組み込み BI、非構造データの処理（OCR・文字起こし） | DWH を作るか（Q-32）、バッチか CDC か、指標の定義（Q-06） |

サービス HUB だけで持つものは、採番の連番・冪等キー・送り状態で、業務の記録ではない。マスタの参照は基準日を必須にする（履歴が崩れるため）。

### 1.3 段ごとの対応 — ブループリントの言葉と、書き込んだ中身

| 段 | ブループリントの言葉 | 書き込んだ中身 | 出典 | 決まっていないこと |
|---|---|---|---|---|
| ユーザー企業 | A〜E 社、AI、市場の数字 | 企業ごとにテナント。社員・現場・管理部門が使い、企業の中の AI も利用者に数える | ブループリント | 「AI」の雲が何を指すか |
| AX 化 | AX 化、AX コンサルティング、★AI エージェント・AI フリー開発、★BI ツール不要・コンサル不要、★キントーン化 | AI エージェント・AI フリー開発は Claude Code で実施し、過去のアーキテクチャと業務知識は AWS 側に持つ（オーナー方針）。製品の中の AI も Claude Code と Claude に寄せる（D-11）。BI ツール不要の実体は組み込み BI。キントーン化は顧客がアプリを改修できる仕組み（D-02）。AX コンサルティングは収益源（AX コンサルフィー） | D-01・D-02・D-11、[AI 駆動開発の将来像](06-ai-driven-future.md)、[インフラ構成](03-infrastructure.md) §4・§5 | Claude を呼ぶ経路（Bedrock か API か）とカスタマイズの形、知識の原本を GitHub と AWS のどちらに置くか、DWH（Q-32）、キントーン化の実現方式 |
| アドオン | ユーザー固有アドオン環境（サードパーティ化） | 顧客改修機構（Lambda）・ext スキーマ・ノーコード設定。公開 API・Webhook | [システム構成](02-system.md) §4 L2・§6 | 顧客が改修できる範囲（Q-01）、外部向けの入口 |
| 本体: 入口 | テナント方式、ツール | 画面（TypeScript）・企業 SSO（Cognito）・API ゲートウェイ | システム構成 §4、インフラ構成 §4 | テナント分離の水準（Q-03）、画面の枠組み、「ツール」の中身（D365 の比較の吹き出しが指す箱） |
| 本体: 業務アプリ | ERP、会計、HCM・GW、勤怠・経費・明細 | ERP は自社サービスに請負の分が加わって増える。販売（Python・ベータ）、生産（Java と仮置き・PoC）、店舗・購買、会計、HCM、勤怠・経費・明細（群の分け方は仮。Q-39。右の列の「現状クラウドサービス」はここから矢印が出ている）。言語の混在は業務アプリとサービス HUB の間の 1 本に限る | §2・§3、システム構成 §4 | 店舗管理・購買の扱い（Q-31）、言語（Q-38）、会計・経費・明細の群（Q-39） |
| 本体: サービス HUB | （無し） | SoE・リアルタイムの中継点。同期 API・共通トランザクション（在庫の移動・引当・ロット、伝票の連結）・イベント（段階制）・仕訳ゲートウェイ。アプリどうしは直接つながずここを通す | [データモデル](04-data.md) §5、[データの置き場所と管理](05-data-future.md) §1 | N21（方式）、Q-40（範囲） |
| 本体: データ HUB・分析 | ★全データを保有 | データ HUB（SoR・唯一の正式データ）: ハブサービス（MDM）と Aurora PostgreSQL。業務ロジックの結果だけを残す（D-15）。「両方」で持つデータはここが正本（D-13）、取引はアプリが正本で結果を同期（D-14）。マスタも置くのはデータの置き場所と管理 §1.0 からの解釈（登録の場所は未決）。分析（将来）: S3・Redshift・組み込み BI・Glue、S3 Object Lock | データの置き場所と管理 §1.0、インフラ構成 §4.1・§5 | マスタの登録の場所（N26）、データ HUB の置き場所と同期の間隔（N27）、マスタの持ち方（Q-02）、DWH（Q-32） |
| 本体: 横断 | （無し） | A 認証・テナント（L1 で識別 → 入口で確定 → データ段で RLS の 3 点）、B 監査・法令（操作の記録・訂正削除の履歴・電帳法・インボイス）、C 運用（ジョブ・監視・課金計測・リリース） | システム構成 §4 | — |
| データモデル | （無し） | 縦 5 段（リファレンス・リソース・関係・ビジネスルール・取引と残高）× 横 4 列（自社組織・取引先・品目・横断）とテナントの軸。ゴールデンマスタ 23・共通コード 14 | データモデル §1・§3.3 | データモデルの未決（N1〜N6） |
| AI 駆動開発 | （無し） | 人 → Claude Code → GitHub → Actions → AWS と、行き来する札 8 種。過去の受託開発・SES の業務知識を Claude Code が読む | AI 駆動開発の将来像 §2・§4、[システムインプリメント設計](../system-implementation-design.md) §2 | プログラムの作り方、過去の知識を使ってよい範囲（N31） |
| 開発 / インフラ環境 | インフラ環境（AWS、Vercel、GitHub） | 本番は AWS、Vercel は PoC 段階で使う（D-12）。OS・ミドルは Ubuntu、開発環境は Docker（ともに仮置き）。Claude Code・PostgreSQL・言語（Python・Java）を足した | D-01・D-12、インフラ構成 §4・§5・§9 | PoC から本番へ移す扱い、Docker の使い方 |
| 請負・受託・SES | ERP カスタマイズ、現行レガシー AX マイグレーション、他新規開発、AI 受託開発 | 4 つに SES を足した。ERP カスタマイズはアドオン環境に載せる。収益は、レガシーの移行が初期移行費用、新規開発が受託追加開発。業務知識を AI 駆動開発へ渡す線と、本体・AX 化への線（将来の移行）を描いた | ブループリント、オーナー方針 | 製品とどう線を引くか（Q-01）、何をいつどう移すか |

---
## 2. いま何がどこまでできているか

既存アプリの状況（オーナーからの聞き取り。[確認事項一覧](../verification-items.md) の AR-00-2）。

**図 A-02** 業務アプリの成熟度

<!-- diagram:a-02 -->

<svg viewBox="0 -28 1084 380" role="img" aria-label="業務アプリごとの出来上がりの段階と、ほかのアプリとの連携。連携はどのアプリでも未実装。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aMT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bMT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="52" width="1084" height="40" rx="4" fill="var(--bg4)" stroke="none"/>
  <line x1="305.0" y1="72" x2="755.0" y2="72" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="72" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="455.0" cy="72" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="605.0" cy="72" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="755.0" cy="72" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <rect x="0" y="96" width="1084" height="40" rx="4" fill="var(--bg2)" stroke="none"/>
  <line x1="305.0" y1="116" x2="755.0" y2="116" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="116" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="455.0" cy="116" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="605.0" cy="116" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <circle cx="755.0" cy="116" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="140" width="1084" height="40" rx="4" fill="var(--bg4)" stroke="none"/>
  <line x1="305.0" y1="160" x2="755.0" y2="160" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="160" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="455.0" cy="160" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <circle cx="605.0" cy="160" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="755.0" cy="160" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="184" width="1084" height="40" rx="4" fill="var(--bg2)" stroke="none"/>
  <line x1="305.0" y1="204" x2="755.0" y2="204" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="204" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <circle cx="455.0" cy="204" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="605.0" cy="204" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="755.0" cy="204" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="228" width="1084" height="40" rx="4" fill="var(--bg4)" stroke="none"/>
  <line x1="305.0" y1="248" x2="755.0" y2="248" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="248" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <circle cx="455.0" cy="248" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="605.0" cy="248" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="755.0" cy="248" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="272" width="1084" height="40" rx="4" fill="var(--bg2)" stroke="none"/>
  <line x1="305.0" y1="292" x2="755.0" y2="292" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="305.0" cy="292" r="9" fill="var(--text)" stroke="var(--text)" stroke-width="1.6"/>
  <circle cx="455.0" cy="292" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="605.0" cy="292" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <circle cx="755.0" cy="292" r="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="530" y="18" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アプリ単体の出来上がり</text>
  <text x="960" y="18" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ほかのアプリとの連携</text>
  <text x="305" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">未確認・未着手</text>
  <text x="455" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">PoC</text>
  <text x="605" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">ベータ版</text>
  <text x="755" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">ほぼ完成</text>
  <text x="10" y="77" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人事・労務・評価・給与・タレント</text>
  <text x="960" y="77" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="121" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="960" y="121" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="165" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="960" y="165" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="209" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="960" y="209" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="253" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="960" y="253" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="297" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="960" y="297" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未実装</text>
  <text x="10" y="340" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">大きい丸が、いまの段階。オーナーからの聞き取り（2026-12-09）</text>
</svg>

<!-- /diagram:a-02 -->

| 括り | モジュール | 単体機能 | 連携 |
|---|---|---|---|
| **HCM** | 人事・労務・評価・給与・タレマネ | **ほぼ完成** | **未実装** |
| **ERP** | 販売管理 | **ベータ版あり** | **未実装** |
| **ERP** | 生産管理 | **PoC レベル** | **未実装** |
| **ERP** | 店舗管理・購買（Q-31） | 未確認・未着手 | 未実装 |
| 会計 | 会計（群の分け方は仮。Q-39） | 未確認 | 未実装 |
| 勤怠・経費・明細 | 勤怠 / 経費 / 明細発行 | 未確認（群の分け方は仮。Q-39: 会計・勤怠・経費・明細をどの群に置くか） | 未実装 |

**この表で見るべきは右の列だ。** 1 つも埋まっていない。

> **HCM がほぼ完成していながら、連携だけが残っている。** これがこの案件の構図を
> 端的に示している。モジュールを個別に完成させても、繋ぐ仕組みが無ければ
> **「全業務アプリ＋全データを保有」は成立しない。**

### 2.1 これが示すこと

| # | 読み取り |
|---|---|
| 1 | **残っている仕事の本体は連携層**（§1.2 のシステムアーキテクチャ全体図の中央、2 つの HUB）。モジュールの作り込みではない |
| 2 | 1 月の要件定義・概要設計は、**連携層の設計に重心を置くべき** |
| 3 | HCM が先行しているので、**最初の連携は HCM ↔ 会計（人件費の仕訳）が現実的**。相手が無いと検証できない |
| 4 | 生産管理が PoC レベルなので、**ここだけ要件定義のやり方が違う**（As-Is が薄く、To-Be を書く比重が高い） |

> **「既存アプリのブラッシュアップ」という言葉の意味が、モジュールごとに違う。**
> HCM は仕上げ、販売管理は改良、生産管理は実質これから作る。
> 同じ扱いで工数を見積もると外す。

---
## 3. 製品構成 — 業務アプリと 2 つの HUB

| 括り | 中身 |
|---|---|
| **ERP** | 販売管理 / 生産管理 / 店舗管理・購買（購買を対象にするかは Q-31 で未決） |
| **会計** | 会計（群の分け方は仮。Q-39） |
| **HCM** | 人事 / 労務管理 / 評価制度 / 給与管理 / タレントマネジメント（人の管理） |
| **勤怠・経費・明細** | 勤怠管理 / 経費管理 / 明細発行（群の分け方は仮。Q-39: 会計・勤怠・経費・明細をどの群に置くか） |
| **2 つの HUB** | サービス HUB（リアルタイムの共通）とデータ HUB（ハブサービス〈MDM〉と唯一の正式データ）。どの群も使う |

製品構成の図（図 A-03）は中身がシステムアーキテクチャ全体図と重なるため、図 A-01（§1.2）に 1 枚にまとめた。どの群のどのアプリも、アプリどうしは直接つながず、2 つの HUB を通す。

決まっていないのは、サービス HUB の方式（N21）、マスタの登録の場所（N26）、データ HUB の置き場所と同期の間隔（N27）、サービス HUB に与信・承認を入れるか（N22・N3）。

**共通にするのはマスタだけではない。** 在庫のように複数のアプリが即時に見る取引は、どれか 1 つのアプリの中には置けない。サービス HUB の共通トランザクションで扱い、正式な記録はデータ HUB に残す（「両方」で持つデータ、D-13）。

**どこまで HUB に上げるかが、この製品の設計そのものだ。** 上げすぎると各アプリが身動きできず、上げ足りないと統合が成立しない（Q-40: MDM にどこまで上げるか）。

---
## 関連

- [ビジネスアーキテクチャ](01-business.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [データモデル](04-data.md)
- [データの置き場所と管理](05-data-future.md)
- [AI 駆動開発の将来像](06-ai-driven-future.md)
- [PJ 運営ガイド](../pj-operation-guide.md)
- [未決事項台帳](../open-questions.md)
- [図の棚卸し（5W2H）](../diagram-inventory.md)
