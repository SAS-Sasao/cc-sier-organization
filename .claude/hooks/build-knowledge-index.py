#!/usr/bin/env python3
"""知見の索引（docs/knowledge/index.jsonl）を作る。

日次ダイジェスト・知見の解析・採用判断のカタログ・ERP の文書・方法の記事から、1 件 1 行の JSON Lines を作る。
ほかのリポジトリの AI（クラウドのセッションを含む）が、語で引いて「日付・題・URL」を得るための物で、
本文は持たない（要約の 1 行だけ）。引いた記事は原文を読むこと。索引の要約を出典にしない。

使い方:
  python3 .claude/hooks/build-knowledge-index.py            # 作り直す
  python3 .claude/hooks/build-knowledge-index.py --check    # 今の索引が元の MD と食い違えば 1 で終わる
  python3 .claude/hooks/build-knowledge-index.py --keep-methods-on-error
                             # 毎朝の作り直し用。方法の記事の点検に落ちても、前回の索引の method の行を残して 0 で終わる

行の形（schema 1）: 下の FIELDS。同じ URL のダイジェストの記事は 1 行にまとめ、最初に載った日を date、
載った日数を days に入れる。Python 標準ライブラリだけで動く。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

ROOT = Path(__file__).resolve().parents[2]
ORG = "domain-tech-collection"
PAGES = "https://sas-sasao.github.io/cc-sier-organization/"
BLOB = "https://github.com/SAS-Sasao/cc-sier-organization/blob/main/"
OUT_DIR = ROOT / "docs" / "knowledge"
SCHEMA = 1
FIELDS = ["date", "kind", "title", "url", "source", "section", "theme", "summary", "doc", "days"]
SUMMARY_MAX = 160

ROW_TABLE = re.compile(r"^\|\s*\d+\s*\|\s*\[(?P<t>.+?)\]\((?P<u>https?://[^)\s]+)\)\s*\|\s*(?P<s>[^|]*?)\s*\|\s*(?P<m>.*?)\s*\|\s*$")
ROW_BULLET = re.compile(r"^\s*(?:-|\d+\.)\s+\*\*\[(?P<t>.+?)\]\((?P<u>https?://[^)\s]+)\)\*\*\s*(?:—|-)?\s*(?P<rest>.*)$")
SUB_BULLET = re.compile(r"^\s{2,}-\s+(?P<m>.+)$")
HEAD_CODE = re.compile(r"^(?:[A-Z]\d*章?\.?\s+|\d+\.\s*)")
SKIP_SECTIONS = ("巡回メタデータ", "ハイライト")
DROP_QUERY = re.compile(r"^(utm_|ref$|ref_src$|fbclid$|gclid$)")


def norm_url(u: str) -> str:
    """同じ記事を 1 行にまとめるための形。追跡の引数と # の後ろを落とす。"""
    p = urlsplit(u.strip())
    q = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if not DROP_QUERY.match(k)]
    return urlunsplit((p.scheme, p.netloc.lower(), p.path, urlencode(q), ""))


def clip(s: str) -> str:
    s = re.sub(r"\s+", " ", re.sub(r"`|\*\*", "", s)).strip()
    return s if len(s) <= SUMMARY_MAX else s[: SUMMARY_MAX - 1] + "…"


def heading_text(line: str) -> str:
    return HEAD_CODE.sub("", line.lstrip("#").strip()).strip()


def digest_rows(path: Path) -> list[dict]:
    date = path.stem
    rows: list[dict] = []
    section = theme = ""
    skip = False
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.startswith("## "):
            section, theme = heading_text(line), ""
            skip = any(k in section for k in SKIP_SECTIONS)
            continue
        if line.startswith("### "):
            theme = heading_text(line)
            continue
        if skip:
            continue
        m = ROW_TABLE.match(line)
        if m:
            src, summ = m["s"], m["m"]
        else:
            m = ROW_BULLET.match(line)
            if not m:
                continue
            rest = m["rest"].strip()
            nxt = SUB_BULLET.match(lines[i + 1]) if i + 1 < len(lines) else None
            if nxt and not rest.startswith("["):
                src, summ = rest, nxt["m"]  # 番号つきの行 + 下の行が要約（3 月の形）
            else:
                src, summ = "", rest
        rows.append({
            "date": date, "kind": "digest", "title": clip(m["t"]), "url": m["u"],
            "source": clip(src), "section": section, "theme": theme, "summary": clip(summ),
            "doc": f".companies/{ORG}/docs/daily-digest/{path.name}",
        })
    return rows


def meta_table(text: str) -> dict:
    """文書の頭の「| 項目 | 内容 |」の表を辞書にする。"""
    out = {}
    for line in text.splitlines()[:40]:
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if m and not set(m[1]) <= set("-: "):
            out[m[1].strip("* ")] = m[2]
    return out


def first_paragraph(text: str) -> str:
    in_code = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s or s[0] in "#|>-*!<" or s == "---" or re.match(r"^\d+\.", s):
            continue
        return s
    return ""


def doc_row(path: Path, kind: str, source: str) -> dict:
    text = path.read_text(encoding="utf-8")
    title = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), path.stem)
    meta = meta_table(text)
    date = re.search(r"\d{4}-\d{2}-\d{2}", meta.get("作成日", "") or meta.get("更新日", ""))
    heads = [heading_text(ln) for ln in text.splitlines() if ln.startswith("## ")]
    summ = meta.get("目的") or meta.get("対象") or meta.get("対象記事") or first_paragraph(text)
    rel = path.relative_to(ROOT).as_posix()
    return {
        "date": date[0] if date else "", "kind": kind, "title": clip(title),
        "url": PAGES + rel[len("docs/"):-3] + ".html", "source": source,
        "section": meta.get("ドキュメント種別", ""), "theme": clip(" / ".join(heads)),
        "summary": clip(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", summ)), "doc": rel,
    }


def catalog_rows(path: Path) -> list[dict]:
    """カタログの「## 番号. 題」ごとに 1 行。url は出典の記事（無ければカタログの頁の位置）。"""
    text = path.read_text(encoding="utf-8")
    created = re.search(r"\d{4}-\d{2}-\d{2}", meta_table(text).get("作成日", ""))
    rel = path.relative_to(ROOT).as_posix()
    rows = []
    for block in re.split(r"(?m)^(?=## )", text):
        m = re.match(r"## (\d+(?:\.\d+)*)\.?\s+(.+)", block)
        if not m:
            continue
        src = re.search(r"\*\*出典\*\*:\s*\[([^\]]+)\]\((https?://[^)\s]+)\)", block)
        status = re.search(r"(✅|🔶|⬜|❌)\s*([^|\n]*)", block)
        date = re.search(r"\d{4}-\d{2}-\d{2}", src.group(0) if src else "") or re.search(r"\d{4}-\d{2}-\d{2}", block)
        rows.append({
            "date": date[0] if date else (created[0] if created else ""), "kind": "catalog",
            "title": clip(m[2]), "url": src[2] if src else BLOB + rel,
            "source": "採用判断のカタログ", "section": f"カタログ {m[1]}",
            "theme": clip(src[1]) if src else "",
            "summary": clip(" ".join(x for x in (status.group(0).strip() if status else "", first_paragraph(block.split("\n", 1)[-1])) if x)),
            "doc": rel,
        })
    return rows


METHOD_LINES = ("原題", "URL", "要点", "使う時", "限界・反対の意見", "引く語")
METHOD_META = re.compile(
    r"^- 言語: (?P<lang>英語|日本語)／種別: (?P<type>[^／\n]+)／書き手: (?P<author>[^／\n]+)"
    r"／日付: (?P<date>[^／\n]+)／読んだ範囲: (?P<read>[^／\n]+)／読んだ日: \S+", re.M)
SE_HOST = re.compile(r"(?:^|\.)(?:stackexchange|stackoverflow)\.com$")
SE_ANSWERER = re.compile(r"回答者?[\s:：]+(?!なし|無し|未確認|不明)[^\s（）、,・]")
READ_SCOPE = re.compile(r"(?:全文|要所)(?:（[^（）]+）)?")
METHOD_HEAD = re.compile(r"^### (?P<id>[A-Z]{2}\d{2}) (?P<t>.+)$")


class MethodError(ValueError):
    """方法の記事の欄の欠け・番号や URL の重なり・引く語の片方の言語の欠け・回答者の欠け・読んだ範囲の形・海外の本数の不足。"""


def method_rows(root: Path) -> list[dict]:
    """docs/methods/<分野>.md の「### 番号 題」ごとに 1 行。README.md は入口なので読まない。

    点検に 1 つでも落ちたら、全部の理由を並べて MethodError にする（一部だけの索引を作らない）。
    同じ URL は分野の中では重ねない。別の分野では、同じ文書の別の章を 1 本にしてよい。
    """
    rows: list[dict] = []
    bad: list[str] = []
    ids: set[str] = set()
    for path in sorted((root / "docs" / "methods").glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            bad.append(f"{path.name}: UTF-8 の文として読めない（{type(e).__name__}）")
            continue
        field = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), path.stem)
        blocks = [b for b in re.split(r"(?m)^(?=### )", text) if b.startswith("### ")]
        if not blocks:
            bad.append(f"{path.name}: 記事（### の節）が無い")
            continue
        urls: dict[str, str] = {}
        overseas = 0
        for block in blocks:
            head = METHOD_HEAD.match(block.splitlines()[0])
            if not head:
                bad.append(f"{path.name}: 見出しが「### 番号 題」の形でない: {block.splitlines()[0]}")
                continue
            eid = head["id"]
            val = {}
            for name in METHOD_LINES:
                m = re.search(rf"(?m)^- {name}:[ \t]*(.*?)[ \t]*$", block)
                val[name] = m[1] if m else ""
            missing = [name for name in METHOD_LINES if not val[name]]
            info = METHOD_META.search(block)
            if not info:
                missing.append("言語・種別・書き手・日付・読んだ範囲・読んだ日の行")
            if missing:
                bad.append(f"{path.name} {eid}: 欄が無いか形が違う: {'、'.join(missing)}")
                continue
            terms = val["引く語"]
            if not (re.search(r"[A-Za-z]{2}", terms) and re.search(r"[ぁ-んァ-ヶ一-龠]", terms)):
                bad.append(f"{path.name} {eid}: 引く語に日本語と英語の両方が要る: {terms}")
            if eid in ids:
                bad.append(f"{path.name}: 番号の重なり {eid}")
            ids.add(eid)
            try:
                key = norm_url(val["URL"])
                host = urlsplit(val["URL"]).hostname or ""
            except ValueError:
                bad.append(f"{path.name} {eid}: URL が読めない: {val['URL']}")
                continue
            if not READ_SCOPE.fullmatch(info["read"]):
                bad.append(f"{path.name} {eid}: 読んだ範囲は「全文」か「要所」（狭い時は（ ）で何を読んだかを添える）: {info['read']}")
            if SE_HOST.search(host) and not SE_ANSWERER.search(info["author"]):
                bad.append(f"{path.name} {eid}: Stack Exchange の物は書き手に回答者が要る（「質問 名前・回答 名前」）: {info['author']}")
            if key in urls:
                bad.append(f"{path.name}: URL の重なり {urls[key]} と {eid}: {val['URL']}")
            urls[key] = eid
            overseas += info["lang"] == "英語"
            jt, orig = head["t"].strip(), val["原題"]
            date = re.match(r"\d{4}-\d{2}-\d{2}", info["date"])
            rows.append({
                "date": date[0] if date else "", "kind": "method",
                "title": clip(jt if jt == orig else f"{jt} ／ {orig}"), "url": val["URL"],
                "source": clip(f"{info['type']}／{info['author']}"), "section": field,
                # theme は引く語なので切り詰めない（切ると当たらなくなる）
                "theme": val["引く語"], "summary": clip(val["要点"].split("。")[0] + "。"),
                "doc": path.relative_to(root).as_posix(),
            })
        if overseas * 2 < len(blocks):
            bad.append(f"{path.name}: 海外が半分未満（{len(blocks)} 本のうち {overseas} 本）")
    if bad:
        raise MethodError("方法の記事の点検に落ちた:\n  " + "\n  ".join(bad))
    return rows


def previous_method_rows(path: Path) -> tuple[list[dict], str]:
    """前回の索引の method の行と、その状態の一言。読めない行は数えて飛ばし、ファイルが無ければ 0 行。"""
    try:
        lines = path.read_bytes().split(b"\n")
    except OSError:
        return [], "前回の索引が無いので、method の行は 0 行"
    rows: list[dict] = []
    unread = 0
    for line in lines:
        if not line.strip():
            continue
        try:
            r = json.loads(line.decode("utf-8"))
        except ValueError:
            unread += 1
            continue
        if not isinstance(r, dict) or not all(isinstance(r.get(k), str) for k in FIELDS if k != "days"):
            unread += 1
            continue
        if r["kind"] == "method":
            rows.append(r)
    note = f"前回の索引の method の {len(rows)} 行を残した"
    return rows, note + (f"（前回の索引の読めない行 {unread}）" if unread else "")


def warn(message: str) -> None:
    """GitHub Actions の実行の画面に出る警告。改行と % は決まった形に直す。"""
    print("::warning title=知見の索引::" + message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A"))


def build(previous: Path | None = None) -> tuple[list[dict], dict]:
    """previous（前回の索引）を渡すと、方法の記事の点検に落ちても、そこの method の行を使って作る。"""
    digest_dir = ROOT / ".companies" / ORG / "docs" / "daily-digest"
    merged: dict[str, dict] = {}
    files = sorted(digest_dir.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md"))
    for f in files:
        seen_today = set()
        for r in digest_rows(f):
            key = norm_url(r["url"])
            if key in seen_today:
                continue
            seen_today.add(key)
            if key in merged:
                merged[key]["days"] += 1
            else:
                r["days"] = 1
                merged[key] = r
    rows = list(merged.values())
    analyses = sorted((ROOT / "docs" / "insights" / "analyses").glob("*.md"))
    rows += [doc_row(p, "analysis", "知見の解析") for p in analyses]
    catalog = ROOT / ".companies" / ORG / "docs" / "insights" / "catalog.md"
    cat = catalog_rows(catalog) if catalog.exists() else []
    rows += cat
    erp = sorted(p for p in (ROOT / "docs" / "erp").rglob("*.md"))
    rows += [doc_row(p, "erp", "ERP の文書") for p in erp]
    try:
        rows += method_rows(ROOT)
    except MethodError as e:
        if previous is None:
            raise
        kept, note = previous_method_rows(previous)
        warn(f"{e}\n{note}。記事を直すと次の作り直しで入れ替わる")
        rows += kept
    for r in rows:
        r.setdefault("days", 1)
    rows = [{k: r.get(k, "") for k in FIELDS} for r in rows]
    rows.sort(key=lambda r: (r["kind"], r["date"], r["url"]))
    dates = [f.stem for f in files]
    meta = {
        "schema": SCHEMA, "fields": FIELDS, "rows": len(rows),
        "kinds": {k: sum(1 for r in rows if r["kind"] == k) for k in ("digest", "analysis", "catalog", "erp", "method")},
        "digest_files": len(files), "digest_from": dates[0] if dates else "", "digest_to": dates[-1] if dates else "",
        "note": "要約は索引のための 1 行。出典にするときは url の原文を読む",
    }
    return rows, meta


def render(rows: list[dict], meta: dict) -> tuple[str, str]:
    body = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)
    return body, json.dumps(meta, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="作り直さず、今の索引が元と食い違えば 1 で終わる")
    ap.add_argument("--keep-methods-on-error", action="store_true",
                    help="方法の記事の点検に落ちても、前回の索引の method の行を残して作る（毎朝の作り直し用。--check では効かない）")
    a = ap.parse_args()
    keep = a.keep_methods_on_error and not a.check
    try:
        rows, meta = build(OUT_DIR / "index.jsonl" if keep else None)
    except MethodError as e:
        print(e, file=sys.stderr)
        return 1
    body, meta_s = render(rows, meta)
    idx, mpath = OUT_DIR / "index.jsonl", OUT_DIR / "meta.json"
    if a.check:
        ok = idx.exists() and mpath.exists() and idx.read_text(encoding="utf-8") == body and mpath.read_text(encoding="utf-8") == meta_s
        print("知見の索引: 最新" if ok else "知見の索引: 古い。python3 .claude/hooks/build-knowledge-index.py で作り直す", file=sys.stderr)
        return 0 if ok else 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    idx.write_text(body, encoding="utf-8")
    mpath.write_text(meta_s, encoding="utf-8")
    print(f"知見の索引: {meta['rows']} 行 {meta['kinds']}（ダイジェスト {meta['digest_files']} 本 {meta['digest_from']}〜{meta['digest_to']}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
