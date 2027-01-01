#!/usr/bin/env python3
"""ERP 文書の横断の整合を検査する（L0 から呼ぶ）。1 つの文書を直したとき、
ほかの文書に残った古い参照・古い数字・古い状態を機械で止めるためのもの。

  M  節の参照: 「文書名 §N.N」「[文書](x.md) §N.N」「§N.N」（自文書）が、実在する見出しを指すか
  Q  引用の照合: 「§N.N の「…」」の引用が、その節の本文に実際にあるか（節が移ったのに参照が古い、を拾う）
  R  確認事項の参照: 「AR-06-37」等が確認事項一覧の該当文書の節に実在するか
  N  ID の実在: Q-NN・D-NN・N-NN（未決事項台帳）、L-NN・X-NN（システムインプリメント設計）、
     K-NN（AI 駆動開発の将来像 §3.1）、「図 A-NN」（図の棚卸し）
  T  台帳の節の主張: 未決事項台帳 §4 と §5.1 の行が「この ID は文書 X の §a・§b に効く」と書いた節に、
     その ID が出てくるか（警告。節が ID を書かずに論じている場合があるため。L2 の確認の手がかりにする）
  S  状態の一致: 本文の「L-NN … 🔶」等の状態記号が、システムインプリメント設計の正本の表と同じか
  F  決まった事実: tools/erp/facts.yaml の正本（件数は台帳・図の棚卸しから計算）と違う書き方が無いか

対象: docs/erp/**/*.md（改版履歴は過去の記録なので除く）。コードフェンス・インラインコードは読まない。
図のブロックの中の文字（SVG の text）は読む（図の中の参照も古くなるため）。

2026-12-18 オーナー指示: 1 つの文書を更新したら、横断的に記載の矛盾が出ていないかを確認する仕組みが欲しい。
実例: ビジネスアーキテクチャを簡潔にした際、§2.5.4 の内容が §2.5.2 に移ったのに確認事項一覧の参照が古いまま、
台帳の N40 の参照に消えた §0 が残ったまま、の 2 件を L2 が見つけた（機械では止まらなかった）。

使い方: python3 tools/erp/check-consistency.py [--base BASE | --no-base] [--warn-only] [--quiet]
  終了コード: 致命（M R N S F）が 1 件以上で 1。Q と T は警告だが、今回の変更（BASE との差分。既定は
  origin/main との分岐点、作業ツリーを含む）が関わるもの（警告の行を変えた、または参照先の節を変えた）は致命に上げる
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERP = ROOT / "docs" / "erp"
FACTS = Path(__file__).resolve().parent / "facts.yaml"
SKIP_FILES = {"revision-history.md"}

SEC_RE = re.compile(r"§(\d+(?:\.\d+)*)")
HEAD_RE = re.compile(r"^(#{2,4})\s+(?:\*\*)?(\d+(?:\.\d+)*)\.?\s")  # H1 の「01 — …」は節ではない
LINK_RE = re.compile(r"\[([^\]\n]+)\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")
DOCID_RE = re.compile(r"^\|\s*文書 ID\s*\|\s*\**([A-Z]{2}-\d{2})\**")


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[*`\s　]", "", s)
    return s


# ─── 文書を読む ─────────────────────────────────────────────
class Doc:
    def __init__(self, path: Path):
        self.path = path
        self.raw = path.read_text(encoding="utf-8").splitlines()
        self.lines = []          # (lineno, text) 検査に使う行（フェンス・インラインコード除去）
        self.sections = {}       # "2.5.4" -> 本文（正規化前）
        self.doc_id = None
        self.title = ""
        fence = False
        generated = False
        cur = None
        for i, line in enumerate(self.raw, 1):
            if line.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            # 機械が書き出す索引（build-ledger-index.py が --check で別に検査する）は読まない
            if line.startswith("<!-- ledger:index -->"):
                generated = True
            if line.startswith("<!-- /ledger:index -->"):
                generated = False
                continue
            if generated:
                continue
            m = DOCID_RE.match(line)
            if m and not self.doc_id:
                self.doc_id = m.group(1)
            if line.startswith("# ") and not self.title:
                self.title = line[2:].strip()
            h = HEAD_RE.match(line)
            if h:
                cur = h.group(2)
                self.sections.setdefault(cur, "")
                # 上位の節にも本文を積む（§2 の参照が §2.1 の中身を指す場合がある）
            elif re.match(r"^#{1,2}\s", line) and not h:
                cur = None
            text = re.sub(r"`[^`]*`", "", line)
            self.lines.append((i, text))
            if cur:
                parts = cur.split(".")
                for k in range(1, len(parts) + 1):
                    key = ".".join(parts[:k])
                    if key in self.sections:
                        self.sections[key] += text + "\n"

    def has_section(self, sec: str) -> bool:
        return sec in self.sections


def load_docs():
    docs = {}
    for p in sorted(ERP.rglob("*.md")):
        if p.name in SKIP_FILES:
            continue
        docs[p.resolve()] = Doc(p)
    return docs


# ─── 文書名（別名）→ 文書 ─────────────────────────────────────
GENERIC = {"原本", "ここ", "こちら", "本書", "同書", "一覧", "台帳", "図", "表", "詳細", "原文"}


def usable_alias(a: str) -> bool:
    """本文の中で文書名として拾ってよい別名か。番号だけ（「30」）・英字だけ（「GitHub」）は一般語と区別できない。"""
    a = a.strip()
    if len(a) < 4 or a in GENERIC or "§" in a:
        return False
    if re.fullmatch(r"[\x00-\x7f]+", a):
        return False
    if re.fullmatch(r"[\d\s.]+", a):
        return False
    return True


def build_aliases(docs):
    """リンクの表示文字と H1 から、文書名 → 文書 の対応を作る。同じ名前が複数の文書を指すときは 8 割以上の多数に寄せる。"""
    cand = {}
    def add(a, target):
        if usable_alias(a):
            c = cand.setdefault(a.strip(), {})
            c[target] = c.get(target, 0) + 1
    for d in docs.values():
        if d.title:
            add(d.title, d.path.resolve())
            for part in re.split(r"\s+—\s+", d.title):
                add(part, d.path.resolve())
        for _, text in d.lines:
            for m in LINK_RE.finditer(text):
                label, href = m.group(1), m.group(2)
                if "#" in m.group(0).split("](", 1)[1]:
                    continue  # 節へのリンクの表示文字は節の名前
                target = (d.path.parent / href).resolve()
                if target in docs:
                    add(label, target)
    out = {}
    for a, c in cand.items():
        tgt, n = max(c.items(), key=lambda x: x[1])
        if n / sum(c.values()) >= 0.8:
            out[a] = tgt
    return out


# ─── 検査 ────────────────────────────────────────────────
class Findings:
    def __init__(self):
        self.items = []

    def add(self, kind, fatal, path, lineno, msg, target=None):
        """target: 参照先 (文書の path, 節)。今回の変更が参照先の節に及ぶ警告を致命に上げるのに使う。"""
        self.items.append([kind, fatal, rel(path), lineno, msg, target])


def verification_context(docs):
    """確認事項一覧の各行が、どの文書の節に属するか（"## AR-06 ..." → AR-06 の文書）。"""
    by_id = {d.doc_id: d for d in docs.values() if d.doc_id}
    vi = next((d for d in docs.values() if d.path.name == "verification-items.md"), None)
    ctx = {}
    items = {}
    if not vi:
        return ctx, items, by_id
    cur = None
    for i, text in vi.lines:
        m = re.match(r"^## ([A-Z]{2}-\d{2}) ", text)
        if m:
            cur = m.group(1)
            items.setdefault(cur, set())
            continue
        if text.startswith("## "):
            cur = None
        if cur:
            ctx[i] = by_id.get(cur)
            n = re.match(r"^(\d+)\.\s", text)
            if n:
                items[cur].add(int(n.group(1)))
    return ctx, items, by_id


def check_sections(docs, aliases, fd, refs=None):
    """refs にリストを渡すと、解決できた参照 (参照元の文書, 行, 参照先の文書, 節) を積む（impact.py が使う）。"""
    alias_list = sorted(aliases, key=len, reverse=True)
    alias_re = re.compile("|".join(re.escape(a) for a in alias_list)) if alias_list else None
    vctx, _, _ = verification_context(docs)
    for d in docs.values():
        is_vi = d.path.name == "verification-items.md"
        last_doc = None  # 「同書」が指す、直前に名前の出た文書（段落をまたいで持つ）
        for lineno, text in d.lines:
            if not text.strip() or text.startswith("#"):
                last_doc = None
            is_svg = text.lstrip().startswith("<")
            plain = re.sub(r"<[^>]+>", " ", text)
            default = vctx.get(lineno) if is_vi else d
            if default is None:
                default = d
            tokens = []
            for m in LINK_RE.finditer(plain):
                tgt = (d.path.parent / m.group(2)).resolve()
                tokens.append((m.start(), m.end(), "doc", docs.get(tgt)))  # docs/erp の外へのリンクは None（検査しない）
            if alias_re:
                taken = [(a, b) for a, b, _, _ in tokens]
                for m in alias_re.finditer(plain):
                    if any(a <= m.start() < b for a, b in taken):
                        continue
                    # 文書名は一般の言葉と重なる（「データモデル」）ので、直後に § が来るときだけ文書の名前とみなす
                    if not re.match(r"\s*(?:の\s*)?(?:（\s*)?§", plain[m.end():]):
                        continue
                    tokens.append((m.start(), m.end(), "doc", docs[aliases[m.group(0)]]))
            for m in re.finditer(r"本書|同ガイド|このガイド|この文書", plain):
                tokens.append((m.start(), m.end(), "doc", default))
            for m in re.finditer(r"同書|同 (?=§)", plain):
                tokens.append((m.start(), m.end(), "same", None))
            # docs/erp の外の文書・複数の文書を指す言い方（「ブループリント原本の §5.5」「各トピックの §5」）
            for m in re.finditer(r"原本の?|各トピックの|各文書の|ガイダンスの?", plain):
                tokens.append((m.start(), m.end(), "doc", None))
            for m in re.finditer(r"[。|]", plain):
                tokens.append((m.start(), m.end(), "break", None))
            for m in re.finditer(r"旧 ?§", plain):
                tokens.append((m.start(), m.end(), "old", None))
            # 外部のリンクの表示文字の中の § は外部の節（「[プログラム計画 §3.1](../../...)」）
            ext = [(m.start(), m.end()) for m in LINK_RE.finditer(plain) if (d.path.parent / m.group(2)).resolve() not in docs]
            ext += [(m.start(), m.end()) for m in re.finditer(r"\[[^\]]*\]\((?!\S*\.md)[^)]*\)", plain)]
            for m in SEC_RE.finditer(plain):
                if any(a <= m.start() < b for a, b in ext):
                    continue
                tokens.append((m.start(), m.end(), "sec", m.group(1)))
            tokens.sort(key=lambda t: t[0])
            # 図（SVG）の中は、同じ行に文書名があるときだけ見る（離れた文字要素の対応が取れない）
            cur, cur_end, old = (None if is_svg else default), None, False
            for s, e, kind, val in tokens:
                if kind == "doc":
                    cur, cur_end, old = val, e, False
                    if val is not None and val is not default:
                        last_doc = val
                elif kind == "same":
                    cur, cur_end, old = last_doc, e, False
                elif kind == "break":
                    cur, cur_end, old = (None if is_svg else default), None, False
                elif kind == "old":
                    old = True
                elif kind == "sec":
                    if old or cur is None:
                        continue
                    sec = val
                    # 参照先に無い節で、自文書にはある、かつ参照先の名前から遠い → 自文書を指すとみなす
                    if cur.has_section(sec):
                        target = cur
                        cur_end = e  # 「§2・§3」と続く間は同じ文書
                    elif cur is not default and default.has_section(sec) and cur_end is not None and s - cur_end > 12:
                        target = default
                    else:
                        fd.add("M", True, d.path, lineno,
                               f"§{sec} は {rel(cur.path)} に無い（見出し番号を確認）: …{plain[max(0, s-40):e+10].strip()}…")
                        continue
                    if refs is not None:
                        refs.append((d, lineno, target, sec))
                    # Q: 「§X の「…」」の引用
                    q = re.match(r"\s*(?:の|にある|で)?\s*「([^」]{6,80})」", plain[e:e + 90])
                    if q:
                        quote = norm(q.group(1))
                        body = norm(target.sections.get(sec, ""))
                        if quote and quote not in body:
                            fd.add("Q", False, d.path, lineno,
                                   f"「{q.group(1)}」が {rel(target.path)} §{sec} の本文に無い（節が移ったか、言い換え）",
                                   (target.path.resolve(), sec))


def check_items(docs, fd):
    _, items, _ = verification_context(docs)
    for d in docs.values():
        for lineno, text in d.lines:
            for m in re.finditer(r"(?<![A-Z0-9-])([A-Z]{2}-\d{2})-(\d+)(?![\d-])", text):
                did, n = m.group(1), int(m.group(2))
                if did not in items:
                    fd.add("R", True, d.path, lineno, f"{did}-{n}: 確認事項一覧に「## {did} 」の節が無い")
                elif n not in items[did]:
                    fd.add("R", True, d.path, lineno, f"{did}-{n}: 確認事項一覧の {did} に {n} 番が無い（最大 {max(items[did]) if items[did] else 0}）")


def defined_ids(docs):
    ids = {"Q": set(), "D": set(), "N": set(), "L": set(), "X": set(), "K": set(), "FIG": set()}
    for d in docs.values():
        name = d.path.name
        for _, text in d.lines:
            if name == "open-questions.md":
                m = re.match(r"^\|\s*\**(Q-\d+|D-\d+|N\d+)\**[\s（|]", text)
                if m:
                    k = m.group(1)
                    ids["N" if k.startswith("N") else k[0]].add(k)
                for m in re.finditer(r"\b(D-\d+)（旧 (Q-\d+|N\d+)）", text):
                    ids["D"].add(m.group(1)); ids["N" if m.group(2)[0] == "N" else "Q"].add(m.group(2))
                for m in re.finditer(r"\b(N\d+) → (D-\d+)", text):
                    ids["N"].add(m.group(1))
            if name == "system-implementation-design.md":
                m = re.match(r"^\|\s*\**([LX]-\d+)\**\s*\|", text)
                if m:
                    ids[m.group(1)[0]].add(m.group(1))
            if name == "06-ai-driven-future.md":
                m = re.match(r"^\|\s*\**(K\d+)(?:（案）)?\**\s*\|", text)
                if m:
                    ids["K"].add(m.group(1))
            if name == "diagram-inventory.md":
                m = re.match(r"^\|\s*\**([A-Z]-\d{2})\**\s*\|", text)
                if m:
                    ids["FIG"].add(m.group(1))
    return ids


def check_ids(docs, fd):
    ids = defined_ids(docs)
    pats = [
        ("Q", re.compile(r"(?<![A-Za-z0-9-])(Q-\d{2})(?!\d)"), "未決事項台帳"),
        ("D", re.compile(r"(?<![A-Za-z0-9-])(D-\d{2})(?!\d)"), "未決事項台帳"),
        ("N", re.compile(r"(?<![A-Za-z0-9-])(N\d{1,2})(?![\d.A-Za-z])"), "未決事項台帳 §4"),
        ("L", re.compile(r"(?<![A-Za-z0-9-])(L-\d{2})(?!\d)"), "システムインプリメント設計"),
        ("X", re.compile(r"(?<![A-Za-z0-9-])(X-\d{2})(?!\d)"), "システムインプリメント設計"),
        ("K", re.compile(r"(?<![A-Za-z0-9-])(K\d{1,2})(?![\d.A-Za-z])"), "AI 駆動開発の将来像 §3.1"),
        ("FIG", re.compile(r"図 ?([A-Z]-\d{2})(?!\d)"), "図の棚卸し"),
    ]
    for d in docs.values():
        for lineno, text in d.lines:
            plain = re.sub(r"<[^>]+>", " ", text)
            for kind, pat, where in pats:
                if not ids[kind]:
                    continue
                for m in pat.finditer(plain):
                    v = m.group(1)
                    if re.search(r"旧 ?$", plain[max(0, m.start() - 3):m.start()]):
                        continue
                    if kind == "N" and re.search(r"N\d+\s*(件|社|人|行|個)", plain[m.start():m.end() + 3]):
                        continue
                    if v not in ids[kind]:
                        fd.add("N", True, d.path, lineno, f"{v} は {where} に定義が無い")


def check_ledger_claims(docs, aliases, fd):
    """台帳 §4（文書§ の列）と §5.1（文書 の列）の行: ID が、書いた節に本当に出てくるか。"""
    oq = next((d for d in docs.values() if d.path.name == "open-questions.md"), None)
    if not oq:
        return
    alias_list = sorted(aliases, key=len, reverse=True)
    alias_re = re.compile("|".join(re.escape(a) for a in alias_list))
    section = None
    for lineno, text in oq.lines:
        h = re.match(r"^#{2,3} (\d+(?:\.\d+)*)", text)
        if h:
            section = h.group(1)
            continue
        if section not in ("4", "5.1"):
            continue
        m = re.match(r"^\|\s*\**(N\d+|Q-\d+)\**\s*\|", text)
        if not m:
            continue
        nid = m.group(1)
        cells = [c.strip() for c in text.strip().strip("|").split("|")]
        cell = cells[3] if section == "4" and len(cells) > 3 else (cells[1] if len(cells) > 1 else "")
        # セルの中を「文書 → §…」に分ける
        toks = []
        for mm in LINK_RE.finditer(cell):
            tgt = (oq.path.parent / mm.group(2)).resolve()
            if tgt in docs:
                toks.append((mm.start(), mm.end(), docs[tgt]))
        taken = [(a, b) for a, b, _ in toks]
        for mm in alias_re.finditer(cell):
            if not any(a <= mm.start() < b for a, b in taken):
                toks.append((mm.start(), mm.end(), docs[aliases[mm.group(0)]]))
        toks.sort(key=lambda t: t[0])
        for k, (s, e, doc) in enumerate(toks):
            end = toks[k + 1][0] if k + 1 < len(toks) else len(cell)
            for sm in SEC_RE.finditer(cell[e:end]):
                sec = sm.group(1)
                body = doc.sections.get(sec)
                if body is None:
                    continue  # M が拾う
                body = re.sub(r"<[^>]+>", " ", body)
                if not re.search(rf"(?<![A-Za-z0-9-]){re.escape(nid)}(?![\d])", body):
                    fd.add("T", False, oq.path, lineno,
                           f"{nid} は {rel(doc.path)} §{sec} に出てこない（§{section} の行の参照を直す）",
                           (doc.path.resolve(), sec))


def check_status(docs, fd):
    sid = next((d for d in docs.values() if d.path.name == "system-implementation-design.md"), None)
    if not sid:
        return
    master = {}
    master_lines = set()
    for lineno, text in sid.lines:
        m = re.match(r"^\|\s*(L-\d+)\s*\|[^|]*\|\s*(✅|🔶|❌)", text)
        if m:
            master[m.group(1)] = m.group(2)
            master_lines.add(lineno)
    for d in docs.values():
        for lineno, text in d.lines:
            if d is sid and lineno in master_lines:
                continue
            for m in re.finditer(r"(L-\d{2})(?:（[^）]{0,20}）)?\s*(?:は|が|：|:)?\s*(✅|🔶|❌)", text):
                lid, st = m.group(1), m.group(2)
                if lid in master and master[lid] != st:
                    fd.add("S", True, d.path, lineno, f"{lid} の状態が {st}。正本（システムインプリメント設計）は {master[lid]}")


def computed_facts(docs):
    out = {}
    inv = next((d for d in docs.values() if d.path.name == "diagram-inventory.md"), None)
    if inv:
        txt = "\n".join(t for _, t in inv.lines)
        m = re.search(r"\|\s*\*\*合計\*\*\s*\|\s*\*\*(\d+)\*\*", txt)
        if m:
            out["diagram_total"] = m.group(1)
        m = re.search(r"実装済みは (\d+) 件", txt)
        if m:
            out["diagram_done"] = m.group(1)
    oq = next((d for d in docs.values() if d.path.name == "open-questions.md"), None)
    if oq:
        sec, n = None, 0
        for _, t in oq.lines:
            h = re.match(r"^## (\d+)\.", t)
            if h:
                sec = h.group(1)
            if sec == "4" and re.match(r"^\|\s*N\d+\s*\|", t) and "決定" not in t.split("|")[-2]:
                n += 1
        out["candidate_open"] = str(n)
    return out


def check_facts(docs, fd):
    try:
        import yaml
    except ImportError:
        fd.add("F", True, FACTS, 0, "PyYAML が無い")
        return
    if not FACTS.exists():
        print(f"  （{rel(FACTS)} が無いため、決まった事実の検査はしない）", file=sys.stderr)
        return
    spec = yaml.safe_load(FACTS.read_text(encoding="utf-8")) or {}
    for n, i in enumerate(spec.get("ignore", []) or [], 1):
        miss = [k for k in ("kind", "file", "contains", "reason") if not i.get(k)]
        if miss:
            fd.add("F", True, FACTS, 0, f"ignore の {n} 件目に {'・'.join(miss)} が無い（誤検知を外すときは理由を必ず書く）")
    comp = computed_facts(docs)
    for f in spec.get("facts", []):
        exp = str(f["expect"]) if "expect" in f else comp.get(f.get("computed", ""))
        if exp is None:
            fd.add("F", True, FACTS, 0, f"{f['name']}: 計算できない（{f.get('computed')}）")
            continue
        pat = re.compile(f["pattern"])
        excl = set(f.get("exclude", []))
        for d in docs.values():
            if d.path.name in excl:
                continue
            for lineno, text in d.lines:
                plain = re.sub(r"<[^>]+>", " ", text)
                for m in pat.finditer(plain):
                    if m.group(1) != exp:
                        fd.add("F", True, d.path, lineno, f"{f['name']}: 「{m.group(0)}」。正本は {exp}（{f.get('source', f.get('computed'))}）")
    for f in spec.get("forbidden", []):
        for d in docs.values():
            for lineno, text in d.lines:
                for hit in forbidden_hits(f, rel(d.path), text):
                    fd.add("F", True, d.path, lineno, f"{f['name']}: 「{hit}」— {f['why']}")


def forbidden_hits(f, path, text):
    """path の 1 行 text の中で、forbidden の 1 項目 f に当たる字。f に files があれば、その頁だけを見る。"""
    if f.get("files") and not str(path).endswith(tuple(f["files"])):
        return []
    return [m.group(0) for m in re.finditer(f["pattern"], re.sub(r"<[^>]+>", " ", text))]


# ─── 今回の変更（impact.py と共用）────────────────────────────
def git(*args):
    import subprocess
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def changed(base):
    """{path: (追加・削除された行の文字列のリスト, 新しい側で変わった行番号の集合)}。作業ツリーの変更も含む。"""
    out = {}
    diff = git("diff", "-U0", base, "--", "docs/erp")
    cur = None
    for line in diff.splitlines():
        if line.startswith("+++ "):
            p = line[4:]
            cur = None if p == "/dev/null" else (ROOT / p[2:]).resolve()
            if cur and cur.suffix == ".md":
                out.setdefault(cur, ([], set()))
            else:
                cur = None
        elif cur and line.startswith("@@"):
            m = re.search(r"\+(\d+)(?:,(\d+))?", line)
            start, n = int(m.group(1)), int(m.group(2) or 1)
            out[cur][1].update(range(start, start + max(n, 1)))
        elif cur and line[:1] in "+-" and not line.startswith(("+++", "---")):
            # 図（SVG）の行は ID を拾わない（立ち位置の図などが全文書で一斉に変わるため）
            if not line[1:].lstrip().startswith("<"):
                out[cur][0].append(line[1:])
    return out


def section_of(doc, lineno):
    sec = None
    for text in doc.raw[:lineno]:
        h = HEAD_RE.match(text)
        if h:
            sec = h.group(2)
        elif re.match(r"^#{1,2}\s", text):
            sec = None
    return sec


def default_base():
    try:
        return git("merge-base", "origin/main", "HEAD").strip()
    except Exception as e:
        print(f"  （origin/main との分岐点が取れないため、今回の変更による警告の格上げはしない。--base で指定できる: {e}）",
              file=sys.stderr)
        return None


def base_warning_keys(base):
    """BASE の時点の文書で同じ検査を走らせ、そのときからあった警告の (種類, 文書, 中身) を返す。
    文書だけを一時ディレクトリに取り出し、いまの検査器と facts.yaml をそこで動かす。"""
    import io, json, shutil, subprocess, tarfile, tempfile
    tmp = Path(tempfile.mkdtemp(prefix="erp-base-"))
    try:
        tar = subprocess.run(["git", "archive", base, "docs/erp"], cwd=ROOT, capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
            tf.extractall(tmp, filter="data")
        (tmp / "tools" / "erp").mkdir(parents=True)
        for f in ("check-consistency.py", "facts.yaml"):
            shutil.copy(Path(__file__).resolve().parent / f, tmp / "tools" / "erp" / f)
        r = subprocess.run([sys.executable, str(tmp / "tools" / "erp" / "check-consistency.py"), "--no-base", "--dump-keys"],
                           capture_output=True, text=True, env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"})
        if r.returncode != 0:
            raise RuntimeError(f"BASE 側の検査が落ちた: {(r.stderr.strip().splitlines() or ['（stderr なし）'])[-1]}")
        from collections import Counter
        return Counter(tuple(k) for k in json.loads(r.stdout))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def ignored(kind, path, msg):
    """facts.yaml の ignore に書いた既知の誤検知（理由つき）。警告としては出し続け、致命には上げない。"""
    try:
        import yaml
        spec = yaml.safe_load(FACTS.read_text(encoding="utf-8")) or {}
    except Exception:
        return False
    return any(i.get("kind") == kind and i.get("file") == path and i.get("contains") and i["contains"] in msg
               for i in spec.get("ignore", []) or [])


def promote(fd, docs, base, explicit=False):
    """警告（Q・T）のうち、今回の変更で新しく出たもの（BASE の時点には無かった）で、かつ今回の変更が関わるもの
    （警告の行そのもの、または参照先の節を変えた）を致命に上げる。
    前からあった警告では止めない（触った節に古いずれがあるだけで、無関係な PR を止めないため）。"""
    try:
        ch = changed(base)
        old = base_warning_keys(base)
    except Exception as e:
        if explicit:
            sys.exit(f"check-consistency: --base {base} と比べられない: {e}")
        print(f"  （BASE {base} との比較ができなかったため、警告は致命に上げない: {e}）", file=sys.stderr)
        return 0
    secs = {p: {section_of(docs[p], n) for n in v[1]} - {None} for p, v in ch.items() if p in docs}
    lines = {rel(p): v[1] for p, v in ch.items()}
    n = 0
    old = old.copy()
    for it in sorted(fd.items, key=lambda x: x[3]):
        kind, fatal, path, lineno, msg, target = it
        if fatal or kind not in ("Q", "T") or ignored(kind, path, msg):
            continue
        # 前からあった警告は件数で相殺する（同じ文面の 2 件目が新しく出たら、それは格上げの対象）
        if old[(kind, path, msg)] > 0:
            old[(kind, path, msg)] -= 1
            continue
        hit = lineno in lines.get(path, set())
        if target and target[0] in secs:
            hit = hit or any(t == target[1] or t.startswith(target[1] + ".") or target[1].startswith(t + ".")
                             for t in secs[target[0]])
        if hit:
            it[1] = True
            it[4] = msg + "（今回の変更に関わる）"
            n += 1
    return n


def main():
    args = sys.argv[1:]
    base, explicit = None, "--base" in args
    if "--base" in args:
        i = args.index("--base"); base = args[i + 1]; del args[i:i + 2]
    elif "--no-base" not in args:
        base = default_base()
    args = set(args)
    if "--dump-keys" in args:
        import json
        docs = load_docs()
        fd = Findings()
        aliases = build_aliases(docs)
        check_sections(docs, aliases, fd)
        check_ledger_claims(docs, aliases, fd)
        print(json.dumps([[k, p, m] for k, f, p, _, m, _ in fd.items if not f], ensure_ascii=False))
        return 0
    docs = load_docs()
    aliases = build_aliases(docs)
    fd = Findings()
    check_sections(docs, aliases, fd)
    check_items(docs, fd)
    check_ids(docs, fd)
    check_ledger_claims(docs, aliases, fd)
    check_status(docs, fd)
    check_facts(docs, fd)
    if base:
        promote(fd, docs, base, explicit)
    fatal = [x for x in fd.items if x[1]]
    warn = [x for x in fd.items if not x[1]]
    if "--quiet" not in args:
        for kind, is_fatal, path, lineno, msg, _ in sorted(fd.items, key=lambda x: (x[0], x[2], x[3])):
            print(f"  {'✗' if is_fatal else '⚠'} [{kind}] {path}:{lineno}  {msg}")
    print(f"check-consistency: 致命 {len(fatal)} 件 / 警告 {len(warn)} 件")
    sys.exit(1 if fatal and "--warn-only" not in args else 0)


if __name__ == "__main__":
    main()
