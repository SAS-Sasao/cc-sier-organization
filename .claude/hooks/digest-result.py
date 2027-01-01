#!/usr/bin/env python3
"""日次ダイジェストの MD と task-log を、AI の段から書き込む段へ渡す（.github/workflows/daily-digest-automation.yml が使う）。

  stage  : AI の後。2 つのファイルだけを箱へ写し、task-log の終わりの時刻を埋める
  l1     : 箱の MD を機械で検査する（L1）。直す所を report に書き、again=true なら AI の段をもう 1 回動かす。
           --fixed に直した後の箱を渡すと、悪くなっていない時だけそちらを使う
  accept : 書き込む段の初め。箱の中身を検査し、使えない文字とリンクを外して、決まった場所へ置く

L1 に落ちても、出すのを止めるのは blocked の時だけ（Verify output の段と同じ条件）。形の崩れだけでは、その日を止めない。

どれも --box 箱 --org 組織 --date YYYY-MM-DD --task-id ID を取り、リポジトリの先頭で動かす。標準の部品だけで動く。
"""
import argparse
import datetime
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from result_box import CONTROL, Refused, put_outputs, put_text, read_box, warn  # noqa: E402

MD, LOG = "digest.md", "task-log.md"
CHAPTERS = ["## 本日のハイライト", "## A. 技術スタック", "## B. 小売ドメイン", "## C. クロスドメイン分析", "## D. 巡回メタデータ"]
JST = datetime.timezone(datetime.timedelta(hours=9))


def places(a):
    org = Path(".companies") / a.org
    return org / "docs" / "daily-digest" / f"{a.date}.md", org / ".task-log" / f"{a.task_id}.md"


def blocked(md, log):
    """その日を出さない理由。Verify output の段と同じ条件で、増やさない。"""
    heads = ["# 日次ダイジェスト", "## 本日のハイライト", "## A", "## B", "## C", "## D"]
    problems = [f"必須見出し欠落: {h}" for h in heads if h not in md]
    if md.count("\n") < 50:
        problems.append("MD が短すぎる（50 行未満）")
    gate = re.search(r"(?m)^l1_gate:[ \t]*(\S+)", log)
    if not gate or gate[1].strip('"') != "pass":
        problems.append("task-log の l1_gate が pass でない")
    return problems


def harmless(md):
    """ページと git に載せる前に、使えない文字・HTML のタグ・使えないリンクを外す。"""
    text = CONTROL.sub("", md)
    text = re.sub(r"<(?=[A-Za-z/!?])", "＜", text)
    text = re.sub(r"\[([^\[\]]*)\]\((?!https?://[^\s\"'<>`)]+\))[^)\n]*\)", r"\1", text)
    if text != md:
        warn("MD の使えない文字・タグ・リンクを外した")
    return text


def structure(text, date):
    """題と章の並び。欠けていれば理由を返す。"""
    lines = text.split("\n")
    problems = [] if lines[0].startswith(f"# 日次ダイジェスト {date}") else [f"1 行目が「# 日次ダイジェスト {date}」でない"]
    at = [next((n for n, ln in enumerate(lines) if ln.startswith(c)), -1) for c in CHAPTERS]
    problems += [f"章の見出しが無い: {c}" for c, n in zip(CHAPTERS, at) if n < 0]
    if not problems and at != sorted(at):
        problems.append("章の順が違う（ハイライト → A → B → C → D）")
    return problems


def unsafe(text):
    """書き込む段が外す文字とリンク。L1 で見て、直す機会を 1 回持たせる。"""
    problems = []
    for n, ln in enumerate(text.split("\n"), 1):
        if CONTROL.search(ln):
            problems.append(f"{n} 行目: 制御文字がある")
        for url in re.findall(r"\]\(([^)]*)", ln):
            if not re.fullmatch(r"https://[^\s\"'<>`]+", url):
                problems.append(f"{n} 行目: リンクの先が https の URL でないか、使えない文字がある")
    return problems


def check_rows(text):
    """A 章と B 章の記事の行。表の形・リンク・題の中の半角の括弧を見る。"""
    problems, chapter = [], ""
    for n, ln in enumerate(text.split("\n"), 1):
        if ln.startswith("## "):
            chapter = ln[3:4]
        if chapter not in ("A", "B"):
            continue
        if re.match(r"[-*] .*\]\(http", ln):
            problems.append(f"{n} 行目: 記事がリスト形式になっている（表にする）")
        if not re.match(r"\|\s*\d+\s*\|", ln):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
        m = re.fullmatch(r"\*{0,2}\[(.+)\]\((\S+)\)\*{0,2}", cells[1]) if len(cells) > 1 else None
        if len(cells) != 4:
            problems.append(f"{n} 行目: 列が 4 つでない")
        elif not m:
            problems.append(f"{n} 行目: 記事が [題](URL) の形でない")
        elif not m[2].startswith("https://"):
            problems.append(f"{n} 行目: URL が https:// で始まらない")
        elif re.search(r"[\[\]]", m[1]):
            problems.append(f"{n} 行目: 題の中に半角の [ ] がある（全角の【 】にする）")
    return problems


def check_methods(text, candidates):
    """A7〜A10。見出しと、候補との食い違い。"""
    problems = [f"見出しが無い: ### A{n}." for n in (7, 8, 9, 10) if f"### A{n}." not in text]
    try:
        cand = json.loads(Path(candidates).read_text(encoding="utf-8"))
        spec = importlib.util.spec_from_file_location("cmn", Path(__file__).resolve().parent / "collect-method-news.py")
        cmn = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cmn)
        problems += cmn.verify_md(text, cand)
    except (OSError, ValueError, AttributeError, KeyError, TypeError) as e:
        warn(f"候補と照らせなかった（{type(e).__name__}）")
    return problems


def stage(a):
    md, log = places(a)
    for name, p in (("MD ファイル", md), ("task-log", log)):
        if not p.is_file() or p.is_symlink():
            raise Refused(f"{name} 未生成: {p}")
    now = a.now or datetime.datetime.now(JST).isoformat(timespec="seconds")
    # AI は時計を持たないので、終わりの時刻はここで埋める
    text = re.sub(r"(?m)^(completed|judged_at):.*$", lambda m: f'{m[1]}: "{now}"', log.read_text(encoding="utf-8"))
    put_text(Path(a.box) / MD, md.read_text(encoding="utf-8"))
    put_text(Path(a.box) / LOG, text)


def inspect(box, date):
    texts = read_box(box, [MD, LOG])
    md = texts[MD]
    return texts, structure(md, date) + check_rows(md) + unsafe(md), blocked(md, texts[LOG])


def rows(md):
    return len(re.findall(r"(?m)^\|\s*\d+\s*\|.*\]\(http", md))


def l1(a):
    texts, gate, stop = inspect(a.box, a.date)
    if a.fixed:
        try:
            new, new_gate, new_stop = inspect(a.fixed, a.date)
            # 直しで外れてよい記事は、指摘のあった行の数まで
            if new_stop or len(new_gate) > len(gate) or rows(new[MD]) < rows(texts[MD]) - len(gate):
                raise Refused("直した後のほうが悪い")
            texts, gate, stop = new, new_gate, new_stop
            for name, text in new.items():
                put_text(Path(a.box) / name, text)
        except Refused as e:
            warn(f"直しを使わず、1 回目の結果を使う（{e}）")
    method = check_methods(texts[MD], a.candidates)
    report = ["## 必ず直す（L1）"] + [f"- {p}" for p in gate or ["なし"]]
    report += ["", "## A7〜A10（直せれば直す）"] + [f"- {p}" for p in method or ["なし"]]
    Path(a.report).write_text("\n".join(report)[:20_000] + "\n", encoding="utf-8")
    print(f"L1: {len(gate)} 件、A7〜A10: {len(method)} 件")
    for p in gate:
        print("-", p)
    put_outputs(l1="fail" if gate else "pass", again="true" if gate else "false")
    if a.final and gate:
        warn(f"L1 の指摘が {len(gate)} 件残った")
    if a.final and stop:
        raise Refused("。".join(stop))


def accept(a):
    texts = read_box(a.box, [MD, LOG])
    stop = blocked(texts[MD], texts[LOG])
    if stop:
        raise Refused("。".join(stop))
    md, log = harmless(texts[MD]), CONTROL.sub("", texts[LOG])
    for key, value in (("task_id", a.task_id), ("org", a.org)):
        log = re.sub(rf"(?m)^{key}:.*$", f'{key}: "{value}"', log, count=1)
    if log != texts[LOG]:
        warn("task-log の使えない文字か、task_id・org を、この実行の物に直した")
    score = re.search(r"(?m)^l2_composite:[ \t]*(.*?)[ \t]*$", log)
    score = score[1].strip('"') if score else ""
    if not re.fullmatch(r"[01](\.\d{1,4})?", score):
        warn("task-log の l2_composite が数でない")
        score = ""
    for p, t in zip(places(a), (md, log)):
        put_text(p, t)
    put_outputs(l2_composite=score)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=["stage", "l1", "accept"])
    for k in ("--box", "--org", "--date", "--task-id"):
        ap.add_argument(k, required=True)
    ap.add_argument("--now")
    ap.add_argument("--candidates", default="")
    ap.add_argument("--report", default="/dev/null")
    ap.add_argument("--final", action="store_true", help="出せない形（blocked）なら失敗にする")
    ap.add_argument("--fixed", default="", help="直した後の箱")
    a = ap.parse_args()
    if not (re.fullmatch(r"[a-z0-9-]+", a.org) and re.fullmatch(r"\d{4}-\d\d-\d\d", a.date)
            and re.fullmatch(r"[A-Za-z0-9-]+", a.task_id)):
        ap.error("組織・日付・task-id の形が違います")
    try:
        {"stage": stage, "l1": l1, "accept": accept}[a.do](a)
    except Refused as e:
        print(f"::error::{e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
