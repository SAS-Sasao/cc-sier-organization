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

図は横が段階、縦が領域。太い枠がこの文書で、太い線がこの文書につながる流れを示す。ほかの文書は、名前を押すと開く。

<!-- diagram:o-01 -->

<svg class="dm" viewBox="0 -20.0 776.2 483.3" role="group" aria-label="文書の立ち位置。横が段階、縦が領域。太い枠がこの文書" style="display:block;margin:0 auto;height:auto;width:100%;min-width:1084px;max-width:1084px"><defs><marker id="amdm" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent,#2f6b4f)"/></marker><marker id="asdm" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted,#5d6862)"/></marker></defs><g transform="translate(2,2)"><rect x="0" y="19.0" width="772.2" height="62.1" fill="var(--bg4)"/><text x="2.0" y="29.6" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">PJ 運営</text><text x="2.0" y="93.7" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">ERP 製品</text><rect x="0" y="189.2" width="772.2" height="212.1" fill="var(--bg4)"/><text x="2.0" y="199.8" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">AI 駆動開発</text><text x="2.0" y="413.8" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">学習（どの段階でも読む）</text><g class="dm-p" data-phase="事前整理"><path d="M0.0,0.0 L452.9,0.0 L458.9,7.5 L452.9,15.0 L0.0,15.0 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="226.5" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">事前整理</text></g><g class="dm-p" data-phase="要件定義"><path d="M452.9,0.0 L531.9,0.0 L537.9,7.5 L531.9,15.0 L452.9,15.0 L458.9,7.5 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="495.4" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">要件定義</text></g><g class="dm-p" data-phase="概要設計"><path d="M531.9,0.0 L601.4,0.0 L607.4,7.5 L601.4,15.0 L531.9,15.0 L537.9,7.5 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="569.7" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">概要設計</text></g><g class="dm-p" data-phase="詳細設計"><path d="M601.4,0.0 L653.0,0.0 L659.0,7.5 L653.0,15.0 L601.4,15.0 L607.4,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="630.2" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">詳細設計</text></g><g class="dm-p" data-phase="実装"><path d="M653.0,0.0 L683.8,0.0 L689.8,7.5 L683.8,15.0 L653.0,15.0 L659.0,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="671.4" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">実装</text></g><g class="dm-p" data-phase="リリース"><path d="M683.8,0.0 L735.4,0.0 L741.4,7.5 L735.4,15.0 L683.8,15.0 L689.8,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="712.6" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">リリース</text></g><g class="dm-p" data-phase="運用"><path d="M735.4,0.0 L766.2,0.0 L772.2,7.5 L766.2,15.0 L735.4,15.0 L741.4,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="753.8" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">運用</text></g><path class="dm-e" data-ends="AI-00 PM-02" data-pairs="PM-02&gt;AI-00" d="M271.6,65.3 L276.6,65.3 L276.6,201.9 L285.6,201.9" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>事前整理の計画 → システムインプリメント設計：計画</title></path><path class="dm-e" data-ends="BP PL" data-pairs="BP&gt;PL" d="M128.8,115.9 L133.8,115.9 L133.8,31.7 L142.8,31.7" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>GrowthNow ブループリント → プログラム計画：読み解き</title></path><path class="dm-e" data-ends="AI-05 AI-07 AI-08 RD" data-pairs="AI-05&gt;RD AI-07&gt;RD AI-08&gt;RD" d="M441.4,302.9 L450.9,302.9 L450.9,137.2 L464.4,137.2" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>プロダクトの標準 → 要件定義書：D-2・D-3
顧客からの改修受付 → 要件定義書：C-6
エージェントチームとハーネス → 要件定義書：D-5</title></path><path class="dm-e" data-ends="LB-00 RD" data-pairs="LB-00&gt;RD" d="M441.4,418.2 L446.4,418.2 L446.4,141.9 L464.4,141.9" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>学習ロードマップ → 要件定義書：B-4</title></path><path class="dm-e" data-ends="AI-05 AI-08 BD" data-pairs="AI-05&gt;BD AI-08&gt;BD" d="M441.4,302.9 L529.9,302.9 L529.9,139.5 L543.4,139.5" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>プロダクトの標準 → 概要設計書：G-4
エージェントチームとハーネス → 概要設計書：G-5</title></path><path class="dm-e" data-ends="BD LB-00" data-pairs="LB-00&gt;BD" d="M441.4,418.2 L525.4,418.2 L525.4,142.7 L543.4,142.7" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>学習ロードマップ → 概要設計書：G-4</title></path><path class="dm-e" data-ends="BD RD" data-pairs="RD&gt;BD" d="M520.4,129.8 L543.4,129.8" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>要件定義書 → 概要設計書：の内容を受けて</title></path><path class="dm-e" data-ends="AI-02 AR-06" data-pairs="AR-06&gt;AI-02" d="M128.8,302.9 L285.6,302.9" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>AI 駆動開発の将来像 → 知識からデータモデル・アプリ構成を作る：将来像から方式へ</title></path><path class="dm-e" data-ends="PL PM-02" data-pairs="PL&gt;PM-02" d="M207.2,42.1 L207.2,55.6" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>プログラム計画 → 事前整理の計画：読解・論点</title></path><path class="dm-e" data-ends="AI-00 AI-01 AI-02 AI-03 AI-04 AI-05 AI-06 AI-07 AI-08 AI-09 AI-10" data-pairs="AI-00&gt;AI-01 AI-00&gt;AI-02 AI-00&gt;AI-03 AI-00&gt;AI-04 AI-00&gt;AI-05 AI-00&gt;AI-06 AI-00&gt;AI-07 AI-00&gt;AI-08 AI-00&gt;AI-09 AI-00&gt;AI-10" d="M363.5,212.3 L363.5,225.7" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>システムインプリメント設計 → AI 駆動開発の環境：親からサブへ
システムインプリメント設計 → 知識からデータモデル・アプリ構成を作る：親からサブへ
システムインプリメント設計 → GitHub：親からサブへ
システムインプリメント設計 → クラウド：親からサブへ
システムインプリメント設計 → プロダクトの標準：親からサブへ
システムインプリメント設計 → ドキュメント生成：親からサブへ
システムインプリメント設計 → 顧客からの改修受付：親からサブへ
システムインプリメント設計 → エージェントチームとハーネス：親からサブへ
システムインプリメント設計 → BDD のループ：親からサブへ
システムインプリメント設計 → ハーネスの知見集：親からサブへ</title></path><path class="dm-e" data-ends="AR-00 PM-02" data-pairs="PM-02&gt;AR-00" d="M271.6,65.3 L276.6,65.3 L276.6,95.9 L285.6,95.9" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="2.4" stroke-linejoin="round" marker-end="url(#amdm)"><title>事前整理の計画 → アーキテクチャ全体像：計画</title></path><path class="dm-e" data-ends="AR-00 AR-01 AR-03 AR-04 AR-05 RD" data-pairs="AR-00&gt;RD AR-01&gt;RD AR-03&gt;RD AR-04&gt;RD AR-05&gt;RD" d="M441.4,129.8 L464.4,129.8" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="2.4" stroke-linejoin="round" marker-end="url(#amdm)"><title>アーキテクチャ全体像 → 要件定義書：B-1
ビジネスアーキテクチャ → 要件定義書：B-2・B-3
インフラ構成 → 要件定義書：D-2
データモデル → 要件定義書：C-4・D-2
データの置き場所と管理 → 要件定義書：C-4</title></path><path class="dm-e" data-ends="AR-00 AR-02 AR-03 AR-04 AR-05 BD" data-pairs="AR-00&gt;BD AR-02&gt;BD AR-03&gt;BD AR-04&gt;BD AR-05&gt;BD" d="M441.4,129.8 L455.4,129.8 L455.4,153.2 L534.4,153.2 L534.4,136.4 L543.4,136.4" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="2.4" stroke-linejoin="round" marker-end="url(#amdm)"><title>アーキテクチャ全体像 → 概要設計書：G-3
システム構成 → 概要設計書：G-3
インフラ構成 → 概要設計書：G-3
データモデル → 概要設計書：G-1・G-4
データの置き場所と管理 → 概要設計書：G-3</title></path><rect class="dm-f" x="285.6" y="86.1" width="155.8" height="97.0" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)"/><line x1="288.6" x2="438.4" y1="103.6" y2="103.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="119.1" y2="119.1" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="134.6" y2="134.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="150.1" y2="150.1" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="165.6" y2="165.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><rect class="dm-f" x="285.6" y="225.7" width="155.8" height="171.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)"/><line x1="288.6" x2="438.4" y1="243.2" y2="243.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="271.2" y2="271.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="286.7" y2="286.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="302.2" y2="302.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="317.7" y2="317.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="333.2" y2="333.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="348.7" y2="348.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="364.2" y2="364.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="379.7" y2="379.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><g class="dm-d" data-doc="BP" data-near="PL" tabindex="0"><title>GrowthNow ブループリント</title><path class="dm-b" d="M0.0,99.1 L128.8,99.1 L128.8,128.9 C64.4,128.9 64.4,140.3 0.0,133.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="4.0" y="111.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">GrowthNow</text><text x="4.0" y="123.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ブループリント</text></g><g class="dm-d dm-hot" data-doc="AR-00" data-near="RD BD PM-02" tabindex="0"><title>アーキテクチャ全体像</title><rect class="dm-b" x="286.6" y="88.6" width="153.8" height="14.5" rx="2" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent,#2f6b4f)" stroke-width="2.2"/><text x="289.6" y="99.2" font-size="10" font-weight="700" fill="var(--text,#1d2420)" text-anchor="start">アーキテクチャ全体像</text></g><g class="dm-d" data-doc="AR-01" data-near="RD"><title>ビジネスアーキテクチャ</title><a href="../architecture/01-business.html"><rect class="dm-b" x="286.6" y="104.1" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="114.7" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ビジネスアーキテクチャ</text></a></g><g class="dm-d" data-doc="AR-02" data-near="BD"><title>システム構成</title><a href="../architecture/02-system.html"><rect class="dm-b" x="286.6" y="119.6" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="130.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">システム構成</text></a></g><g class="dm-d" data-doc="AR-03" data-near="RD BD"><title>インフラ構成</title><a href="../architecture/03-infrastructure.html"><rect class="dm-b" x="286.6" y="135.1" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="145.7" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">インフラ構成</text></a></g><g class="dm-d" data-doc="AR-04" data-near="RD BD"><title>データモデル</title><a href="../architecture/04-data.html"><rect class="dm-b" x="286.6" y="150.6" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="161.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">データモデル</text></a></g><g class="dm-d" data-doc="AR-05" data-near="RD BD"><title>データの置き場所と管理</title><a href="../architecture/05-data-future.html"><rect class="dm-b" x="286.6" y="166.1" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="176.7" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">データの置き場所と管理</text></a></g><g class="dm-d" data-doc="PL" data-near="BP PM-02" tabindex="0"><title>プログラム計画</title><path class="dm-b" d="M142.8,22.0 L271.6,22.0 L271.6,39.3 C207.2,39.3 207.2,45.9 142.8,42.1 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="146.8" y="34.0" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">プログラム計画</text></g><g class="dm-d" data-doc="PM-02" data-near="PL AR-00 AI-00"><title>事前整理の計画</title><a href="../pre-project-plan.html"><path class="dm-b" d="M142.8,55.6 L271.6,55.6 L271.6,72.9 C207.2,72.9 207.2,79.5 142.8,75.7 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="146.8" y="67.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">事前整理の計画</text></a></g><g class="dm-d" data-doc="AR-06" data-near="AI-02"><title>AI 駆動開発の将来像</title><a href="../architecture/06-ai-driven-future.html"><path class="dm-b" d="M0.0,293.2 L128.8,293.2 L128.8,310.5 C64.4,310.5 64.4,317.1 0.0,313.3 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="4.0" y="305.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">AI 駆動開発の将来像</text></a></g><g class="dm-d" data-doc="AI-01" data-near="AI-00"><title>AI 駆動開発の環境</title><a href="../implementation/01-claude-code.html"><rect class="dm-b" x="286.6" y="228.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="238.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">AI 駆動開発の環境</text></a></g><g class="dm-d" data-doc="AI-02" data-near="AR-06 AI-00"><title>知識からデータモデル・アプリ構成を作る</title><a href="../implementation/02-knowledge-generation.html"><rect class="dm-b" x="286.6" y="243.7" width="153.8" height="27.0" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="254.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">知識からデータモデル・</text><text x="289.6" y="266.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">アプリ構成を作る</text></a></g><g class="dm-d" data-doc="AI-03" data-near="AI-00"><title>GitHub</title><a href="../implementation/03-github.html"><rect class="dm-b" x="286.6" y="271.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="282.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">GitHub</text></a></g><g class="dm-d" data-doc="AI-04" data-near="AI-00"><title>クラウド</title><a href="../implementation/04-cloud.html"><rect class="dm-b" x="286.6" y="287.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="297.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">クラウド</text></a></g><g class="dm-d" data-doc="AI-05" data-near="RD BD AI-00"><title>プロダクトの標準</title><a href="../implementation/05-product-standards.html"><rect class="dm-b" x="286.6" y="302.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="313.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">プロダクトの標準</text></a></g><g class="dm-d" data-doc="AI-06" data-near="AI-00"><title>ドキュメント生成</title><a href="../implementation/06-docs-generation.html"><rect class="dm-b" x="286.6" y="318.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="328.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ドキュメント生成</text></a></g><g class="dm-d" data-doc="AI-07" data-near="RD AI-00"><title>顧客からの改修受付</title><a href="../implementation/07-change-intake.html"><rect class="dm-b" x="286.6" y="333.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="344.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">顧客からの改修受付</text></a></g><g class="dm-d" data-doc="AI-08" data-near="RD BD AI-00"><title>エージェントチームとハーネス</title><a href="../implementation/08-agent-teams.html"><rect class="dm-b" x="286.6" y="349.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="359.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">エージェントチームとハーネス</text></a></g><g class="dm-d" data-doc="AI-09" data-near="AI-00"><title>BDD のループ</title><a href="../implementation/09-bdd-loop.html"><rect class="dm-b" x="286.6" y="364.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="375.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">BDD のループ</text></a></g><g class="dm-d" data-doc="AI-10" data-near="AI-00"><title>ハーネスの知見集</title><a href="../implementation/10-harness-lessons.html"><rect class="dm-b" x="286.6" y="380.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="390.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ハーネスの知見集</text></a></g><g class="dm-d" data-doc="AI-00" data-near="PM-02 AI-01 AI-02 AI-03 AI-04 AI-05 AI-06 AI-07 AI-08 AI-09 AI-10"><title>システムインプリメント設計</title><a href="../system-implementation-design.html"><path class="dm-b" d="M285.6,192.2 L441.4,192.2 L441.4,209.4 C363.5,209.4 363.5,216.0 285.6,212.3 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="289.6" y="204.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">システムインプリメント設計</text></a></g><g class="dm-d" data-doc="LB-00" data-near="RD BD"><title>学習ロードマップ
この箱に含める文書: ERP とは何か、会計の基本、マスタと履歴、インボイス制度と電子帳簿保存法、全データ保有とマルチテナント、世の中の ERP と GrowthNow の差別化、生産管理の業務、生産管理システムに必要な機能、生産管理の業務フロー、生産管理の用語集、メタデータハブ入門</title><a href="../basics/00-curriculum.html"><path class="" d="M290.6,406.2 L441.4,406.2 L441.4,423.5 C366.0,423.5 366.0,430.1 290.6,426.4 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><path class="" d="M288.1,408.7 L438.9,408.7 L438.9,426.0 C363.5,426.0 363.5,432.6 288.1,428.9 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><path class="dm-b" d="M285.6,411.2 L436.4,411.2 L436.4,428.5 C361.0,428.5 361.0,435.1 285.6,431.4 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="289.6" y="423.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">学習ロードマップ＋11</text></a></g><g class="dm-d" data-doc="RD" data-near="AR-00 AR-01 AR-03 AR-04 AR-05 LB-00 AI-05 AI-07 AI-08 BD" tabindex="0"><title>要件定義書</title><path class="dm-b" d="M464.4,113.1 L520.4,113.1 L520.4,142.9 C492.4,142.9 492.4,154.2 464.4,147.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="468.4" y="125.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">要件</text><text x="468.4" y="137.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">定義書</text></g><g class="dm-d" data-doc="BD" data-near="AR-00 AR-02 AR-03 AR-04 AR-05 LB-00 AI-05 AI-08 RD" tabindex="0"><title>概要設計書</title><path class="dm-b" d="M543.4,113.1 L599.4,113.1 L599.4,142.9 C571.4,142.9 571.4,154.2 543.4,147.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="547.4" y="125.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">概要</text><text x="547.4" y="137.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">設計書</text></g><g class="dm-d" data-doc="PM-05" data-near=""><title>図の棚卸し</title><a href="../diagram-inventory.html"><rect class="dm-b" x="121.4" y="442.3" width="59.0" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="124.4" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">図の棚卸し</text></a></g><g class="dm-d" data-doc="PM-04" data-near=""><title>未決事項台帳</title><a href="../open-questions.html"><rect class="dm-b" x="187.4" y="442.3" width="69.4" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="190.4" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">未決事項台帳</text></a></g><g class="dm-d" data-doc="PM-01" data-near=""><title>PJ 運営ガイド</title><a href="../pj-operation-guide.html"><rect class="dm-b" x="263.8" y="442.3" width="77.3" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="266.8" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">PJ 運営ガイド</text></a></g><g class="dm-d" data-doc="PM-03" data-near=""><title>成果物一覧</title><a href="../requirements-deliverables.html"><rect class="dm-b" x="348.1" y="442.3" width="59.0" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="351.1" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">成果物一覧</text></a></g><g class="dm-d" data-doc="PM-06" data-near=""><title>改版履歴</title><a href="../revision-history.html"><rect class="dm-b" x="414.1" y="442.3" width="48.6" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="417.1" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">改版履歴</text></a></g><g class="dm-d" data-doc="PM-07" data-near=""><title>確認事項一覧</title><a href="../verification-items.html"><rect class="dm-b" x="469.7" y="442.3" width="69.4" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="472.7" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">確認事項一覧</text></a></g><text x="0.0" y="453.9" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="start">段階をまたいで使う文書</text></g></svg>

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
  <circle cx="18" cy="30" r="9" fill="var(--text)"/>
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
  <circle cx="18" cy="164" r="9" fill="var(--text)"/>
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
  <circle cx="18" cy="410" r="9" fill="var(--text)"/>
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
  <circle cx="18" cy="631" r="9" fill="var(--text)"/>
  <text x="18" y="635.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <text x="34" y="636" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">作り方</text>
  <rect x="132" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="305.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データモデル</text>
  <text x="305.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタと取引の型をそろえる</text>
  <rect x="489" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="662.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="662.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が決め、Claude Code が作り、GitHub で確かめる</text>
  <circle cx="18" cy="709" r="9" fill="var(--text)"/>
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
  <circle cx="18" cy="793" r="9" fill="var(--text)"/>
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
  <rect x="396.88" y="844" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="428.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <path d="M494.88 852 L528.88 852" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="534.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">支える・渡す</text>
  <path d="M624.88 852 L658.88 852" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <text x="664.88" y="856" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来の移行</text>
</svg>

<!-- /diagram:a-20 -->

ブループリントに無く、この図で足したもの: 横断の 3 つ、サービス HUB・データ HUB、データモデル、AI 駆動開発、購買・店舗（Q-31: 店舗管理・購買の扱い）、SES と業務の知識。

### 1.2 システムアーキテクチャ全体図（図 A-01）— 何をどこに置くか

システムアーキテクチャ全体図は、全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段を拡大し、何をどこに置き、どこが何の正本になるかを示した図だ。上から下へ、利用者の要求が通る順に読む。

**図 A-01** GrowthNow システムアーキテクチャ全体図

<!-- diagram:a-01 -->

<svg viewBox="0 -28 1084 1054" role="img" aria-label="GrowthNow 本体の構成。利用者は画面と企業 SSO と API ゲートウェイを通って業務アプリを使う。アプリどうしは直接つながず、すぐに要る処理はサービス HUB、確定した取引とマスタはデータ HUB を通す。分析は将来。本体は AWS の上に置く。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aAR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAR" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="84" width="1082" height="888" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="10.0" y="90.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(13.1,93.1) scale(0.395) translate(-0,-0)"><g id="ARi0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="ARi0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="ARi0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="8" y="120" width="1068" height="82" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="236" width="1068" height="134" rx="4" fill="var(--bg4)" stroke="none"/>
  <line x1="150" y1="262" x2="598" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="610" y1="262" x2="751.333" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="763.333" y1="262" x2="904.667" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="916.667" y1="262" x2="1058" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="8" y="430" width="1068" height="112" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="602" width="1068" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M322.0,615.0 A283.0,7.0 0 0 1 888.0,615.0 V739.0 A283.0,7.0 0 0 1 322.0,739.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2"/><path d="M322.0,615.0 A283.0,7.0 0 0 0 888.0,615.0" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <g><title>Amazon Aurora</title><rect x="334.0" y="625.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(337.1,628.1) scale(0.24688) translate(-0,-0)"><g id="ARi1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="ARi1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="ARi1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="360.0" y="625.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(363.1,628.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <rect x="8" y="796" width="1068" height="100" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="908" width="1068" height="56" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M291.333 52 L291.333 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M604 52 L604 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M916.667 52 L916.667 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M432.667 161 L462.667 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M745.333 161 L775.333 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M916.667 192 L916.667 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M253.75 370 L253.75 446" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M487.25 370 L487.25 446" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M651 446 L651 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M954.25 446 L954.25 388 L727.333 388 L727.333 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M357.5 486 L383.5 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M591 486 L617 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M824.5 486 L850.5 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M487.25 526 L487.25 572 L605 572 L605 608" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M1069 370 L1069 572 L789.667 572 L789.667 608" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M190 650 L190 572 L140 572 L140 370" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M286 688 L322 688" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M605 746 L605 796" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="16" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="16" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <rect x="150" y="4" width="282.667" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(157.0,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="305.333" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">社員・店舗スタッフ</text>
  <text x="305.333" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面から使う</text>
  <rect x="462.667" y="4" width="282.667" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(469.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="618" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客企業の利用者</text>
  <text x="618" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自社の ID で入る</text>
  <rect x="775.3" y="4.0" width="282.7" height="48.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M781.3,4.0 V52.0 M1052.0,4.0 V52.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="916.667" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部システム・取引先</text>
  <text x="916.667" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API で受け渡す</text>
  <text x="40" y="106" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">GrowthNow 本体</text>
  <text x="302" y="106" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全業務アプリと全データを持つ</text>
  <text x="616" y="106" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">本番は AWS（D-12）・テナント方式</text>
  <text x="16" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <text x="16" y="160" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口</text>
  <rect x="150.0" y="130.0" width="282.7" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,140.0 H432.7" fill="none" stroke="var(--accent)" stroke-width="1.3"/><circle cx="156.0" cy="135.0" r="1.4" fill="var(--accent)"/><circle cx="161.0" cy="135.0" r="1.4" fill="var(--accent)"/><circle cx="166.0" cy="135.0" r="1.4" fill="var(--accent)"/>
  <g><title>TypeScript</title><rect x="156.0" y="155.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,158.6) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="305.333" y="162.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面</text>
  <text x="305.333" y="179.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TypeScript（枠組みは未決）</text>
  <rect x="462.7" y="130.0" width="282.7" height="62.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><g transform="translate(729.3,133.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g><title>Amazon Cognito</title><rect x="468.7" y="150.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(471.7,153.1) scale(0.24688) translate(-0,-0)"><g id="ARi2Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi2Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="ARi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="ARi2Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="610.5" y="148.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">企業 SSO</text>
  <text x="610.5" y="165.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon Cognito</text>
  <text x="610.5" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAML / OIDC</text>
  <rect x="779.3" y="130.0" width="274.7" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="775.3" y="156.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="1053.0" y="156.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="916.667" y="148.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ</text>
  <text x="916.667" y="165.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ただ 1 つの入口。認証・テナント</text>
  <text x="916.667" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確定・監査・課金計測（自作・仮）</text>
  <rect x="983.2" y="121" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="134.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <text x="16" y="256" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="276" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="294" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <rect x="150.0" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Python</title><rect x="156.0" y="309.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,312.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="234.667" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="234.667" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <text x="234.667" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <rect x="303.3" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="374" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="374" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <text x="374" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java と仮置き</text>
  <rect x="369.867" y="271" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="405.267" y="284.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="456.7" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="527.333" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="527.333" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">有無と中身は</text>
  <text x="527.333" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="523.2" y="271" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="558.6" y="284.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="610.0" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="680.667" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="680.667" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳を受ける側</text>
  <text x="680.667" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="676.533" y="271" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="711.933" y="284.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="763.3" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="834" y="307" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人事・労務・評価</text>
  <text x="834" y="325" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与・タレント</text>
  <text x="834" y="342" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="916.7" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="987.333" y="316" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="987.333" y="333" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="983.2" y="271" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="284.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="152" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ERP</text>
  <text x="612" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">会計</text>
  <text x="765.333" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">HCM</text>
  <text x="918.667" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">勤怠・経費・明細</text>
  <text x="16" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="16" y="470" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="16" y="488" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <rect x="32.16" y="507" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="64.08" y="520.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <rect x="154.0" y="446.0" width="199.5" height="80.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="150.0" y="481.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="352.5" y="481.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="253.75" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="253.75" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">REST + JSON・OpenAPI</text>
  <text x="253.75" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証は Cognito の JWT</text>
  <rect x="383.5" y="446.0" width="207.5" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="487.25" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="487.25" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">採番・二重の防止・</text>
  <text x="487.25" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">引当・与信の残り</text>
  <path d="M625.0,446.0 H816.5 A8.0,40.0 0 0 1 816.5,526.0 H625.0 A8.0,40.0 0 0 1 625.0,446.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M816.5,446.0 A8.0,40.0 0 0 0 816.5,526.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon EventBridge</title><rect x="631.0" y="462.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(634.1,465.6) scale(0.24688) translate(-0,-0)"><g id="ARi3Icon-Architecture/48/Arch_Amazon-EventBridge_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi3Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="ARi3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M43.2617752,52 C41.6961147,52 40.4226302,50.736 40.4226302,49.182 C40.4226302,47.628 41.6961147,46.364 43.2617752,46.364 C44.8274357,46.364 46.1009202,47.628 46.1009202,49.182 C46.1009202,50.736 44.8274357,52 43.2617752,52 L43.2617752,52 Z M36.5437415,39 L28.4000902,39 L24.3277608,32 L28.4000902,25 L36.5437415,25 L40.6160709,32 L36.5437415,39 Z M22.7459802,17.636 C21.1803197,17.636 19.9058277,16.372 19.9058277,14.818 C19.9058277,13.264 21.1803197,12 22.7459802,12 C24.3106333,12 25.5851253,13.264 25.5851253,14.818 C25.5851253,16.372 24.3106333,17.636 22.7459802,17.636 L22.7459802,17.636 Z M43.2617752,44.364 C42.7197383,44.364 42.206919,44.473 41.7192872,44.636 L38.6161763,39.438 L42.6522355,32.5 C42.8315712,32.19 42.8315712,31.81 42.6522355,31.5 L37.9975691,23.5 C37.8182335,23.19 37.4857573,23 37.125071,23 L28.8010766,23 L26.0243968,18.349 C26.9865627,17.468 27.6001324,16.217 27.6001324,14.818 C27.6001324,12.162 25.4229172,10 22.7459802,10 C20.0680358,10 17.8908206,12.162 17.8908206,14.818 C17.8908206,17.475 20.0680358,19.636 22.7459802,19.636 C23.2880172,19.636 23.8008365,19.527 24.2884682,19.364 L26.8535722,23.659 L22.2926036,31.5 C22.1122605,31.81 22.1122605,32.19 22.2926036,32.5 L26.9462626,40.5 C27.1255982,40.81 27.4580744,41 27.8187607,41 L37.125071,41 C37.1512661,41 37.1754462,40.992 37.1996263,40.99 L39.9833586,45.651 C39.0211927,46.532 38.4076231,47.783 38.4076231,49.182 C38.4076231,51.838 40.5848382,54 43.2617752,54 C45.9387122,54 48.1159273,51.838 48.1159273,49.182 C48.1159273,46.525 45.9387122,44.364 43.2617752,44.364 L43.2617752,44.364 Z M47.9335692,25.636 C46.3679087,25.636 45.0934167,24.372 45.0934167,22.818 C45.0934167,21.264 46.3679087,20 47.9335692,20 C49.4982222,20 50.7727142,21.264 50.7727142,22.818 C50.7727142,24.372 49.4982222,25.636 47.9335692,25.636 L47.9335692,25.636 Z M50.9792525,26.539 C52.0734013,25.655 52.7877213,24.325 52.7877213,22.818 C52.7877213,20.162 50.6105062,18 47.9335692,18 C47.2958194,18 46.6903098,18.13 46.1331603,18.353 L43.4048407,14.432 C43.21543,14.162 42.9051189,14 42.5746578,14 L33.5071257,14 L33.5071257,16 L42.0467259,16 L44.4576819,19.466 C43.6083564,20.334 43.0784096,21.515 43.0784096,22.818 C43.0784096,25.475 45.2556247,27.636 47.9335692,27.636 C48.3678032,27.636 48.7818872,27.561 49.1838811,27.454 L51.8295855,32 L47.9809219,38.616 L49.725918,39.616 L53.8647426,32.5 C54.0450858,32.19 54.0450858,31.81 53.8647426,31.5 L50.9792525,26.539 Z M17.7084624,43.636 C16.1428019,43.636 14.8683099,42.372 14.8683099,40.818 C14.8683099,39.264 16.1428019,38 17.7084624,38 C19.2731155,38 20.5476075,39.264 20.5476075,40.818 C20.5476075,42.372 19.2731155,43.636 17.7084624,43.636 L17.7084624,43.636 Z M20.6221627,44.647 C21.7928819,43.767 22.5626146,42.386 22.5626146,40.818 C22.5626146,38.162 20.3853994,36 17.7084624,36 C17.00724,36 16.3443026,36.155 15.742823,36.421 L13.1706664,32 L17.6429747,24.311 L15.8979785,23.311 L11.1345017,31.5 C10.9551661,31.81 10.9551661,32.19 11.1345017,32.5 L14.1086522,37.614 C13.337912,38.468 12.8533028,39.583 12.8533028,40.818 C12.8533028,43.475 15.030518,45.636 17.7084624,45.636 C18.0762012,45.636 18.4308425,45.588 18.7744012,45.511 L21.5954112,49.568 C21.7838143,49.838 22.0931179,50 22.4245866,50 L31.4921186,50 L31.4921186,48 L22.9545335,48 L20.6221627,44.647 Z" id="ARi3AWS-EventBridge_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon SQS</title><rect x="631.0" y="487.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(634.1,490.6) scale(0.24688) translate(-0,-0)"><g id="ARi4Icon-Architecture/48/Arch_Amazon-Simple-Queue-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi4Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="ARi4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.8465384,35.5138695 L25.8460385,32.5644909 C26.0709823,32.2326117 26.071982,31.7999835 25.848038,31.4681044 L23.8485379,28.492057 L22.1829543,29.5835048 L23.1427143,31.0127583 L20.0164959,31.0127583 L20.0164959,32.9882295 L23.1517121,32.9882295 L22.1849538,34.4145197 L23.8465384,35.5138695 Z M41.8430392,35.511894 L43.8425394,32.5476994 C44.0664834,32.2158202 44.0664834,31.7841798 43.8425394,31.4523006 L41.8430392,28.4900815 L40.1794551,29.5854803 L41.1432142,31.013746 L38.011997,31.013746 L38.011997,32.9892172 L41.1422144,32.9892172 L40.1794551,34.4164952 L41.8430392,35.511894 Z M28.4943764,32.0004939 C28.4943764,33.4850605 28.2624344,34.895547 27.8265434,36.1539221 C29.1372157,35.7183307 30.575856,35.5000412 32.0154961,35.5000412 C33.4541365,35.5000412 34.8937766,35.7183307 36.2034491,36.1539221 C35.7685579,34.895547 35.5356161,33.4850605 35.5356161,32.0004939 C35.5356161,30.516915 35.7685579,29.1064285 36.2034491,27.8480533 C33.5831042,28.7202239 30.447888,28.7202239 27.8265434,27.8480533 C28.2624344,29.1064285 28.4943764,30.516915 28.4943764,32.0004939 L28.4943764,32.0004939 Z M24.3034241,39.6198864 C24.1084729,39.427278 24.0104974,39.1744176 24.0104974,38.9215573 C24.0104974,38.668697 24.1084729,38.4158367 24.3034241,38.2232282 C25.676081,36.8670672 26.4948763,34.5409499 26.4948763,32.0004939 C26.4948763,29.4610256 25.676081,27.1349082 24.3034241,25.7787472 C24.1084729,25.5861388 24.0104974,25.3332785 24.0104974,25.0804181 C24.0104974,24.8275578 24.1084729,24.5746975 24.3034241,24.3820891 C24.6943264,23.9958844 25.3261685,23.9958844 25.7170707,24.3820891 C28.6593352,27.288995 35.3706573,27.288995 38.3139215,24.3820891 C38.703824,23.9958844 39.3366658,23.9958844 39.7275681,24.3820891 C39.9225194,24.5746975 40.0204949,24.8275578 40.0204949,25.0804181 C40.0204949,25.3332785 39.9225194,25.5861388 39.7275681,25.7787472 C38.3549113,27.1349082 37.5351162,29.4610256 37.5351162,32.0004939 C37.5351162,34.5409499 38.3549113,36.8670672 39.7275681,38.2232282 C39.9225194,38.4158367 40.0204949,38.668697 40.0204949,38.9215573 C40.0204949,39.1744176 39.9225194,39.427278 39.7275681,39.6198864 C39.5316171,39.8134826 39.2766808,39.9092929 39.0207448,39.9092929 C38.7648088,39.9092929 38.5088728,39.8134826 38.3139215,39.6198864 C35.3706573,36.7129805 28.6593352,36.7129805 25.7170707,39.6198864 C25.3261685,40.006091 24.6943264,40.006091 24.3034241,39.6198864 L24.3034241,39.6198864 Z M51.2726818,30.2630669 C50.8017996,29.7968557 50.1749563,29.5410322 49.5091227,29.5410322 C48.8432892,29.5410322 48.2164459,29.7968557 47.7455636,30.2630669 C47.2746813,30.7282904 47.0147463,31.3466129 47.0147463,32.0044448 C47.0147463,32.6632645 47.2746813,33.281587 47.7455636,33.7468104 C48.7183204,34.7078772 50.299925,34.7078772 51.2726818,33.7468104 C52.2444389,32.7867314 52.2444389,31.2231459 51.2726818,30.2630669 L51.2726818,30.2630669 Z M52.6863284,35.1434686 C51.8105474,36.008725 50.6588353,36.4423409 49.5091227,36.4423409 C48.3594101,36.4423409 47.2076981,36.008725 46.331917,35.1434686 C45.4831292,34.3058688 45.0152462,33.1907153 45.0152462,32.0044448 C45.0152462,30.8191621 45.4831292,29.7040086 46.331917,28.865421 C47.1807048,28.0268335 48.3094226,27.565561 49.5091227,27.565561 C50.7088228,27.565561 51.8375406,28.0268335 52.6863284,28.8664088 C54.4378905,30.5959338 54.4378905,33.4129558 52.6863284,35.1434686 L52.6863284,35.1434686 Z M16.2544364,30.2798584 C15.7845539,29.8146349 15.1577106,29.5588114 14.491877,29.5588114 C13.8250437,29.5588114 13.1992002,29.8146349 12.7273182,30.2798584 C11.7555611,31.2409252 11.7555611,32.8035229 12.7273182,33.7645897 C13.6690827,34.6940489 15.3126718,34.6950366 16.2544364,33.7645897 C17.2261935,32.8035229 17.2261935,31.2409252 16.2544364,30.2798584 L16.2544364,30.2798584 Z M17.668083,35.1612478 C16.8202949,35.9998354 15.6915771,36.4611079 14.491877,36.4611079 C13.2901775,36.4611079 12.1624594,35.9998354 11.3136716,35.1612478 C9.56210947,33.430735 9.56210947,30.6147008 11.3136716,28.8832003 C12.1624594,28.0446127 13.2901775,27.5833402 14.491877,27.5833402 C15.6915771,27.5833402 16.8202949,28.0446127 17.668083,28.8832003 C19.4196451,30.6147008 19.4196451,33.430735 17.668083,35.1612478 L17.668083,35.1612478 Z M43.4306423,43.3357478 C37.1022244,49.589102 26.8037991,49.589102 20.4753812,43.3357478 C18.8407898,41.7217878 17.824044,40.0614042 16.9622594,37.603918 L15.0727318,38.2508848 C16.0404899,41.0125936 17.1972007,42.8912668 19.0617346,44.732406 C22.615846,48.2447938 27.2836791,50 31.9525119,50 C36.6213447,50 41.2901775,48.2447938 44.8442889,44.732406 C46.8327918,42.7677998 48.0634841,40.8278871 48.9552612,38.2469339 L47.0637341,37.607869 C46.275931,39.8855873 45.1902024,41.5983208 43.4306423,43.3357478 L43.4306423,43.3357478 Z M16.9612597,26.3990452 L15.0737316,25.7501029 C16.0334916,23.0219771 17.2271932,21.0830521 19.0667333,19.2656186 C26.171957,12.2447938 37.7340665,12.2447938 44.8392902,19.2656186 C46.7818045,21.1847889 48.0504874,23.1849535 48.9532617,25.7501029 L47.0657336,26.3990452 C46.255936,24.0986089 45.1672082,22.3829122 43.4256436,20.6622767 C37.0992252,14.4128735 26.8067983,14.4128735 20.4803799,20.6622767 C18.8467883,22.2762367 17.8270432,23.9385958 16.9612597,26.3990452 L16.9612597,26.3990452 Z" id="ARi4AWS-Simple-Queue-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="731.75" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="731.75" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox から送る</text>
  <text x="731.75" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EventBridge・SQS（仮）</text>
  <rect x="850.5" y="446.0" width="207.5" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="954.25" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="954.25" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の結果を仕訳にする</text>
  <text x="954.25" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計への道は 1 本だけ</text>
  <text x="16" y="622" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="16" y="642" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="16" y="660" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="16" y="678" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <rect x="150.0" y="650.0" width="136.0" height="76.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="218" y="675" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス</text>
  <text x="218" y="693" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（MDM）</text>
  <text x="218" y="710" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタを配る</text>
  <rect x="218.16" y="641" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="250.08" y="654.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <text x="392" y="641" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Amazon Aurora PostgreSQL</text>
  <text x="620" y="641" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 クラスタと仮置き（Q-02）</text>
  <rect x="334" y="662" width="172.667" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="420.333" y="689" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通マスタ</text>
  <text x="420.333" y="706" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はここ</text>
  <rect x="518.667" y="662" width="172.667" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="605" y="680.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">「両方」で持つ記録</text>
  <text x="605" y="697.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫・引当・与信の</text>
  <text x="605" y="714.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">残り。正本はここ</text>
  <rect x="703.333" y="662" width="172.667" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="789.667" y="680.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">確定した取引</text>
  <text x="789.667" y="697.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はアプリ。結果を</text>
  <text x="789.667" y="714.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ここに集める</text>
  <rect x="812.16" y="627" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="844.08" y="640.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N27</text>
  <path d="M906.0,656.0 V726.0 H1058.0 V656.0 H969.8 L960.7,650.0 H909.0 L906.0,656.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="912.0" y="680.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(915.1,683.1) scale(0.24688) translate(-0,-0)"><g id="ARi5Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi5Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="ARi5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="ARi5Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="ARi5Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="996" y="678.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon S3</text>
  <text x="996" y="695.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本（画像・</text>
  <text x="996" y="712.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">動画・帳票）</text>
  <text x="16" y="816" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <text x="16" y="836" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析</text>
  <text x="16" y="854" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（将来）</text>
  <path d="M150.0,814.0 V886.0 H322.0 V814.0 H222.2 L211.9,808.0 H153.0 L150.0,814.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>Amazon S3</title><rect x="156.0" y="839.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,842.1) scale(0.24688) translate(-0,-0)"><g id="ARi6Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi6Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="ARi6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="ARi6Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="ARi6Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="250" y="846" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データレイク</text>
  <text x="250" y="863" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3・Iceberg</text>
  <path d="M334.0,815.0 A86.0,7.0 0 0 1 506.0,815.0 V879.0 A86.0,7.0 0 0 1 334.0,879.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M334.0,815.0 A86.0,7.0 0 0 0 506.0,815.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="420" y="836.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DWH</text>
  <text x="420" y="853.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Redshift</text>
  <text x="420" y="870.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Serverless が候補</text>
  <rect x="431.2" y="799" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="466.6" y="812.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <rect x="518.0" y="808.0" width="172.0" height="78.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>AWS Glue</title><rect x="524.0" y="836.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(527.1,839.1) scale(0.24688) translate(-0,-0)"><g id="ARi7Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi7Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="ARi7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="ARi7AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="618" y="834.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意味の目録</text>
  <text x="618" y="851.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Glue Data Catalog</text>
  <text x="618" y="868.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本は GitHub</text>
  <rect x="629.12" y="799" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="657.56" y="812.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N7</text>
  <rect x="702.0" y="808.0" width="172.0" height="78.0" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M702.0,818.0 H874.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><circle cx="708.0" cy="813.0" r="1.4" fill="var(--muted)"/><circle cx="713.0" cy="813.0" r="1.4" fill="var(--muted)"/><circle cx="718.0" cy="813.0" r="1.4" fill="var(--muted)"/>
  <text x="788" y="848.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="788" y="865.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">「BI 不要」の実体</text>
  <rect x="886.0" y="808.0" width="172.0" height="78.0" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><rect x="889.0" y="811.0" width="166.0" height="72.0" rx="2" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><g transform="translate(1042.0,811.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="965" y="843" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="965" y="860" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">OCR・文字起こし</text>
  <text x="16" y="928" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="16" y="948" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全部に効く</text>
  <rect x="150.0" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(428.7,918.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="160" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <text x="160" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Aurora の行の権限（RLS）</text>
  <rect x="349.867" y="906" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="385.267" y="919.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <rect x="456.7" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="466.667" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <text x="466.667" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">操作記録・電帳法・S3 Object Lock</text>
  <rect x="763.3" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(1042.0,918.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="773.333" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="773.333" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">締めと夜間のジョブ・監視・リリース</text>
  <text x="924.667" y="222" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">認証した要求だけを通す</text>
  <text x="261.75" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すぐに照会・更新</text>
  <text x="495.25" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">引当・残の更新</text>
  <text x="659" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">変更の知らせ</text>
  <text x="962.25" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を会計へ</text>
  <text x="613" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した分を同期</text>
  <text x="797.667" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリの確定した取引を同期</text>
  <text x="198" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">マスタを配信</text>
  <text x="613" y="778" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">写しを送る</text>
  <text x="10" y="994" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="980.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,980.0 V1000.0 M70.0,980.0 V1000.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="172.0" y="980.0" width="26.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M172.0,986.7 H198.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/><circle cx="178.0" cy="983.3" r="1.4" fill="var(--accent)"/><circle cx="183.0" cy="983.3" r="1.4" fill="var(--accent)"/><circle cx="188.0" cy="983.3" r="1.4" fill="var(--accent)"/>
  <text x="204" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面</text>
  <rect x="246.0" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(256.0,983.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="278" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">認証</text>
  <rect x="324.0" y="980.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="320.0" y="986.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="341.0" y="986.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="352" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API</text>
  <rect x="390.9" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="422.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <path d="M517.2,980.0 H534.5 A4.3,10.0 0 0 1 534.5,1000.0 H517.2 A4.3,10.0 0 0 1 517.2,980.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M534.5,980.0 A4.3,10.0 0 0 0 534.5,1000.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="544.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント（キュー）</text>
  <path d="M670.9,984.0 A13.0,4.0 0 0 1 696.9,984.0 V996.0 A13.0,4.0 0 0 1 670.9,996.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M670.9,984.0 A13.0,4.0 0 0 0 696.9,984.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="702.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M734.8,984.0 V1000.0 H760.8 V984.0 H745.7 L744.2,980.0 H737.8 L734.8,984.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="766.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <rect x="880.8" y="980.0" width="26.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="883.8" y="983.0" width="20.0" height="14.0" rx="2" fill="none" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(890.8,983.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="912.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">バッチ</text>
  <rect x="966.8" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(976.8,983.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="998.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">監視・運用</text>
  <rect x="50" y="1006" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="148.0" y="1005" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="166.0" y="1018.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="190" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決。番号は下の表</text>
  <path d="M316.0 1014 L350.0 1014" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aAR)"/>
  <text x="356" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐにやり取りする</text>
  <path d="M482.0 1014 L516.0 1014" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="522" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">時間・日次で写す</text>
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
