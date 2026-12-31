# 01 — ビジネスアーキテクチャ（事業の全体・顧客・訴求点と、業務の流れ）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-01** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | A-2・A-4・A-5・A-9・B-2・B-3 |
| 対象 | GrowthNow の事業の全体（入口の事業と GrowthNow）でどこから収益を取るか、誰に何を訴えるか、業務のどこが減るか |
| 答える問い | 旧 Q-13「既存の 830 社・18 万 Lic は移行対象か、新規開拓か」（D-16 で決定）・**Q-14**「@8,000 円（現状比 20 倍）を正当化する価値は何か」 |
| 数字の出どころ | [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1.1（ブループリントの目視書き起こし）。ターゲットと道筋は D-16（2026-12-17 オーナー決定）。DX のレベルは経済産業省・IPA「DX推進指標」のガイダンス（2026 年 8 月） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md) / [未決事項台帳](../open-questions.md) |

---

### 文書の立ち位置

横が段階、縦が領域。太い枠がこの文書で、太い線がこの文書につながる流れを示す。ほかの文書は、名前を押すと開く。

<!-- diagram:o-01 -->

<svg class="dm" viewBox="0 -20.0 776.2 483.3" role="group" aria-label="文書の立ち位置。横が段階、縦が領域。太い枠がこの文書" style="display:block;margin:0 auto;height:auto;width:100%;min-width:1084px;max-width:1084px"><defs><marker id="amdm" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent,#2f6b4f)"/></marker><marker id="asdm" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted,#5d6862)"/></marker></defs><g transform="translate(2,2)"><rect x="0" y="19.0" width="772.2" height="62.1" fill="var(--bg4)"/><text x="2.0" y="29.6" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">PJ 運営</text><text x="2.0" y="93.7" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">ERP 製品</text><rect x="0" y="189.2" width="772.2" height="212.1" fill="var(--bg4)"/><text x="2.0" y="199.8" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">AI 駆動開発</text><text x="2.0" y="413.8" font-size="10" font-weight="700" fill="var(--accent,#2f6b4f)" text-anchor="start">学習（どの段階でも読む）</text><g class="dm-p" data-phase="事前整理"><path d="M0.0,0.0 L452.9,0.0 L458.9,7.5 L452.9,15.0 L0.0,15.0 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="226.5" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">事前整理</text></g><g class="dm-p" data-phase="要件定義"><path d="M452.9,0.0 L531.9,0.0 L537.9,7.5 L531.9,15.0 L452.9,15.0 L458.9,7.5 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="495.4" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">要件定義</text></g><g class="dm-p" data-phase="概要設計"><path d="M531.9,0.0 L601.4,0.0 L607.4,7.5 L601.4,15.0 L531.9,15.0 L537.9,7.5 Z" fill="var(--accent,#2f6b4f)" stroke="var(--bg2)" stroke-width="1.4"/><text x="569.7" y="11.1" font-size="10" font-weight="700" fill="var(--bg2)" text-anchor="middle">概要設計</text></g><g class="dm-p" data-phase="詳細設計"><path d="M601.4,0.0 L653.0,0.0 L659.0,7.5 L653.0,15.0 L601.4,15.0 L607.4,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="630.2" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">詳細設計</text></g><g class="dm-p" data-phase="実装"><path d="M653.0,0.0 L683.8,0.0 L689.8,7.5 L683.8,15.0 L653.0,15.0 L659.0,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="671.4" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">実装</text></g><g class="dm-p" data-phase="リリース"><path d="M683.8,0.0 L735.4,0.0 L741.4,7.5 L735.4,15.0 L683.8,15.0 L689.8,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="712.6" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">リリース</text></g><g class="dm-p" data-phase="運用"><path d="M735.4,0.0 L766.2,0.0 L772.2,7.5 L766.2,15.0 L735.4,15.0 L741.4,7.5 Z" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="753.8" y="11.1" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="middle">運用</text></g><path class="dm-e" data-ends="AR-00 PM-02" data-pairs="PM-02&gt;AR-00" d="M271.6,65.3 L276.6,65.3 L276.6,95.9 L285.6,95.9" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>事前整理の計画 → アーキテクチャ全体像：計画</title></path><path class="dm-e" data-ends="AI-00 PM-02" data-pairs="PM-02&gt;AI-00" d="M271.6,65.3 L276.6,65.3 L276.6,201.9 L285.6,201.9" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>事前整理の計画 → システムインプリメント設計：計画</title></path><path class="dm-e" data-ends="BP PL" data-pairs="BP&gt;PL" d="M128.8,115.9 L133.8,115.9 L133.8,31.7 L142.8,31.7" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>GrowthNow ブループリント → プログラム計画：読み解き</title></path><path class="dm-e" data-ends="AI-05 AI-07 AI-08 RD" data-pairs="AI-05&gt;RD AI-07&gt;RD AI-08&gt;RD" d="M441.4,302.9 L450.9,302.9 L450.9,137.2 L464.4,137.2" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>プロダクトの標準 → 要件定義書：D-2・D-3
顧客からの改修受付 → 要件定義書：C-6
エージェントチームとハーネス → 要件定義書：D-5</title></path><path class="dm-e" data-ends="LB-00 RD" data-pairs="LB-00&gt;RD" d="M441.4,418.2 L446.4,418.2 L446.4,141.9 L464.4,141.9" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>学習ロードマップ → 要件定義書：B-4</title></path><path class="dm-e" data-ends="AI-05 AI-08 BD" data-pairs="AI-05&gt;BD AI-08&gt;BD" d="M441.4,302.9 L529.9,302.9 L529.9,139.5 L543.4,139.5" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>プロダクトの標準 → 概要設計書：G-4
エージェントチームとハーネス → 概要設計書：G-5</title></path><path class="dm-e" data-ends="BD LB-00" data-pairs="LB-00&gt;BD" d="M441.4,418.2 L525.4,418.2 L525.4,142.7 L543.4,142.7" fill="none" stroke="var(--muted,#5d6862)" stroke-width="0.9" stroke-linejoin="round" marker-end="url(#asdm)"><title>学習ロードマップ → 概要設計書：G-4</title></path><path class="dm-e" data-ends="BD RD" data-pairs="RD&gt;BD" d="M520.4,129.8 L543.4,129.8" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>要件定義書 → 概要設計書：の内容を受けて</title></path><path class="dm-e" data-ends="AR-00 AR-02 AR-03 AR-04 AR-05 BD" data-pairs="AR-00&gt;BD AR-02&gt;BD AR-03&gt;BD AR-04&gt;BD AR-05&gt;BD" d="M441.4,129.8 L455.4,129.8 L455.4,153.2 L534.4,153.2 L534.4,136.4 L543.4,136.4" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>アーキテクチャ全体像 → 概要設計書：G-3
システム構成 → 概要設計書：G-3
インフラ構成 → 概要設計書：G-3
データモデル → 概要設計書：G-1・G-4
データの置き場所と管理 → 概要設計書：G-3</title></path><path class="dm-e" data-ends="AI-02 AR-06" data-pairs="AR-06&gt;AI-02" d="M128.8,302.9 L285.6,302.9" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>AI 駆動開発の将来像 → 知識からデータモデル・アプリ構成を作る：将来像から方式へ</title></path><path class="dm-e" data-ends="PL PM-02" data-pairs="PL&gt;PM-02" d="M207.2,42.1 L207.2,55.6" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>プログラム計画 → 事前整理の計画：読解・論点</title></path><path class="dm-e" data-ends="AI-00 AI-01 AI-02 AI-03 AI-04 AI-05 AI-06 AI-07 AI-08 AI-09 AI-10" data-pairs="AI-00&gt;AI-01 AI-00&gt;AI-02 AI-00&gt;AI-03 AI-00&gt;AI-04 AI-00&gt;AI-05 AI-00&gt;AI-06 AI-00&gt;AI-07 AI-00&gt;AI-08 AI-00&gt;AI-09 AI-00&gt;AI-10" d="M363.5,212.3 L363.5,225.7" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="1.5" stroke-linejoin="round" marker-end="url(#amdm)"><title>システムインプリメント設計 → AI 駆動開発の環境：親からサブへ
システムインプリメント設計 → 知識からデータモデル・アプリ構成を作る：親からサブへ
システムインプリメント設計 → GitHub：親からサブへ
システムインプリメント設計 → クラウド：親からサブへ
システムインプリメント設計 → プロダクトの標準：親からサブへ
システムインプリメント設計 → ドキュメント生成：親からサブへ
システムインプリメント設計 → 顧客からの改修受付：親からサブへ
システムインプリメント設計 → エージェントチームとハーネス：親からサブへ
システムインプリメント設計 → BDD のループ：親からサブへ
システムインプリメント設計 → ハーネスの知見集：親からサブへ</title></path><path class="dm-e" data-ends="AR-00 AR-01 AR-03 AR-04 AR-05 RD" data-pairs="AR-00&gt;RD AR-01&gt;RD AR-03&gt;RD AR-04&gt;RD AR-05&gt;RD" d="M441.4,129.8 L464.4,129.8" fill="none" stroke="var(--accent,#2f6b4f)" stroke-width="2.4" stroke-linejoin="round" marker-end="url(#amdm)"><title>アーキテクチャ全体像 → 要件定義書：B-1
ビジネスアーキテクチャ → 要件定義書：B-2・B-3
インフラ構成 → 要件定義書：D-2
データモデル → 要件定義書：C-4・D-2
データの置き場所と管理 → 要件定義書：C-4</title></path><rect class="dm-f" x="285.6" y="86.1" width="155.8" height="97.0" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)"/><line x1="288.6" x2="438.4" y1="103.6" y2="103.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="119.1" y2="119.1" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="134.6" y2="134.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="150.1" y2="150.1" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="165.6" y2="165.6" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><rect class="dm-f" x="285.6" y="225.7" width="155.8" height="171.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)"/><line x1="288.6" x2="438.4" y1="243.2" y2="243.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="271.2" y2="271.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="286.7" y2="286.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="302.2" y2="302.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="317.7" y2="317.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="333.2" y2="333.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="348.7" y2="348.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="364.2" y2="364.2" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><line x1="288.6" x2="438.4" y1="379.7" y2="379.7" stroke="var(--border,#d5d9d3)" stroke-width=".7"/><g class="dm-d" data-doc="BP" data-near="PL" tabindex="0"><title>GrowthNow ブループリント</title><path class="dm-b" d="M0.0,99.1 L128.8,99.1 L128.8,128.9 C64.4,128.9 64.4,140.3 0.0,133.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="4.0" y="111.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">GrowthNow</text><text x="4.0" y="123.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ブループリント</text></g><g class="dm-d" data-doc="AR-00" data-near="RD BD PM-02"><title>アーキテクチャ全体像</title><a href="../architecture/00-overview.html"><rect class="dm-b" x="286.6" y="88.6" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="99.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">アーキテクチャ全体像</text></a></g><g class="dm-d dm-hot" data-doc="AR-01" data-near="RD" tabindex="0"><title>ビジネスアーキテクチャ</title><rect class="dm-b" x="286.6" y="104.1" width="153.8" height="14.5" rx="2" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent,#2f6b4f)" stroke-width="2.2"/><text x="289.6" y="114.7" font-size="10" font-weight="700" fill="var(--text,#1d2420)" text-anchor="start">ビジネスアーキテクチャ</text></g><g class="dm-d" data-doc="AR-02" data-near="BD"><title>システム構成</title><a href="../architecture/02-system.html"><rect class="dm-b" x="286.6" y="119.6" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="130.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">システム構成</text></a></g><g class="dm-d" data-doc="AR-03" data-near="RD BD"><title>インフラ構成</title><a href="../architecture/03-infrastructure.html"><rect class="dm-b" x="286.6" y="135.1" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="145.7" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">インフラ構成</text></a></g><g class="dm-d" data-doc="AR-04" data-near="RD BD"><title>データモデル</title><a href="../architecture/04-data.html"><rect class="dm-b" x="286.6" y="150.6" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="161.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">データモデル</text></a></g><g class="dm-d" data-doc="AR-05" data-near="RD BD"><title>データの置き場所と管理</title><a href="../architecture/05-data-future.html"><rect class="dm-b" x="286.6" y="166.1" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="176.7" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">データの置き場所と管理</text></a></g><g class="dm-d" data-doc="PL" data-near="BP PM-02" tabindex="0"><title>プログラム計画</title><path class="dm-b" d="M142.8,22.0 L271.6,22.0 L271.6,39.3 C207.2,39.3 207.2,45.9 142.8,42.1 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="146.8" y="34.0" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">プログラム計画</text></g><g class="dm-d" data-doc="PM-02" data-near="PL AR-00 AI-00"><title>事前整理の計画</title><a href="../pre-project-plan.html"><path class="dm-b" d="M142.8,55.6 L271.6,55.6 L271.6,72.9 C207.2,72.9 207.2,79.5 142.8,75.7 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="146.8" y="67.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">事前整理の計画</text></a></g><g class="dm-d" data-doc="AR-06" data-near="AI-02"><title>AI 駆動開発の将来像</title><a href="../architecture/06-ai-driven-future.html"><path class="dm-b" d="M0.0,293.2 L128.8,293.2 L128.8,310.5 C64.4,310.5 64.4,317.1 0.0,313.3 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="4.0" y="305.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">AI 駆動開発の将来像</text></a></g><g class="dm-d" data-doc="AI-01" data-near="AI-00"><title>AI 駆動開発の環境</title><a href="../implementation/01-claude-code.html"><rect class="dm-b" x="286.6" y="228.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="238.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">AI 駆動開発の環境</text></a></g><g class="dm-d" data-doc="AI-02" data-near="AR-06 AI-00"><title>知識からデータモデル・アプリ構成を作る</title><a href="../implementation/02-knowledge-generation.html"><rect class="dm-b" x="286.6" y="243.7" width="153.8" height="27.0" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="254.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">知識からデータモデル・</text><text x="289.6" y="266.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">アプリ構成を作る</text></a></g><g class="dm-d" data-doc="AI-03" data-near="AI-00"><title>GitHub</title><a href="../implementation/03-github.html"><rect class="dm-b" x="286.6" y="271.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="282.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">GitHub</text></a></g><g class="dm-d" data-doc="AI-04" data-near="AI-00"><title>クラウド</title><a href="../implementation/04-cloud.html"><rect class="dm-b" x="286.6" y="287.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="297.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">クラウド</text></a></g><g class="dm-d" data-doc="AI-05" data-near="RD BD AI-00"><title>プロダクトの標準</title><a href="../implementation/05-product-standards.html"><rect class="dm-b" x="286.6" y="302.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="313.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">プロダクトの標準</text></a></g><g class="dm-d" data-doc="AI-06" data-near="AI-00"><title>ドキュメント生成</title><a href="../implementation/06-docs-generation.html"><rect class="dm-b" x="286.6" y="318.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="328.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ドキュメント生成</text></a></g><g class="dm-d" data-doc="AI-07" data-near="RD AI-00"><title>顧客からの改修受付</title><a href="../implementation/07-change-intake.html"><rect class="dm-b" x="286.6" y="333.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="344.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">顧客からの改修受付</text></a></g><g class="dm-d" data-doc="AI-08" data-near="RD BD AI-00"><title>エージェントチームとハーネス</title><a href="../implementation/08-agent-teams.html"><rect class="dm-b" x="286.6" y="349.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="359.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">エージェントチームとハーネス</text></a></g><g class="dm-d" data-doc="AI-09" data-near="AI-00"><title>BDD のループ</title><a href="../implementation/09-bdd-loop.html"><rect class="dm-b" x="286.6" y="364.7" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="375.3" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">BDD のループ</text></a></g><g class="dm-d" data-doc="AI-10" data-near="AI-00"><title>ハーネスの知見集</title><a href="../implementation/10-harness-lessons.html"><rect class="dm-b" x="286.6" y="380.2" width="153.8" height="14.5" rx="2" fill="var(--bg2)" stroke="none" stroke-width="0.8"/><text x="289.6" y="390.8" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">ハーネスの知見集</text></a></g><g class="dm-d" data-doc="AI-00" data-near="PM-02 AI-01 AI-02 AI-03 AI-04 AI-05 AI-06 AI-07 AI-08 AI-09 AI-10"><title>システムインプリメント設計</title><a href="../system-implementation-design.html"><path class="dm-b" d="M285.6,192.2 L441.4,192.2 L441.4,209.4 C363.5,209.4 363.5,216.0 285.6,212.3 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="289.6" y="204.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">システムインプリメント設計</text></a></g><g class="dm-d" data-doc="LB-00" data-near="RD BD"><title>学習ロードマップ
この箱に含める文書: ERP とは何か、会計の基本、マスタと履歴、インボイス制度と電子帳簿保存法、全データ保有とマルチテナント、世の中の ERP と GrowthNow の差別化、生産管理の業務、生産管理システムに必要な機能、生産管理の業務フロー、生産管理の用語集、メタデータハブ入門</title><a href="../basics/00-curriculum.html"><path class="" d="M290.6,406.2 L441.4,406.2 L441.4,423.5 C366.0,423.5 366.0,430.1 290.6,426.4 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><path class="" d="M288.1,408.7 L438.9,408.7 L438.9,426.0 C363.5,426.0 363.5,432.6 288.1,428.9 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><path class="dm-b" d="M285.6,411.2 L436.4,411.2 L436.4,428.5 C361.0,428.5 361.0,435.1 285.6,431.4 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="289.6" y="423.2" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">学習ロードマップ＋11</text></a></g><g class="dm-d" data-doc="RD" data-near="AR-00 AR-01 AR-03 AR-04 AR-05 LB-00 AI-05 AI-07 AI-08 BD" tabindex="0"><title>要件定義書</title><path class="dm-b" d="M464.4,113.1 L520.4,113.1 L520.4,142.9 C492.4,142.9 492.4,154.2 464.4,147.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="468.4" y="125.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">要件</text><text x="468.4" y="137.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">定義書</text></g><g class="dm-d" data-doc="BD" data-near="AR-00 AR-02 AR-03 AR-04 AR-05 LB-00 AI-05 AI-08 RD" tabindex="0"><title>概要設計書</title><path class="dm-b" d="M543.4,113.1 L599.4,113.1 L599.4,142.9 C571.4,142.9 571.4,154.2 543.4,147.8 Z" fill="var(--bg2)" stroke="var(--muted,#5d6862)" stroke-width="0.8"/><text x="547.4" y="125.1" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">概要</text><text x="547.4" y="137.6" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">設計書</text></g><g class="dm-d" data-doc="PM-05" data-near=""><title>図の棚卸し</title><a href="../diagram-inventory.html"><rect class="dm-b" x="121.4" y="442.3" width="59.0" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="124.4" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">図の棚卸し</text></a></g><g class="dm-d" data-doc="PM-04" data-near=""><title>未決事項台帳</title><a href="../open-questions.html"><rect class="dm-b" x="187.4" y="442.3" width="69.4" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="190.4" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">未決事項台帳</text></a></g><g class="dm-d" data-doc="PM-01" data-near=""><title>PJ 運営ガイド</title><a href="../pj-operation-guide.html"><rect class="dm-b" x="263.8" y="442.3" width="77.3" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="266.8" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">PJ 運営ガイド</text></a></g><g class="dm-d" data-doc="PM-03" data-near=""><title>成果物一覧</title><a href="../requirements-deliverables.html"><rect class="dm-b" x="348.1" y="442.3" width="59.0" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="351.1" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">成果物一覧</text></a></g><g class="dm-d" data-doc="PM-06" data-near=""><title>改版履歴</title><a href="../revision-history.html"><rect class="dm-b" x="414.1" y="442.3" width="48.6" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="417.1" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">改版履歴</text></a></g><g class="dm-d" data-doc="PM-07" data-near=""><title>確認事項一覧</title><a href="../verification-items.html"><rect class="dm-b" x="469.7" y="442.3" width="69.4" height="16.5" rx="2" fill="var(--bg2)" stroke="var(--border,#d5d9d3)" stroke-width="0.8"/><text x="472.7" y="453.9" font-size="10" font-weight="400" fill="var(--text,#1d2420)" text-anchor="start">確認事項一覧</text></a></g><text x="0.0" y="453.9" font-size="10" font-weight="400" fill="var(--muted,#5d6862)" text-anchor="start">段階をまたいで使う文書</text></g></svg>

<!-- /diagram:o-01 -->

## 0. 先に結論

| 問い | いま言えること | 言えないこと |
|---|---|---|
| **どこで収益を取るか** | 入口の事業（AX コンサルティング・AX マイグレーション・受託開発・SES）は一回・人月の収益、GrowthNow は月額で積み上がる収益。**既存顧客は GrowthNow へ広げ、新規顧客は AX マイグレーション・AX コンサルティングから GrowthNow へつなげる**（D-16） | 入口の事業の単価・件数と、GrowthNow へ移る割合 |
| **誰に売るか** | **国内の中小企業で、製造・販売が主、年商 20 億円以上が目安、DX レベル 3 以下**（D-16。最終的なターゲット（図 Y-08））。既存の勤怠・経費・明細の利用企業と、案件で取引のある企業から当たる | 条件に合う企業が何社あるか。既存 830 社のうち何社が合うか |
| **何を訴えるか** | **守り**: 業務を 1 つにして二重入力と突合を減らす。大手 ERP より安い。自社で直せる。**攻め**: 1 つに持ったデータで、受注ごとの人件費込みの利益や資金の見通しを月次を待たずに出し、値決めや人の配置を決められる（案。§3.2） | どれも連携層・課金単位・分析基盤の未決に依存する |
| **どこが減るか** | 工程の間の受け渡しを **10 箇所**洗い出した（9 箇所は人手を想定、1 箇所は未確認）。連携層だけで消せるのは 2 箇所 | **顧客の実業務は 1 社も見ていない。削減時間は 1 件も測っていない** |
| **120 億に届くか** | 一律 @8,000 円なら、既存 18 万ライセンスの **69%（12.5 万）が移れば年 120 億**（ライセンスフィーだけ） | 何割が移るか。120 億が年額か累計か |
| **@8,000 円は見合うか** | 1 社あたり**年 約 1,979 万円**増える（置き換わる他製品の費用は引いていない）。埋めるには、全従業員の工数の 1〜2% の削減か、売上の約 1.0% の利益の改善が要る | 課金の単位（Q-41） |

**表記**: 決定には決定番号（D-16 等）を付ける。「（案）」と「素案」は執筆者の案でオーナー未確認、「（見立て）」はオーナーの見立てで決定ではない。指示の経緯は[改版履歴](../revision-history.md)に、決定の発言の原文は[未決事項台帳](../open-questions.md)の D-16 に、確かめていないことは[確認事項一覧](../verification-items.md)に置く。

---

## 1. 事業の全体像 — どこで収益を取るか

GrowthNow はアプリケーションだけの事業ではない。**顧客と最初に関係を作る入口の事業**と、**月額で積み上がる GrowthNow** の 2 層で整理する。全体イメージ詳細（図 A-20。[アーキテクチャ全体像](00-overview.md) §1.1）の AX 化・請負・受託・SES の段もここに入る。

**図 Y-06** 事業の全体と、GrowthNow への道筋。左が顧客、右の枠の中が自社の事業。収益の一覧は §1.1、道筋 1〜3 の中身は §1.2 の表

<!-- diagram:y-06 -->

<svg viewBox="0 -28 1084 568" role="img" aria-label="事業の全体。左に顧客が 3 つ、右の枠の中に自社の事業。顧客は入口の 4 つの事業か、既存顧客なら直接、GrowthNow へつながる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aBZ" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bBZ" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="297" y="44" width="786" height="448" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="756" y="80" width="312" height="330" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <path d="M252 228 L322 228" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M252 349 L322 349" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M322 119 L322 371" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M322 119 L344 119" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 203 L344 203" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 287 L344 287" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 371 L344 371" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 119 L756 119" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 203 L756 203" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 287 L756 287" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aBZ)"/>
  <path d="M18 228 L6 228 L6 22 L912 22 L912 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M18 124 L6 124" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="310" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">自社の事業</text>
  <text x="399.6" y="66" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">左の 4 つは一回・人月の収益、右は月額で積み上がる収益</text>
  <text x="18" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--info,#4f6fa8)">顧客</text>
  <rect x="18.0" y="80.0" width="234.0" height="88.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,80.0 V168.0 M246.0,80.0 V168.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,114.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="102.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 勤怠・経費・</text>
  <text x="149" y="120.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">明細の利用企業</text>
  <text x="149" y="137.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万 Lic と読める</text>
  <text x="149" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Q-15）</text>
  <rect x="18.0" y="184.0" width="234.0" height="88.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,184.0 V272.0 M246.0,184.0 V272.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,218.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="206.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 案件で取引の</text>
  <text x="149" y="224.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ある企業</text>
  <text x="149" y="241.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX・受託・SES・ERP</text>
  <text x="149" y="258.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カスタマイズの取引先</text>
  <rect x="18.0" y="288.0" width="234.0" height="122.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,288.0 V410.0 M246.0,288.0 V410.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,339.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="319" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">新規: DX レベル 3 以下</text>
  <text x="149" y="337" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">の中小企業</text>
  <text x="149" y="354" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製造（生産管理）・販売</text>
  <text x="149" y="371" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年商 20 億円以上（目安）</text>
  <text x="149" y="388" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">国内（当面）。D-16</text>
  <rect x="344.0" y="88.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="115" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="462" y="132" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務と AI 活用の支援 / 一回</text>
  <rect x="344.0" y="172.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX マイグレーション</text>
  <text x="462" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現行レガシーの移行 / 請負</text>
  <rect x="344.0" y="256.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受託開発・</text>
  <text x="462" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP カスタマイズ</text>
  <text x="462" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他新規開発・AI 受託 / 請負</text>
  <rect x="344.0" y="340.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="367" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SES</text>
  <text x="462" y="384" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要員の提供 / 人月</text>
  <text x="770" y="104" text-anchor="start" font-size="16" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="1054" y="103" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">全業務アプリ + 全データ</text>
  <rect x="770" y="118" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="144" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ライセンスフィー（月額・継続）</text>
  <text x="912" y="161" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@8,000 円 / 月の想定。単位は Q-41</text>
  <rect x="770" y="190" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="216" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">初期移行費用（一回）</text>
  <text x="912" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存データの取り込み・名寄せ</text>
  <rect x="770" y="262" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="288" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受託追加開発・アドオン（一回）</text>
  <text x="912" y="305" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ユーザー固有のアドオン環境</text>
  <rect x="770" y="334" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="360" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">導入・活用の AX コンサル（一回）</text>
  <text x="912" y="377" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品の「コンサル不要」と逆向き §1.3</text>
  <text x="668" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 2 導入へつなぐ</text>
  <text x="668" y="195" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 1 移行先に提案</text>
  <text x="668" y="279" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">将来の移行（素案）</text>
  <text x="520" y="17" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 3 既存顧客は GrowthNow へ広げる（アップセルなど。§1.2）</text>
  <rect x="312" y="430" width="756" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="690" y="450" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発（Claude Code）</text>
  <text x="690" y="467" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自社の開発力。受託・移行・GrowthNow の開発の原価を下げる（置き場所は案）</text>
  <text x="10" y="520" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="506.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,506.0 V526.0 M70.0,506.0 V526.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">社外（顧客）</text>
  <rect x="172.0" y="506.0" width="26.0" height="20.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入口の事業</text>
  <path d="M282.0 516 L316.0 516" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aBZ)"/>
  <text x="322" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">つながり。道筋 1〜3 は決定（D-16）</text>
  <path d="M551.6800000000001 516 L585.6800000000001 516" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aBZ)"/>
  <text x="591.68" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">素案</text>
</svg>

<!-- /diagram:y-06 -->

### 1.1 事業ごとの収益の取り方

| 事業 | 何を売るか | 収益の形 | GrowthNow とのつながり |
|---|---|---|---|
| **GrowthNow ライセンス** | 全業務アプリ + 全データの保有 | **月額・継続**（@8,000 円 / 月の想定。Q-41: 課金単位） | 本体 |
| GrowthNow 初期移行費用 | 現行システムからの取り込み・名寄せ | 一回 | 導入のたびに発生 |
| GrowthNow 受託追加開発 | 個社向けのアドオン | 一回 | 導入後の拡張 |
| GrowthNow 導入・活用の AX コンサル | 導入と活用の支援 | 一回 | 導入後。入口の AX コンサルティングとの分け方は §1.3（案） |
| **AX コンサルティング** | 業務と AI 活用の支援 | 一回（コンサルフィー） | **入口**。GrowthNow の導入につなげる（D-16） |
| **AX マイグレーション** | 現行レガシーの移行 | 一回（請負） | **入口**。移行先として GrowthNow を提案する（D-16） |
| 受託開発・ERP カスタマイズ | 他新規開発・AI 受託開発・ERP のカスタマイズ | 一回（請負） | 将来の移行先として GrowthNow（素案） |
| SES | 要員の提供 | 人月 | 業務知識の蓄積（使ってよい範囲は N31: 過去案件の知識を読ませる範囲） |

- 出どころはブループリントと全体イメージ詳細。導入・活用の AX コンサルを入口と導入後に分けたのは執筆者
- AI 駆動開発は収益源ではなく、受託・移行・GrowthNow の開発を安く速くする**原価の側**に置いた（案。外販にするかは未確認）
- **単価・件数・粗利は、どの事業も手元に無い。** ブループリントの数字（6 億・830 社・18 万 Lic）は現状クラウドサービスのもの

### 1.2 GrowthNow へつなげる道筋

道筋は 3 本（D-16）。売り方の言葉は、**アップセル** = いま買っている自社製品の上位・拡張を売る、**置き換え** = 他社製品やレガシーの代わりに入れる、**クロスセル** = 別の製品を合わせて売る、の意味で使う（分け方は案）。

| # | 道筋 | 対象 | 売り方 | 取る収益 |
|---|---|---|---|---|
| 1 | **AX マイグレーション → GrowthNow** | DX レベル 3 以下の企業（§2.5）、案件の取引先 | 移行先として提案する | 移行の請負 → ライセンス + 初期移行費用 |
| 2 | **AX コンサルティング → GrowthNow** | 同上 | 業務の見直しの結果として導入する | コンサルフィー → ライセンス |
| 3 | **既存顧客 → GrowthNow** | 勤怠・経費・明細の利用企業 | **アップセル**。勤怠・経費・明細 → HCM・会計 → ERP と段階的に広げる（案） | 単価の引き上げ（@400 → @8,000 円）+ 初期移行費用 |
| 3 | 同上 | 案件で取引のある企業 | ERP カスタマイズ・AX の取引先は**置き換え**（案）。SES・ERP と無関係の受託の取引先は**クロスセル**にもなる（見立て） | ライセンス + 初期移行費用 |

- 道筋 1・2 は、**入口の事業で先に売上が立ち、GrowthNow の売上は後から積み上がる**。GrowthNow へ移る割合と時期の実績はまだ無い
- 道筋 3 のうち勤怠・経費・明細の利用企業の分が、§5 の 120 億の計算そのもの。案件の取引先の分は入っていない
- 830 社とはすでに契約があり、勤怠・経費・明細のデータも手元にある。新規より獲得の費用がかからず、データの引き継ぎ（§3.1 の訴求点 2）がそのまま言える。これが道筋 3 の強み（案）
- 830 社の全部が §2.1 の条件に合うわけではない。合う企業には ERP まで、合わない企業には HCM・会計までを提案する分け方が考えられる（案）
- 受託開発・ERP カスタマイズからの移行（図 Y-06 の破線）は、全体イメージ詳細の「将来の移行」の矢印を写した素案

**気をつけること**（案。顧客には確かめていない）

| 売り方 | 気をつけること |
|---|---|
| アップセル | 単価が一度に 20 倍になると移りにくい。段階的に広げるのはこのため。課金をモジュール別にする素案（§6.3）と合う |
| 置き換え | 改修を請けている ERP を置き換えると、その改修の売上は減る |
| クロスセル | SES・受託の窓口は情報システム部門や開発の担当であることが多く、ERP を決める部門とは別。**客先で知った業務やシステムの情報を営業に使うと、契約の守秘義務に触れるおそれがある**（契約は確かめていない。営業での利用は N31: 過去案件の知識を読ませる範囲 の問いに入っておらず、扱いは未決。確認事項一覧の AR-01-39） |

### 1.3 収益の性質と、ぶつかるところ

- **事業の規模（120 億）はライセンスの側で作る**と読める。入口の事業の売上を含むかは未確認（§5）
- 製品の売り文句と収益が逆を向く。「顧客が自分で改修できる」「コンサル不要」を進めるほど、受託追加開発と AX コンサルフィーは減る。どちらを主にするかは経営判断（Q-01: 顧客が改修できる範囲 / Q-06: 「BI 不要」の水準）
- 入口の AX コンサルティング（導入前の業務の見直し）と、製品が目指す「コンサル不要」（導入後の分析・活用）は対象の時期が違う、という読み方はできる（案）

---

## 2. 誰に売るか — 最終的なターゲット

**図 Y-08** 最終的なターゲット — 狙う顧客と、どこから当たるか

<!-- diagram:y-08 -->

<svg viewBox="0 0 1160 556" role="img" aria-label="最終的なターゲット。左は条件を入れ子の枠で絞った図で、外から法人 233 万社・企業 163 万社（ブループリントの数字。2 つの関係と国内かは未確認）、中小企業・年商 20 億円以上（目安）、製造（生産管理）・販売が主、DX レベル 3 以下（狙う顧客、D-16）。社数は外側以外は未確認。レベル 4〜5 は未決。一番内側を 2 つに分け、レベル 0〜1 は DX が進んでいない企業で、入口は AX コンサルティングと AX マイグレーション、訴求は守り（案）。レベル 2〜3 は既存システムの移行の対象で、入口は AX マイグレーションか直接の導入（未確認）、訴求は攻め（案）。右はどこから当たるか: 既存の勤怠・経費・明細の利用企業（830 社）はアップセル（D-16）で、勤怠・経費・明細から HCM・会計・ERP へ段階的に広げる案。既存の案件で取引のある企業は、ERP カスタマイズと AX の取引先は置き換え（案）、SES と ERP と無関係の受託の取引先はクロスセル（見立て）。新規は入口の事業から（D-16）。" style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="y8g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker></defs>
  <rect x="20" y="40" width="700" height="470" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="36" y="67" font-size="13.5" font-weight="700" fill="var(--text)">法人 233 万社・企業 163 万社</text>
  <text x="704" y="67" text-anchor="end" font-size="10.5" fill="var(--muted)">ブループリントの数字（関係と国内かは未確認）</text>
  <rect x="40" y="84" width="660" height="414" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="56" y="111" font-size="13.5" font-weight="700" fill="var(--text)">中小企業・年商 20 億円以上（目安）</text>
  <text x="684" y="111" text-anchor="end" font-size="10.5" fill="var(--muted)">社数は未確認</text>
  <rect x="60" y="128" width="620" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="76" y="155" font-size="13.5" font-weight="700" fill="var(--text)">製造（生産管理）・販売が主</text>
  <text x="664" y="155" text-anchor="end" font-size="10.5" fill="var(--muted)">社数は未確認</text>
  <rect x="80" y="172" width="580" height="302" rx="12" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="2.4"/>
  <text x="96" y="199" font-size="13.5" font-weight="700" fill="var(--text)">DX レベル 3 以下 — 狙う顧客（D-16）</text>
  <text x="644" y="199" text-anchor="end" font-size="10.5" fill="var(--muted)">レベル 4〜5 は未決（N40）</text>
  <rect x="100" y="214" width="265" height="240" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2"/>
  <text x="116" y="244" font-size="15" font-weight="700" fill="var(--warn)">レベル 0〜1</text>
  <text x="116" y="266" font-size="12.5" font-weight="700" fill="var(--text)">DX が進んでいない</text>
  <line x1="116" y1="280" x2="349" y2="280" stroke="var(--border)"/>
  <text x="116" y="302" font-size="11" fill="var(--text)">入口: AX コンサルティング・</text>
  <text x="116" y="324" font-size="11" fill="var(--text)">　AX マイグレーション（道筋 1・2）</text>
  <text x="116" y="346" font-size="11" fill="var(--text)">訴求: 守り — 二重入力と突合を</text>
  <text x="116" y="368" font-size="11" fill="var(--text)">　減らす（案）</text>
  <text x="116" y="390" font-size="11" fill="var(--muted)">業務の見直しとシステムの入れ替えの</text>
  <text x="116" y="412" font-size="11" fill="var(--muted)">両方が要る（案）</text>
  <rect x="375" y="214" width="265" height="240" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="391" y="244" font-size="15" font-weight="700" fill="var(--ok)">レベル 2〜3</text>
  <text x="391" y="266" font-size="12.5" font-weight="700" fill="var(--text)">既存システムの移行の対象</text>
  <line x1="391" y1="280" x2="624" y2="280" stroke="var(--border)"/>
  <text x="391" y="302" font-size="11" fill="var(--text)">入口: AX マイグレーション、または</text>
  <text x="391" y="324" font-size="11" fill="var(--text)">　直接の導入（どちらかは未確認）</text>
  <text x="391" y="346" font-size="11" fill="var(--text)">訴求: 攻め — 1 つに持ったデータで</text>
  <text x="391" y="368" font-size="11" fill="var(--text)">　経営を決める（案）</text>
  <text x="391" y="390" font-size="11" fill="var(--muted)">部門ごとのシステムの寄せ集めを</text>
  <text x="391" y="412" font-size="11" fill="var(--muted)">1 つにまとめる（案）</text>
  <text x="770" y="30" font-size="13.5" font-weight="700" fill="var(--accent2)">どこから当たるか</text>
  <rect x="770" y="70" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="782" y="91" font-size="13" font-weight="700" fill="var(--text)">既存: 勤怠・経費・明細の利用企業</text>
  <text x="782" y="110" font-size="10.5" fill="var(--muted)">830 社・18 万 Lic と読める（Q-15）</text>
  <text x="782" y="126" font-size="10.5" fill="var(--muted)">→ アップセル（道筋 3。D-16）</text>
  <text x="782" y="142" font-size="10.5" fill="var(--muted)">勤怠・経費・明細 → HCM・会計 → ERP（案）</text>
  <text x="782" y="158" font-size="10.5" fill="var(--muted)">条件に合わない企業は HCM・会計まで（案）</text>
  <line x1="770" y1="125" x2="664" y2="125" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#y8g)"/>
  <rect x="770" y="200" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="782" y="221" font-size="13" font-weight="700" fill="var(--text)">既存: 案件で取引のある企業</text>
  <text x="782" y="240" font-size="10.5" fill="var(--muted)">ERP カスタマイズ・AX → 置き換え（案）</text>
  <text x="782" y="256" font-size="10.5" fill="var(--muted)">SES・ERP と無関係の受託</text>
  <text x="782" y="272" font-size="10.5" fill="var(--muted)">　→ クロスセルにもなる（見立て）</text>
  <text x="782" y="288" font-size="10.5" fill="var(--muted)">数と内訳は未確認</text>
  <line x1="770" y1="255" x2="664" y2="255" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="5 4" marker-end="url(#y8g)"/>
  <rect x="770" y="330" width="370" height="110" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="782" y="351" font-size="13" font-weight="700" fill="var(--text)">新規</text>
  <text x="782" y="370" font-size="10.5" fill="var(--muted)">入口の事業から（道筋 1・2。D-16）</text>
  <text x="782" y="386" font-size="10.5" fill="var(--muted)">AX マイグレーション・AX コンサルティング</text>
  <text x="782" y="402" font-size="10.5" fill="var(--muted)">届け方はマーケティング素案（A-9）で決める</text>
  <line x1="770" y1="385" x2="664" y2="385" stroke="var(--ok)" stroke-width="2.2" marker-end="url(#y8g)"/>
  <text x="580" y="540" text-anchor="middle" font-size="10.5" fill="var(--muted)">緑の実線は D-16（オーナー決定）。点線は売り方が案・見立てで未決。外側の 233 万社・163 万社（ブループリント）を除き、どの層も社数は未確認。実際の振り分けは戦略・体制と IT システムの 2 群の組み合わせで決める（§2.5.4）</text>
</svg>

<!-- /diagram:y-08 -->

### 2.1 狙う顧客層

条件は D-16。DX の進み具合は §2.5 で判定する。

| 軸 | 条件 | 確かめること |
|---|---|---|
| 地域 | **国内**（当面） | — |
| 規模 | **中小企業**、**年商 20 億円以上**が目安 | 中小企業基本法（第 2 条）の定義は資本金と従業員数で、年商では決まっていない。どちらの物差しで絞るかは未確認 |
| 業種 | **製造（生産管理）・販売**が主 | GrowthNow の ERP 群（販売管理・生産管理・店舗管理。D-09）と合う。生産の形態は N36（既存 830 社のうち製造業は何社で、どの生産形態か） |
| DX の進み具合 | **DX 推進指標のレベル 3 以下**。0〜1 は DX が進んでいない企業、2〜3 は既存システムの移行の対象 | レベル 4 以上を入れるかとしきい値は未決（N40: DX レベルのしきい値） |

### 2.2 既存顧客への当て方

| 既存顧客 | 当て方 | 確かめること |
|---|---|---|
| **勤怠・経費・明細の利用企業**（現状クラウドサービスの 830 社・18 万 Lic と読める。Q-15: 現状クラウドサービスの正体） | 道筋 3 のアップセル（§1.2） | 830 社のうち §2.1 の条件に合う社数。いま販売・生産・会計を何で運用しているか |
| **案件で取引のある企業**（AX・受託・SES・ERP カスタマイズの取引先。数は未確認） | 置き換え・クロスセル（§1.2）。レガシーを抱えていれば道筋 1・2 の入口から入る（案） | 取引先の数と内訳 |

### 2.3 新規顧客の獲得

- 入口は道筋 1・2。DX レベル 0〜1 の企業には、いきなり ERP を入れ替えるのではなく、レガシーの移行や業務の見直しを先に請けて関係を作る（案）
- 届け方（直販・販売パートナー・展示会・Web など）は、企画の成果物「マーケティング素案」（A-9）で決める
- 市場の大きさはブループリントの法人 233 万社・企業 163 万社まで。**§2.1 の条件で絞った社数は無い**

### 2.4 まだ数字が無いもの

| 要るもの | 何に使うか | 取り方 |
|---|---|---|
| §2.1 の条件に合う国内の企業数 | 市場の大きさ（企画の成果物「ターゲット市場・顧客像」） | 公的統計（経済センサス等）や企業データベース。**どれを使えるかは未確認** |
| 既存 830 社の業種・規模の内訳 | 道筋 3 の対象の数 | 現状クラウドサービスの契約データ（N36 と同じ） |
| 案件の取引先の数と内訳 | 道筋 1・2、置き換え・クロスセルの対象の数 | 社内の案件の記録 |
| 入口の事業の単価・件数と、GrowthNow へ移る割合 | 120 億の道筋を入口の側から組む（企画の成果物「目標と達成シナリオ」） | 過去の案件の実績、または仮置き |
| 顧客ごとの DX レベル | 入口の振り分け（§2.5） | ヒアリング。既存顧客は案件の担当から聞く（案） |

### 2.5 DX レベルの判定 — DX 推進指標で測る

物差しは、経済産業省と情報処理推進機構（IPA）の「DX 推進指標」（2026 年 2 月改訂）。**顧客の成熟度レベルをヒアリングで聞き取り、そのレベルで判定する。** 出典は [「DX推進指標」のガイダンス](https://www.meti.go.jp/policy/it_policy/investment/dx-suishin-guidance.pdf)（2026 年 8 月、84 ページ。以下「ガイダンス」）。本節のページ番号は PDF のページ番号（下端に印刷されたページ番号より 1 大きい）。

**図 Y-07** DX レベルの判定と入口への振り分け（案）

<!-- diagram:y-07 -->

<svg viewBox="0 0 1160 440" role="img" aria-label="DX レベルの判定と入口への振り分け。上に DX 推進指標の成熟度レベル 0〜5（未着手、一部の部門で散発的、全社戦略に基づく一部の部門、各部門、不断の見直しと部門横断、社会価値の創出）。レベル 0〜1 は DX が進んでいない企業、レベル 2〜3 は既存システムの移行の対象（オーナー決定 2026-12-18）、レベル 4〜5 は狙う範囲に入れるかが未決。下に 2 行 2 列の振り分け案: 横は戦略・体制の設問 4・10・17、縦は IT システムの設問 23・24・25 のレベル（0〜1 / 2〜3）。両方 0〜1 は AX コンサルティングから AX マイグレーション、戦略 2〜3 で IT 0〜1 は AX マイグレーション、戦略 0〜1 で IT 2〜3（IT の方針はあるが DX 戦略が明確でない）は AX コンサルティング、両方 2〜3 は既存システムの移行で GrowthNow へ。データの設問 5・6 は訴求点の選び方、人材の設問 22 は伴走の重み、定量指標のデータ鮮度・決算の日数・業務のデジタル化率は削減の根拠に使う。どちらかがレベル 4 以上の企業としきい値は未決。" style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="20" y="22" font-size="13.5" font-weight="700" fill="var(--accent2)">DX 推進指標の成熟度レベル（全設問共通の考え方）と、狙う範囲</text>
  <rect x="20" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--warn) 10%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="110" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 0</text>
  <text x="110" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">未着手</text>
  <rect x="208" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--warn) 10%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="298" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 1</text>
  <text x="298" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">一部の部門で散発的</text>
  <rect x="396" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--ok) 10%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="486" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 2</text>
  <text x="486" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">全社戦略・一部の部門</text>
  <rect x="584" y="66" width="180" height="52" rx="8" fill="color-mix(in srgb,var(--ok) 10%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="674" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 3</text>
  <text x="674" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">全社戦略・各部門</text>
  <rect x="772" y="66" width="180" height="52" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="862" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 4</text>
  <text x="862" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">不断の見直し・部門横断</text>
  <rect x="960" y="66" width="180" height="52" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="1050" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">レベル 5</text>
  <text x="1050" y="107" text-anchor="middle" font-size="10.5" fill="var(--muted)">社会価値を創出</text>
  <path d="M20,60 V54 H388 V60" fill="none" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="204.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">DX が進んでいない</text>
  <path d="M396,60 V54 H764 V60" fill="none" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="580.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ok)">既存システムの移行の対象（オーナー決定 12/18）</text>
  <path d="M772,60 V54 H1140 V60" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="956.0" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="var(--muted)">狙う範囲に入れるかは未決（N40）</text>
  <text x="20" y="146" font-size="13.5" font-weight="700" fill="var(--accent2)">2 つの群がどちらもレベル 3 以下なら狙う範囲。群のレベルで入口へ振り分ける（群への当て方と振り分けは執筆者の案）</text>
  <text x="550" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">戦略・体制の設問（4・10・17）のレベル</text>
  <text x="400.0" y="200" text-anchor="middle" font-size="11" fill="var(--muted)">レベル 0〜1</text>
  <text x="700.0" y="200" text-anchor="middle" font-size="11" fill="var(--muted)">レベル 2〜3</text>
  <text x="20" y="268.0" font-size="12" font-weight="700" fill="var(--text)">IT システムの設問</text>
  <text x="20" y="286.0" font-size="12" font-weight="700" fill="var(--text)">（23・24・25）のレベル</text>
  <text x="238" y="258.0" text-anchor="end" font-size="11" fill="var(--muted)">レベル 0〜1</text>
  <text x="238" y="354.0" text-anchor="end" font-size="11" fill="var(--muted)">レベル 2〜3</text>
  <rect x="256" y="210" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="270" y="236" font-size="13" font-weight="700" fill="var(--text)">AX コンサル → AX マイグレーション</text>
  <text x="270" y="258" font-size="10.5" fill="var(--muted)">経営の DX が未着手で、システムも足かせ</text>
  <text x="270" y="276" font-size="10.5" fill="var(--muted)">業務の見直しから入る</text>
  <rect x="556" y="210" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="570" y="236" font-size="13" font-weight="700" fill="var(--text)">AX マイグレーション</text>
  <text x="570" y="258" font-size="10.5" fill="var(--muted)">全社戦略はあるが、システムが足かせ</text>
  <text x="570" y="276" font-size="10.5" fill="var(--muted)">移行先として GrowthNow</text>
  <rect x="256" y="306" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="270" y="332" font-size="13" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="270" y="354" font-size="10.5" fill="var(--muted)">IT の方針はあるが、DX 戦略が不明確</text>
  <text x="270" y="372" font-size="10.5" fill="var(--muted)">業務の見直しから GrowthNow へ</text>
  <rect x="556" y="306" width="288" height="84" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2"/>
  <text x="570" y="332" font-size="13" font-weight="700" fill="var(--text)">既存システムの移行</text>
  <text x="570" y="354" font-size="10.5" fill="var(--muted)">戦略もシステムもあるが部門ごとの寄せ集め</text>
  <text x="570" y="372" font-size="10.5" fill="var(--muted)">GrowthNow へ移す（オーナー決定 12/18）</text>
  <rect x="864" y="210" width="276" height="180" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="876" y="231" font-size="12" font-weight="700" fill="var(--text)">ほかの設問の使い方</text>
  <text x="876" y="250" font-size="10.5" fill="var(--muted)">データ（5・6）: 訴求点の選び方</text>
  <text x="876" y="266" font-size="10.5" fill="var(--muted)">人材（22）: 伴走の重み</text>
  <text x="876" y="282" font-size="10.5" fill="var(--muted)">定量: データ鮮度・決算の日数・</text>
  <text x="876" y="298" font-size="10.5" fill="var(--muted)">  業務のデジタル化率 → 削減の根拠</text>
  <text x="876" y="314" font-size="10.5" fill="var(--muted)">どちらかがレベル 4 以上 → 未決（N40）</text>
  <text x="876" y="330" font-size="10.5" fill="var(--muted)">しきい値も未決（N40）</text>
  <text x="580" y="424" text-anchor="middle" font-size="10.5" fill="var(--muted)">レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。設問の絞り込み・群の分け方・振り分けは執筆者の案で、オーナー未確認</text>
</svg>

<!-- /diagram:y-07 -->

#### 2.5.1 DX 推進指標の作り

経営者と社内の関係者が DX の現状と課題を共有するための**自己診断の指標**で、規模・業種を問わず全事業者が対象（p.4・p.6・p.9）。デジタルガバナンス・コード 3.0 の 5 つの柱ごとに設問があり、「望ましい方向性」に基づく **35 問**（設問 1〜35）を**成熟度レベル 0〜5 で答える**（p.13・p.17。35 問は p.24〜p.79 で数えた）。

<details>
<summary>指標の構成・提出の利点の詳細</summary>

| 項目 | 中身（ガイダンスの記載） |
|---|---|
| 5 つの柱 | 1 経営ビジョン・ビジネスモデル / 2 DX 戦略 / 3 DX 戦略の推進（3-1 組織づくり・3-2 デジタル人材・3-3 IT システム・サイバーセキュリティ）/ 4 成果指標と見直し / 5 ステークホルダーとの対話（p.13） |
| 設問の種類 | 定性指標が 2 種類。「認定基準」に基づく設問（している／していない。DX 認定を取っていない事業者は回答必須）と、「望ましい方向性」に基づく設問（レベル 0〜5）。ほかに定量指標（任意）（p.13・p.16・p.17・p.19） |
| 提出すると | IPA に提出すると、全国や業界内での位置づけが分かるベンチマークレポートを受け取れる。提出した中小企業者は、設備投資等の資金について日本政策金融公庫から基準利率より 0.2% 低い利率で融資を受けられる（p.8・p.9） |

</details>

#### 2.5.2 成熟度レベル

全設問に共通の考え方（p.18）を、全社戦略の有無と広がりで 3 段にまとめる（**まとめ方は案**。段の文言は p.18 から取った）。

| レベル | 考え方（p.18） | GrowthNow から見た読み（案） |
|---|---|---|
| 0 未着手 / 1 一部の部門での散発的実施 | 全社戦略が無いか明確でない（段のまとめは案） | **DX が進んでいない**。業務の見直しとシステムの入れ替えの両方が要る |
| 2 全社戦略に基づく一部の部門での戦略的実施 / 3 全社戦略に基づく各部門での実施 | 全社戦略はあるが、各部門の取組をまとめたもの | 部門ごとのシステムの寄せ集めが残りやすく、**既存システムを GrowthNow へ移す**余地がある（訴求点 1 の「1 つにまとめる」が効く） |
| 4 全社戦略に基づく不断の見直し・部門横断的な実施 / 5 個社の取組を超え、社会価値を創出している | 全社戦略が浸透し、不断に見直し、部門横断で実施。5 は個社を超えた取組 | 全社最適がすでに進んでいる |

回答の決まり（p.20・p.21）: 要件を**全て**満たすレベルを選ぶ。部門が無い中堅・中小企業は「部門」を役割・チームに読み替えてよい。

#### 2.5.3 ヒアリングで聞く設問（案）

35 問を全部聞くのは商談の場では多いため、GrowthNow と道筋の判断に効く 9 問に絞る（**絞り込みは案**）。設問の文はガイダンス p.24〜p.79 の要旨。

| 群 | 設問 | 要旨 | 何に使うか |
|---|---|---|---|
| 戦略・体制 | 4 / 10 / 17 | 経営者自らが DX 戦略を構築しているか / 全社を巻き込む推進体制があるか / 推進の責任者が組織上に位置づけられ任命されているか | 道筋 2（AX コンサルティング）の要否。商談で誰と話すか |
| IT システム | 23 / 24 / 25 | 情報資産の現状を分析・評価しているか / 技術的負債を生まない全社戦略と対策があるか / 既存の IT システムとデータが新しい技術と短期間に連携できているか | 道筋 1（AX マイグレーション）の要否。GrowthNow の連携・AI の訴求 |
| データ | 5 / 6 | データマネジメントの全社戦略があるか / 経営陣がデータを資産と認識し活用しているか | §3 の訴求点の選び方（守りか攻めか） |
| 人材 | 22 | DX を推進する人材のスキルと量が明確で、確保しているか | 伴走（§3.1 の訴求点 7）の重み |

定量指標（任意）のうち、データ鮮度・決算処理スピード・業務プロセスのデジタル化率は、§4 の削減と §3 の訴求点の根拠に使える（p.19）。

<details>
<summary>採らなかった設問と理由（案）</summary>

| 設問 | 中身 | 採らなかった理由 |
|---|---|---|
| 1〜3・8・9 | 企業間連携、社会課題、ビジネスモデルの変革 | 経営ビジョン・事業の変革の設問で、入口の振り分けに直接は効かない |
| 7 | サプライチェーン内の取引先とのデータ連携 | ERP に効くが、法令・ガイドラインに基づく方針の有無を問う設問。入れるかは N40 で決める |
| 11〜16・18・19 | 外部リソース、役割と権限、投資・予算、マインドセット等 | 体制は 10・17 で代表させた。15（DX の予算を IT の保守予算と別に管理しているか）は投資の余力に効く可能性があり、入れるかは N40 で決める |
| 20・21 | スキルの明確化、リテラシー教育 | 人材は 22 で代表させた |
| 26〜29 | サイバーセキュリティ | 入口の振り分けには使わない |
| 30・31 | 成果指標の設定と評価、取締役会のモニタリング | 導入後の評価に効く。31 は取締役会設置会社が前提 |
| 32〜35 | 対外発信・開示 | 中小企業の商談では聞きにくいと考える（未確認） |

</details>

#### 2.5.4 判定と、入口への振り分け

**レベル 3 以下を狙う範囲とし、レベル 2〜3 も既存システムの移行の対象とする**（D-16）。群に当てはめ、**戦略・体制と IT システムの 2 つの群がどちらもレベル 3 以下の企業を狙う範囲とする**（群への当て方と振り分けは案）。

| 戦略・体制（4・10・17） | IT システム（23・24・25） | 読み | 入口 |
|---|---|---|---|
| 0〜1 | 0〜1 | 経営の DX が始まっておらず、システムも足かせ | AX コンサルティング → AX マイグレーション |
| 2〜3 | 0〜1 | 全社戦略はあるが、システムが足かせ | AX マイグレーション（道筋 1） |
| 0〜1 | 2〜3 | IT の方針はあるが、DX 戦略・推進体制が明確でない | AX コンサルティング（道筋 2） |
| 2〜3 | 2〜3 | 戦略もシステムもあるが、部門ごとの寄せ集め | **既存システムの移行**で GrowthNow へ（D-16）。道筋 1 に含めて請けるか、直接の導入として受けるかは未確認 |
| どちらかが 4 以上 | — | 少なくとも片方の群で全社最適が進んでいる | 狙う範囲に入れるかは未決（N40） |

- 既存顧客にも同じヒアリングを当て、売り方の順と入口の事業を挟むかの判断に使う（案）
- 聞くのは**顧客の自己申告**で、IPA への提出とは別。提出済みなら結果とベンチマークレポートを見せてもらう（案）
- AX コンサルティングの中で自己診断と提出を支援すれば、顧客はベンチマークと融資の金利の優遇を受けられる可能性がある。訴求に使える（案。融資の条件は公庫の側で確かめていない）
- **しきい値（群の何問がそのレベルなら群のレベルとするか）、群の分け方、レベル 4 以上の扱い、ヒアリングの担い手は未決**（N40）

---

## 3. 何を訴えるか — アプリケーションの訴求点

§2 の顧客（DX レベル 3 以下の、製造・販売の中小企業）に向けた訴求点の素案。**どれも裏付けの途中**で、表の右の列が埋まるまでは言い切れない。訴求点は守りと攻めに分ける。

| | 守り — 減らす | 攻め — データで決める |
|---|---|---|
| 言うこと | 二重入力・突合・費用が減る | 経営と現場の判断が、数字に基づいて早くできる |
| 効く顧客（案） | DX レベル 0〜1。まず手作業を減らしたい企業 | DX レベル 2〜3。部門ごとの数字をつないで使いたい企業（設問 6: データ活用） |
| 測り方 | 削減時間・削減費用（§4・§6） | 判断の速さと利益の改善（金額に直していない） |

### 3.1 守り — 減らす

| # | 訴求点 | 誰に効くか | 裏付け（いまの状態） |
|---|---|---|---|
| 1 | **販売・生産から勤怠・給与・会計までを 1 つにする**。二重入力と突合が減る | 業務ごとに別のシステムや表計算を使う企業 | §4 の 10 箇所のうち 7 箇所が連携層を前提にし、連携層は未実装。会計を中に持つかは Q-39 |
| 2 | **いまの勤怠・経費・明細のデータをそのまま引き継げる** | 既存の利用企業 | 移行機能の設計が無い。範囲は未決 |
| 3 | **大手の ERP より安い**（@8,000 円 / 月。ブループリントは D365 BC を @20,000 円と記載） | ERP の費用で導入をあきらめていた企業 | 課金単位が未決（Q-41）で、比べる単位が揃っていない（§6.3。[ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)） |
| 4 | **自社で画面や項目を直せる**（キントーン化。D-02） | 業務の変化が速い企業 | 直せる範囲が未決（Q-01） |
| 5 | **BI ツールやコンサルなしで経営の数字が見える** | 月次の集計を手でまとめている企業 | 指標定義を誰が持つか（Q-06）、分析基盤（Q-32）が未決 |
| 6 | **AI を業務の中で使える**（製品の中の AI は Claude Code と Claude に寄せる。D-11） | 人手が足りない企業 | 呼ぶ経路とカスタマイズの形は未決 |
| 7 | **移行から導入・定着まで同じ会社が伴走する** | DX の担当者がいない企業 | 体制と提供できる件数は未確認 |

### 3.2 攻め — データで経営を決める

「データドリブン」を言葉で言うのではなく、**販売・生産と勤怠・給与・会計を 1 つに持つから決められること**を挙げる（どれも案）。

| # | 決められること | 使うデータ | 前提（未決・未確認） |
|---|---|---|---|
| A1 | **受注・製品・顧客ごとの、人件費まで含めた利益** → 値決め、採算の悪い受注の見直し | 受注・出荷、製造指図・実績、作業時間（勤怠）、賃率（給与） | 勤怠の打刻を受注・製造指図の単位で取れるかは未確認。原価計算の方式は未決 |
| A2 | **受注見込みから先の人員・残業・外注** → 人の配置、外注や採用の前倒し | 受注残・見込み、生産計画、勤怠の稼働と残業 | 見込みの入力を営業が続けるかは未確認 |
| A3 | **資金の見通し** → 仕入れの時期、資金の手当て | 売掛・買掛、給与・賞与の支払、経費 | 会計を中に持つか（Q-39） |
| A4 | **月次を待たずに損益の見込み** → 月の途中で手を打つ | 上の全部を日次で集計 | 分析基盤（Q-32）、指標定義（Q-06） |
| A5 | **AI による気づきと試算** → 粗利率の急な低下に早く気づく、「単価を上げたら」の試算 | 上の全部 | 製品の中の AI の呼び方とカスタマイズの形は未決 |

- **A1 が一番 GrowthNow らしい**（案）。販売・生産の ERP と勤怠・給与が別の製品だと、人件費は部門ごとの按分になりやすく、受注ごとには出しにくい
- 金額に直すなら利益の改善で見る。§6.1 の差額（1 社あたり年 約 1,979 万円）を攻めだけで埋めるには、年商 20 億円の企業で**利益を売上の約 1.0% 改善する必要がある**。損益分岐の目安で、効果の見込みではない（217 Lic と年商 20 億円を同じ 1 社に当てた仮定。217 Lic はブループリントの 1 社平均）
- データが 1 つに揃う（守り）までは攻めは出せない。AX コンサルティングで攻めの姿を先に描き、守りの移行の範囲を決める当て方が考えられる（案）

### 3.3 競合に対して言える条件

**「全データ保有」「データドリブン」という言葉だけでは、競合も同じことを言っているため訴求にならない。** 言える条件は次の 3 つ（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.6 の提案で、決定ではない）。

| # | 条件 | 売上のどこに効くか |
|---|---|---|
| 1 | 既存 830 社に届くこと（すでに取引がある） | §5 の移行率そのもの |
| 2 | 安く届けられること（運用費が単価に収まることが前提。Q-34: イベント配信基盤と運用費） | 新規獲得 |
| 3 | 販売・生産から日本の勤怠・給与まで 1 つで持つこと。攻めの A1 の根拠にもなる | §4 の箇所 8（給与 → 仕訳）が繋がって初めて言える |

---

## 4. 業務の流れと、人手が挟まっていると想定した箇所

**3 本の流れを追い、工程の間で人が繋いでいると想定した箇所に番号を打った。** 3 本は、モノとカネ（受注から月次締めまで）、ヒト（入社から人件費の計上まで）、経営（締めから判断まで）。経営の流れは、モノとカネの流れの終わりの月次締めから始まる。

**図 Y-05** 業務の流れと、人が受け渡す 10 箇所

<!-- diagram:y-05 -->

<svg viewBox="0 -28 1084 704" role="img" aria-label="業務の流れ。受注から月次締め、入社から人件費の計上、締めから判断までの 3 本が会計でつながる。工程の間の 10 箇所に番号を付け、輪の色で人手の型を示す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
  <defs><marker id="aHO" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bHO" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="22" y="0" width="1062" height="68" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="0" width="80" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="68" width="1062" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="68" width="80" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="136" width="1062" height="72" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="136" width="80" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="208" width="1062" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="208" width="80" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="280" width="1062" height="132" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="280" width="80" height="132" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="412" width="1062" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="412" width="80" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="480" width="1062" height="68" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="480" width="80" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="548" width="1062" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="548" width="80" height="68" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="0" width="22" height="136" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="136" width="22" height="276" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="412" width="22" height="204" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <path d="M228 172 L240 172 L240 244 L256 244" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M346 244 L358 244 L358 172 L374 172" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M464 172 L492 172" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M582 172 L594 172 L594 314 L610 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M700 314 L728 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M346 582 L358 582 L358 514 L374 514" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M464 514 L476 514 L476 446 L492 446" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M582 446 L594 446 L594 378 L610 378" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M818 314 L830 314 L830 102 L846 102" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M936 102 L948 102 L948 34 L964 34" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M126 172 L138 172" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M242 582 L256 582" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M1054 34 L1063 34" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M700 378 L717 378" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <text x="31" y="39" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経営</text>
  <text x="31" y="107" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経営企画</text>
  <text x="31" y="177" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="31" y="249" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="31" y="351" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="31" y="451" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">給与管理</text>
  <text x="31" y="519" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">労務管理</text>
  <text x="31" y="587" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人事</text>
  <text x="11" y="65" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">経</text>
  <text x="11" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">営</text>
  <text x="11" y="248.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">モ</text>
  <text x="11" y="263.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ノ</text>
  <text x="11" y="278.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">と</text>
  <text x="11" y="293.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">カ</text>
  <text x="11" y="308.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ネ</text>
  <text x="11" y="511" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ヒ</text>
  <text x="11" y="526" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ト</text>
  <rect x="138" y="148" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="183" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">見積・受注</text>
  <rect x="256" y="220" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="301" y="239.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製造指示・</text>
  <text x="301" y="257.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫引当</text>
  <rect x="374" y="148" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="419" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出荷</text>
  <rect x="492" y="148" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="537" y="167.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">請求・</text>
  <text x="537" y="185.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入金消込</text>
  <rect x="610" y="290" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳計上</text>
  <rect x="728" y="290" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="773" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">月次締め</text>
  <rect x="846" y="78" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="891" y="97.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">経営レポート</text>
  <text x="891" y="115.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">作成</text>
  <rect x="964" y="10" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1009" y="38.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意思決定</text>
  <rect x="256" y="558" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="301" y="586.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入社・異動</text>
  <rect x="374" y="490" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="419" y="518.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠</text>
  <rect x="492" y="422" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="537" y="450.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与計算</text>
  <rect x="610" y="354" width="90" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="373.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳計上</text>
  <text x="655" y="391.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（人件費）</text>
  <circle cx="240" cy="208" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="240" y="212.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">1</text>
  <circle cx="358" cy="208" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="358" y="212.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">2</text>
  <circle cx="477" cy="156" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="477" y="160.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">3</text>
  <circle cx="594" cy="243" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="594" y="247.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">4</text>
  <circle cx="713" cy="298" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="713" y="302.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">5</text>
  <circle cx="358" cy="548" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="358" y="552.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">6</text>
  <circle cx="476" cy="480" r="11" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2.6"/>
  <text x="476" y="484.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">7</text>
  <circle cx="594" cy="412" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="594" y="416.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">8</text>
  <circle cx="830" cy="208" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="830" y="212.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">9</text>
  <circle cx="948" cy="68" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="948" y="72.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10</text>
  <circle cx="118" cy="172" r="8" fill="var(--text)"/>
  <circle cx="234" cy="582" r="8" fill="var(--text)"/>
  <circle cx="1072" cy="34" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1072" cy="34" r="5" fill="var(--text)"/>
  <circle cx="726" cy="378" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="726" cy="378" r="5" fill="var(--text)"/>
  <text x="10" y="642" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="638" r="8" fill="var(--text)"/>
  <text x="74" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="137.0" cy="638" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="137.0" cy="638" r="5" fill="var(--text)"/>
  <text x="152" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <text x="214" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">番号は §4.1 の表の番号。輪の色は人手の型</text>
  <circle cx="59" cy="662" r="8" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="74" y="666" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">二重入力（1・3・4・8）</text>
  <circle cx="244.84" cy="662" r="8" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="259.84" y="666" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">突合・確認（2・5）</text>
  <circle cx="404.76" cy="662" r="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="419.76" y="666" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">集計・待ち（9・10）</text>
  <circle cx="571.64" cy="662" r="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="586.64" y="666" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">マスタ個別保守（6）</text>
  <circle cx="736.5999999999999" cy="662" r="8" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2.6"/>
  <text x="751.6" y="666" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未確認（7）</text>
</svg>

<!-- /diagram:y-05 -->

> **「いま」の欄は想定。** モジュール間の連携は未実装（D-08: 各モジュールの完成度）なので、受け渡しは人が行っていると推論した。顧客が販売・生産・会計を何で運用しているかは未確認（Q-15）で、他社の統合 ERP を使っていれば二重入力は元から無い可能性がある。

### 4.1 10 箇所の内訳

| # | どこからどこへ | 型 | いま（想定） | GrowthNow での扱い | 消すのに要る決定 |
|---|---|---|---|---|---|
| 1 | 受注 → 製造指示 | 二重入力 | 受注内容を生産側へ打ち直す | 受注確定イベントで製造指示へ自動連携 | 連携の方式（Q-33 / Q-34） |
| 2 | 製造・在庫 → 出荷 | 突合・確認 | 在庫と製造の進みを電話・Excel で確認する | 在庫を共通基盤に 1 つ持ち、販売からも直接見る | 連携層 + Q-40（MDM にどこまで上げるか） |
| 3 | 出荷 → 請求 | 二重入力 | 出荷実績を請求へ転記する。分納は手で按分する | 出荷明細の ID で請求へ連結 | 連携の方式（Q-33 / Q-34） |
| 4 | 請求・入金 → 仕訳 | 二重入力 | 売上・入金を会計へ CSV で取り込むか、手で入力する | 仕訳ゲートウェイが自動起票 | 連携層 + Q-39（会計の群） |
| 5 | 仕訳 → 月次締め | 突合・確認 | 販売と会計の数字を月末に突き合わせる | 仕訳から元伝票まで ID で辿れる | 連携層 + Q-39 |
| 6 | 入社・異動 → 各システム | マスタ個別保守 | 社員・所属をシステムごとに登録する | 組織・従業員マスタをハブが配信 | 連携層 + Q-37（既存アプリの組み込み方） |
| 7 | 勤怠 → 給与 | **未確認** | HCM の中の受け渡し。連携の実装状況が未確認 | — | HCM の中の連携が実装済みかを確認していない |
| 8 | 給与 → 仕訳 | 二重入力 | 給与結果を部門別に集計して会計へ入力する | 人件費の仕訳を自動起票。**最初の連携候補** | 連携層 + Q-39 |
| 9 | 月次締め → 経営レポート | 集計・待ち | 各システムから抽出し、Excel で集計する | データが 1 箇所に揃い、組み込みの分析で出す | Q-32（分析基盤） |
| 10 | 経営レポート → 意思決定 | 集計・待ち | 指標の定義が人で違い、数字の説明に時間がかかる | 指標の定義を製品が持つ（水準は Q-06 で未決） | Q-06（指標定義を誰が持つか） |

| 型 | 中身 | 当たる箇所 |
|---|---|---|
| 二重入力 | 同じ内容を別のシステムへ打ち直す | 1・3・4・8 |
| 突合・確認 | システムの間で数字や状況を合わせる | 2・5 |
| 集計・待ち | 集めて揃えるまで見えない | 9・10 |
| マスタ個別保守 | 同じマスタを複数の箇所で持つ | 6 |
| 未確認 | 現状を確認できていない | 7 |

支える構造（非同期イベント・伝票の連結・仕訳は 1 経路のみ・共通マスタの正本はハブ）は[システム構成](02-system.md) §1・§2、最初の連携候補は[アーキテクチャ全体像](00-overview.md) §2.1。

### 4.2 消すのに要る決定で分けると

| 区分 | 箇所 | 数 | 消すのに要る決定 |
|---|---|---|---|
| 連携層だけで消せる | 1 / 3 | **2** | 連携の方式（Q-33: 配信方式 / Q-34: イベント配信基盤） |
| 業務側の未決も要る | 2 / 4 / 5 / 6 / 8 | **5** | 連携層 + Q-37 / Q-39 / Q-40 |
| 分析側の未決が要る | 9 / 10 | 2 | Q-32（DWH）/ Q-06（指標定義） |
| 現状が未確認 | 7 | 1 | — |

**10 箇所のうち 7 箇所が連携層を前提にしている**（箇所の数で、削減量の割合ではない）。連携層を後回しにすると売り文句の中身が出ない。

### 4.3 減らないもの、増えるもの

**減る話だけを並べると見積もりを誤る。**

| | 中身 | 理由 |
|---|---|---|
| **増える** | マスタの申請・承認 | 所有権をハブへ寄せると、各部門が自由に登録できなくなる |
| **増える** | 移行時の名寄せ・コード対応づけ | 別々だった取引先・品目を 1 つにする。**1 回きりだが重い** |
| 減らない | 業務上の判断（与信・値引き・例外処理）、締めてよいかの確認 | 連携で消えるのは転記と突合であって、判断ではない |
| 提供側で減る | 個社カスタムの保守 | 拡張を本体の外に置けた場合（Q-01）。**いまの保守量は確認していない** |

---

## 5. 売上の計算 — 目標 120 億への道筋

<!-- diagram:y-01 -->

<svg viewBox="0 0 920 432" role="img" aria-label="目標 120 億への道筋。現状はブループリント記載で 6 億、18 万ライセンス × 400 円 × 12 か月の計算では 8.64 億。月額 8,000 円で既存 18 万ライセンスの 30% が移行すると 51.8 億、50% で 86.4 億、69%（12.5 万ライセンス）で 120 億、全数で 172.8 億。ライセンス収入のみで、新規獲得や初期移行費用は含まない。" style="width:100%;height:auto;min-width:min(100%,754px);max-width:920px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="26" font-size="15" font-weight="700" fill="var(--text)">既存 18 万ライセンスの何割が移れば、年 120 億か</text>
  <text x="20" y="45" font-size="10.5" fill="var(--muted)">ライセンス数 × 月額 × 12 か月。ライセンス収入だけを数えている</text>
  <line x1="682" y1="66" x2="682" y2="334" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="682" y="60" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ef4444">目標 120 億</text>
  <text x="20" y="94" font-size="11.5" fill="var(--text)" font-weight="400">現状（ブループリントの記載）</text>
  <rect x="352" y="78" width="16.5" height="24" rx="5" fill="color-mix(in srgb,var(--muted) 40%,transparent)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="376.5" y="95" font-size="12.5" font-weight="700" fill="var(--text)">6 億</text>
  <text x="20" y="138" font-size="11.5" fill="var(--text)" font-weight="400">現状（18 万 Lic × @400 円 × 12 か月）</text>
  <rect x="352" y="122" width="23.8" height="24" rx="5" fill="color-mix(in srgb,var(--muted) 40%,transparent)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="383.8" y="139" font-size="12.5" font-weight="700" fill="var(--text)">8.64 億</text>
  <text x="449.8" y="139" font-size="10.5" fill="var(--warn)" font-weight="700">記載と 1.44 倍ずれる（Q-15）</text>
  <text x="20" y="182" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で 30% が移行（5.4 万 Lic）</text>
  <rect x="352" y="166" width="142.6" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="502.6" y="183" font-size="12.5" font-weight="700" fill="var(--text)">51.8 億</text>
  <text x="20" y="226" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で 50% が移行（9 万 Lic）</text>
  <rect x="352" y="210" width="237.6" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="597.6" y="227" font-size="12.5" font-weight="700" fill="var(--text)">86.4 億</text>
  <text x="20" y="270" font-size="11.5" fill="var(--text)" font-weight="700">@8,000 円で 69% が移行（12.5 万 Lic）</text>
  <rect x="352" y="254" width="330.0" height="24" rx="5" fill="color-mix(in srgb,var(--ok) 55%,transparent)" stroke="var(--ok)" stroke-width="1.4"/>
  <text x="690.0" y="271" font-size="12.5" font-weight="700" fill="var(--text)">120 億</text>
  <text x="747.0" y="271" font-size="10.5" fill="var(--ok)" font-weight="700">ここで目標に届く</text>
  <text x="20" y="314" font-size="11.5" fill="var(--text)" font-weight="400">@8,000 円で全数が移行（18 万 Lic）</text>
  <rect x="352" y="298" width="475.2" height="24" rx="5" fill="color-mix(in srgb,var(--accent2) 55%,transparent)" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="835.2" y="315" font-size="12.5" font-weight="700" fill="var(--text)">172.8 億</text>
  <rect x="20" y="350" width="880" height="58" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="373" font-size="10.5" fill="var(--text)">含めていないもの: 新規顧客の獲得 ／ 初期移行費用 ／ 受託追加開発 ／ AX コンサルフィー</text>
  <text x="36" y="393" font-size="10.5" fill="var(--text)">確認できていないこと: 120 億が年額か 5 年累計か ／ 18 万 Lic が何を数えた数字か（Q-15）</text>
</svg>

<!-- /diagram:y-01 -->

**ブループリントの「6 億 × 20 倍 = 120 億」は、土台の 6 億をどう読むかで意味が変わる。**

| 読み方 | 現状 | @8,000 円で 120 億に届く条件 |
|---|---|---|
| ブループリントの記載どおり | 6 億 | **全数が移行**（6 億 × 20） |
| ライセンス数 × 単価で計算 | 8.64 億 | **69% が移行**（12.5 万 Lic）。全数なら 172.8 億 |

- **どちらの読み方でも、要るのは 12.5 万ライセンス**（120 億 ÷ @8,000 円 ÷ 12 か月）。違うのは、それが全数か 18 万の 69% かだけ。どちらかは Q-15（現状サービスの正体）が決まるまで分からない
- **この計算はライセンスフィーだけ。** 入口の事業の売上と、初期移行費用・受託追加開発は入っていない。ブループリントの 120 億がこれらを含むかは未確認

---

## 6. @8,000 円は見合うか — 1 社あたりで見る

Q-14（@8,000 円を正当化する価値）に答えるための枠組み。**数字はブループリントの平均値を割っただけ**で、実在の顧客のものではない。

### 6.1 負担の増え方

| | 計算 | 年額 |
|---|---|---|
| 平均ライセンス数 | 18 万 Lic ÷ 830 社 | **217 Lic / 社** |
| 現状 | 217 × @400 円 × 12 か月 | 約 104 万円 |
| GrowthNow | 217 × @8,000 円 × 12 か月 | 約 2,083 万円 |
| **差額** | | **約 1,979 万円** |

**自社のライセンス料だけの差**で、置き換わる他製品の費用は引いていない（顧客がいま何を使っているか分からないため）。ブループリントは比較対象に D365 BC（@20,000 円/月）と SAS 導入（初期 7,000 万円 / ランニング 1,000 万円）を挙げている。

### 6.2 何が見合えばよいか

差額はライセンスあたり月 7,600 円。業務の削減だけで埋めるなら次の水準になる。

| 見方 | 仮定 | 必要な削減 |
|---|---|---|
| 1 ライセンスあたり | 人件費 時給 3,000 円 | **月 2.5 時間** |
| 1 社あたり（217 Lic） | 人件費 年 600 万円 / 人 | **3.3 人分** |
| 割合 | 同上 | **全員の人件費の約 1.5%** |

時給と年収は仮定（時給 2,500 円なら月 3.0 時間、4,000 円なら月 1.9 時間）。見るべきは **「全従業員の 1〜2% の工数」という桁**。攻め（§3.2）の利益の改善で埋めるなら、売上の約 1.0%。

### 6.3 ここで前提が割れる

上の計算は **「ライセンス＝全従業員」** と置いている（1 社 217 ライセンスが、打刻や給与明細の閲覧のように全員に配るものを数えているように見えるため）。

| 課金の単位 | 何が起きるか |
|---|---|
| **全従業員** | 打刻しかしない人にも @8,000 円がかかる。§4 の削減は一部の人の作業なので、3.3 人分を少人数で出す必要がある |
| **業務を行う利用者だけ** | ライセンス数が大きく減り、**§5 の 120 億の計算が成り立たなくなる** |
| モジュール別 | HCM は全員・低単価、ERP は利用者・高単価。計算は作り直し |

- **素案は「モジュール別」**。全従業員一律では打刻だけの人の分を削減で埋められず、利用者だけでは §5 が崩れるため（根拠は上の表の消去法だけ）
- D365 BC の公式価格は業務を行う利用者ごとのプラン別（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.2）。ブループリントの @20,000 円が何を指すかは未確認（確認事項一覧の AR-01-14・LB-06-2）で、数え方が揃わないと「@20,000 円より安い」という比較自体が成立しない
- → **Q-41**（課金の単位）。Q-15（現状サービスの正体）と組で決まる

### 6.4 削減を金額に直すために要るもの

§4 の 10 箇所を金額にするには次の 3 つが要る。**いずれも手元にない。**

| # | 要るもの | 取り方 |
|---|---|---|
| 1 | 箇所ごとの**月あたり件数**（受注・出荷・仕訳など） | 既存アプリのデータから数える（Q-35: 既存 DB の 6 項目と同じ接続で取れる） |
| 2 | 箇所ごとの **1 件あたり作業時間** | 既存顧客 2〜3 社への聞き取り |
| 3 | その作業をしている**人数** | 同上 |

---

## 7. 企画フェーズの成果物へ渡すもの

本書の整理を、成果物一覧の企画（A 群）へ渡す。成果物一覧の材料の列に本書を挙げているのは A-2・A-4・A-5・A-9 で、ほかの行は参考。

| 成果物 | 本書から渡すもの | まだ要る入力 | 関わる未決 |
|---|---|---|---|
| A-1 事業背景・目的 | （参考）§1 事業の全体像 | ブループリントの意図 | — |
| A-2 ターゲット市場・顧客像 | §2 最終的なターゲット（図 Y-08）、§2.5 DX レベルの判定 | §2.4 の社数、顧客ごとの DX レベル | N36・N40。前提は D-16 |
| A-3 競合比較表 | （参考）§3 訴求点と競合に対して言える条件 | 国産クラウド ERP の価格と機能 | — |
| A-4 価格・収益モデルと根拠 | §1.1 収益の取り方、§6 @8,000 円の見合い | 課金単位、入口の事業の単価 | Q-14・Q-41 |
| A-5 目標と達成シナリオ | §1.2 道筋、§5 売上の計算 | 入口の事業の件数と移る割合、120 億が年額か累計か | Q-15。前提は D-16 |
| A-7 プロダクトロードマップ | （参考）§1.2 勤怠・経費・明細から広げる順 | 最初に出す範囲（MVP） | Q-39 |
| A-8 ブランディング素案 | （参考）§3 訴求点（守りと攻め） | 名前・トーン、訴求点の顧客への確認 | — |
| A-9 マーケティング素案 | §2 誰に・§3 何を、§2.5.3 ヒアリングで聞く設問（ヒアリングシートの素案） | 届け方、道筋の各段の数字 | N40 |

A-6（開発費・要員・期間の概算）は本書の範囲外。

---

## 8. ビジネスからアーキテクチャへの要求

| ビジネス上の狙い | 必要な構造 | 書いてある場所 | 状態 |
|---|---|---|---|
| 二重入力をなくす | イベント連携と仕訳ゲートウェイ | [システム構成](02-system.md) §2 | 方式案あり・未実装（Q-33 / Q-34 / Q-39） |
| 突合をなくす | 共通 ID と、明細どうしの連結 | [システム構成](02-system.md) §1・§2 | 方式案あり（Q-39 / Q-40） |
| マスタを 1 つにする | ハブが正本を持つ | [システム構成](02-system.md) §1・§5 | Q-37 未決 |
| 月次を待たずに見える | 分析基盤 | [システム構成](02-system.md) §3 | **Q-32 未決** |
| 受注・製品ごとの人件費込みの利益（攻め A1） | 勤怠の作業時間を受注・製造指図に結ぶ ID と、原価の計算 | — | **文書なし**。打刻の粒度は未確認、原価計算の方式は未決 |
| 説明の手間をなくす | 指標定義を製品に載せる | — | **Q-06 未決。文書なし** |
| 既存 830 社と AX マイグレーションの顧客を移す | 移行機能・取込 IF・名寄せ | — | **文書なし**。既存顧客を移すことは D-16 で決定、移行機能の範囲は未決 |
| @8,000 円で利益を出す | 運用対象を増やさない構成 | [システム構成](02-system.md) §3 / [インフラ構成](03-infrastructure.md) | **未試算** |
| 個社対応を本体に入れない | 拡張機構を本体の外に置く | [システム構成](02-system.md) §6 | Q-01 未決 |

**「文書なし」の 3 行（原価・指標定義・移行）は、売上と削減の両方に直結するのに、設計がまだ無い。**

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)
- [未決事項台帳](../open-questions.md)
- [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)
