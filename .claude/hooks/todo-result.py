#!/usr/bin/env python3
"""TODO 同期の結果を、AI の段から書き込む段へ渡す（.github/workflows/daily-todo-sync.yml が使う）。

  stage  : AI の後。WBS の 3 ファイルと top-n.json だけを箱へ写す
  accept : 書き込む段の初め。WBS は「ステータスのセルが [x] に変わっただけ」の時だけ置き、ほかが変わっていれば捨てて知らせる。
           top-n.json は形を検査し、決まった欄だけを書き直して置く

どちらも --box 箱 --top-n-file 置き場所 を取り、リポジトリの先頭で動かす。標準の部品だけで動く。
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
sys.path.insert(0, str(HOOKS))
from result_box import Refused, put_outputs, put_text, read_box, warn  # noqa: E402

FILES = {
    "storcon-preparation-wbs.md": ".companies/domain-tech-collection/docs/secretary/storcon-preparation-wbs.md",
    "standardization-project-wbs.md": ".companies/standardization-initiative/docs/pm/projects/standardization-project-wbs.md",
    "proposal-std-wbs.md": ".companies/standardization-initiative/docs/pm/projects/proj-proposal-std/wbs.md",
}
TOP = "top-n.json"
FIELDS = ("wbs_id", "task", "org", "priority", "type", "iteration", "reason")

spec = importlib.util.spec_from_file_location("parse_wbs", HOOKS / "parse-wbs.py")
wbs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wbs)


def only_status(before, after):
    """変わった行の数を返す。ステータスのセルが [x] に変わった以外の違いがあれば Refused。"""
    old, new = before.split("\n"), after.split("\n")
    if len(old) != len(new):
        raise Refused("行の数が変わっている")
    header, changed = None, 0
    for n, (a, b) in enumerate(zip(old, new), 1):
        if re.match(r"\s*##", a):
            header = None
        cells = wbs.split_table_row(a) if a.strip().startswith("|") else []
        header = (wbs.detect_header_map(cells) or header) if cells else None
        if a == b:
            continue
        at = (header or {}).get("status")
        x, y = a.split("|"), b.split("|")
        # 行頭の | の前に空の欄が 1 つできるので、番号を 1 つずらす
        if at is None or len(x) != len(y) or at + 1 >= len(x) or x[:at + 1] + x[at + 2:] != y[:at + 1] + y[at + 2:]:
            raise Refused(f"{n} 行目でステータス以外が変わっている")
        if x[at + 1].strip() not in ("[ ]", "[~]") or y[at + 1] != x[at + 1].replace("[ ]", "[x]").replace("[~]", "[x]"):
            raise Refused(f"{n} 行目のステータスの変え方が決まりと違う")
        changed += 1
    return changed


def known_tasks():
    return {(org, t["wbs_id"]) for name, path in FILES.items() for org in [Path(path).parts[1]]
            for t in wbs.parse_wbs_file(org, (wbs.REPO_ROOT / path))}


def clean_top(text, limit):
    if text is None:
        raise Refused("top-n.json が無い")
    if len(text) > 100_000:
        raise Refused("top-n.json が長すぎる")
    try:
        rows = json.loads(text)
    except (ValueError, RecursionError):
        raise Refused("top-n.json が JSON として読めない") from None
    if not isinstance(rows, list) or len(rows) > limit or not all(isinstance(r, dict) for r in rows):
        raise Refused("top-n.json の形か件数が決まりと違う")
    known, out = known_tasks(), []
    for r in rows:
        if (r.get("org"), r.get("wbs_id")) not in known:
            warn("top-n.json に、WBS に無いタスクがあるので外した")
            continue
        row = {}
        for k in FIELDS:
            v = r.get(k)
            row[k] = v if isinstance(v, int) else re.sub(r"[\x00-\x1f\x7f\u2028\u2029]+", " ", str(v if v is not None else ""))[:500]
        out.append(row)
    return out


def stage(a):
    for name, path in FILES.items():
        put_text(Path(a.box) / name, Path(path).read_bytes().decode("utf-8"))
    top = Path(a.top_n_file)
    if top.is_file() and not top.is_symlink():
        put_text(Path(a.box) / TOP, top.read_text(encoding="utf-8"))
    else:
        warn("top-n.json が作られなかった")


def accept(a):
    texts = read_box(a.box, [*FILES, TOP], optional=[TOP], limit=5_000_000)
    applied = rejected = 0
    for name, path in FILES.items():
        before = Path(path).read_bytes().decode("utf-8")
        try:
            n = only_status(before, texts[name])
        except Refused as e:
            warn(f"WBS の変更を捨てた（{name}）: {e}")
            rejected += 1
            continue
        if n:
            put_text(path, texts[name])
            print(f"{name}: {n} 行を [x] に変えた")
            applied += n
    count = 0
    try:
        rows = clean_top(texts.get(TOP), a.top_n)
        put_text(a.top_n_file, json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
        count = len(rows)
    except Refused as e:
        warn(str(e))
    put_outputs(applied=applied, rejected=rejected, top_n=count)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=["stage", "accept"])
    ap.add_argument("--box", required=True)
    ap.add_argument("--top-n-file", required=True)
    ap.add_argument("--top-n", type=int, default=5)
    a = ap.parse_args()
    try:
        {"stage": stage, "accept": accept}[a.do](a)
    except Refused as e:
        print(f"::error::{e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
