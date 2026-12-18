#!/usr/bin/env python3
"""ERP 文書を直したとき、ほかに見直すべき箇所を一覧にする（L2 のレビュアーに渡す）。

  1. 節の参照: 変えた節（とその上下の節）を「文書 §N.N」で指している箇所
  2. 同じ ID: 変えた行に出てくる ID（Q-NN・D-NN・N-NN・L-NN・X-NN・K-NN・図 X-NN・確認事項の AR-06-37 等）が、
     ほかに出てくる箇所
  3. 文書へのリンク: 節を指さずに、変えた文書そのものを指している箇所の数（多いので件数だけ）

機械が言えるのは「ここを見よ」までで、矛盾しているかは L2 が読んで判断する（check-consistency.py は
番号・件数・状態のように機械で決められるずれだけを止める）。

2026-12-18 オーナー指示: 1 つの文書を更新したら、横断的に記載の矛盾が発生しないかを確認する仕組みが欲しい。

使い方: python3 tools/erp/impact.py [BASE]      BASE を省くと origin/main との分岐点。作業ツリーの変更も含む
        python3 tools/erp/impact.py --files a.md b.md   変えたファイルを直接渡す（節は全体とみなす）
出力: Markdown（標準出力）。--max N で ID ごとの表示件数の上限（既定 12）
"""
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cc", HERE / "check-consistency.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
ROOT = cc.ROOT

ID_RES = [
    re.compile(r"(?<![A-Za-z0-9-])((?:Q|D|L|X)-\d{2})(?!\d)"),
    re.compile(r"(?<![A-Za-z0-9-])(N\d{1,2}|K\d{1,2})(?![\d.A-Za-z])"),
    re.compile(r"図 ?([A-Z]-\d{2})(?!\d)"),
    re.compile(r"(?<![A-Z0-9-])([A-Z]{2}-\d{2}-\d+)(?![\d-])"),
]


git = cc.git
changed = cc.changed
section_of = cc.section_of


def related(a, b):
    """節 a と b が同じか、親子か（§2 と §2.5.4）。"""
    return a == b or a.startswith(b + ".") or b.startswith(a + ".")


def main():
    args = sys.argv[1:]
    cap = None
    if "--max" in args:
        i = args.index("--max"); cap = int(args[i + 1]); del args[i:i + 2]
    docs = cc.load_docs()
    if args and args[0] == "--files":
        ch = {}
        for f in args[1:]:
            p = (ROOT / f).resolve()
            if p not in docs:
                sys.exit(f"impact: {f} は ERP 文書として読み込めない（パスを確認。docs/erp の .md、改版履歴は対象外）")
            ch[p] = ([t for _, t in docs[p].lines], None)
    else:
        base = args[0] if args else git("merge-base", "origin/main", "HEAD").strip()
        ch = changed(base)
    ch = {p: v for p, v in ch.items() if p in docs}
    # 図だけが変わり、節の外（冒頭の立ち位置の図など）の文書は外す
    ch = {p: v for p, v in ch.items()
          if v[1] is None or v[0] or any(section_of(docs[p], n) for n in v[1])}
    if not ch:
        print("変更された ERP 文書はありません。")
        return

    secs = {}
    for p, (_, lines) in ch.items():
        if lines is None:
            secs[p] = None
        else:
            secs[p] = {s for s in (section_of(docs[p], n) for n in lines) if s}
    ids = set()
    for p, (texts, _) in ch.items():
        for t in texts:
            for r in ID_RES:
                ids.update(m.group(1) for m in r.finditer(re.sub(r"<[^>]+>", " ", t)))

    refs = []
    cc.check_sections(docs, cc.build_aliases(docs), cc.Findings(), refs)

    print("# 影響範囲 — 直した文書と組で見直す箇所\n")
    print("| 直した文書 | 変えた節 |\n|---|---|")
    for p in ch:
        print(f"| {cc.rel(p)} | {'全体' if secs[p] is None else '・'.join('§' + s for s in sorted(secs[p], key=lambda x: [int(y) for y in x.split('.')])) or '（節の外）'} |")

    print("\n## 1. 変えた節を指している箇所\n")
    n1 = 0
    for p in ch:
        hits = [(d, ln, sec) for d, ln, t, sec in refs
                if t.path.resolve() == p and not (d.path.resolve() == p and ch[p][1] and ln in ch[p][1])
                and (secs[p] is None or any(related(sec, s) for s in secs[p]))]
        if not hits:
            continue
        print(f"### {cc.rel(p)}\n")
        # 同じ行が複数の節を指すときは 1 行にまとめる
        by_line = {}
        for d, ln, sec in hits:
            by_line.setdefault((cc.rel(d.path), ln, d), set()).add(sec)
        for (path, ln, d), ss in sorted(by_line.items(), key=lambda x: (x[0][0], x[0][1])):
            text = re.sub(r"<[^>]+>", " ", d.raw[ln - 1]).strip()
            print(f"- `{path}:{ln}` {'・'.join('§' + x for x in sorted(ss))} — {text[:90]}")
            n1 += 1
        print()
    if n1 == 0:
        print("（無し）\n")

    # 変えた ID が多いとき（大きな書き換え）は、ID ごとの表示を先頭の数件に絞る（L2 が読み切れる量にする）
    if cap is None:
        cap = 12 if len(ids) <= 10 else 3
    print("## 2. 変えた行に出てくる ID が、ほかに出てくる箇所\n")
    print(f"ID {len(ids)} 個。ID ごとに先頭 {cap} 件まで出す（--max で変えられる）。変えた中身に関わる ID を選んで確かめる。\n")
    n2 = 0
    for i in sorted(ids):
        pat = re.compile(rf"(?<![A-Za-z0-9-]){re.escape(i)}(?![\d.A-Za-z-])")
        hits = []
        for d in docs.values():
            mine = ch.get(d.path.resolve(), (None, set()))[1] or set()
            for ln, t in d.lines:
                if ln in mine:
                    continue
                if pat.search(re.sub(r"<[^>]+>", " ", t)):
                    hits.append((d, ln, t))
        if not hits:
            continue
        print(f"### {i}（{len(hits)} 箇所）\n")
        for d, ln, t in hits[:cap]:
            print(f"- `{cc.rel(d.path)}:{ln}` — {re.sub(r'<[^>]+>', ' ', t).strip()[:110]}")
        if len(hits) > cap:
            print(f"- …ほか {len(hits) - cap} 箇所（`grep -rn '{i}' docs/erp`）")
        print()
        n2 += len(hits)
    if n2 == 0:
        print("（無し）\n")

    print("## 3. 直した文書へのリンク（節を指さないもの。件数）\n")
    for p in ch:
        n = 0
        for d in docs.values():
            for _, t in d.lines:
                for m in cc.LINK_RE.finditer(t):
                    if (d.path.parent / m.group(2)).resolve() == p:
                        n += 1
        print(f"- {cc.rel(p)}: {n} 箇所")


if __name__ == "__main__":
    main()
