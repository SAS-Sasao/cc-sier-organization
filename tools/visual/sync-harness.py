#!/usr/bin/env python3
"""汎用版（公開のリポジトリ growthnow-harness）の図の道具を tools/visual/harness/ に写す。

写した物は手で直さない。直すときは汎用版の側を直し、この道具で写し直す。
  python3 tools/visual/sync-harness.py --repo ~/growthnow-harness --ref origin/main   写す（版を VERSION.json に残す）
  python3 tools/visual/sync-harness.py --check                                        写した後に手で変えていないか
"""
import argparse, hashlib, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent / "harness"
URL = "https://github.com/SAS-Sasao/growthnow-harness"
# diagrams.py と doc_map_grid.py が読み込む道具の全部（1 つでも欠けると読み込めない）
TOOLS = ("business_overview case_type cloud_figure data_model design_figs diagrams doc_map doc_map_grid doc_style gh_rest "
         "id_shapes infra_docs lead_authority naming org_layout people source_yaml tailor").split()

DATA = ["templates/style.yaml", "templates/standards/naming.yaml"]   # 読み込みのときに開く決まり

SKIP = {"templates/icons/simple/claude.svg"}   # 写さない物。Claude はロゴを使わず、erp_parts.py の自作の絵で示す（icons.yaml の行は写しに残る）


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True).stdout


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo"); ap.add_argument("--ref", default="origin/main"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    ver = HERE / "VERSION.json"
    if a.check:
        want = json.loads(ver.read_text(encoding="utf-8"))["files"]
        bad = [f for f, h in want.items() if not (HERE / f).exists() or digest(HERE / f) != h]
        print("ずれなし" if not bad else "写しと違う: " + "・".join(bad))
        return 1 if bad else 0
    if not a.repo:
        ap.error("--repo が要る")
    sha = git(a.repo, "rev-parse", a.ref).decode().strip()
    paths = [f"payload/tools/{t}.py" for t in TOOLS] + [f"payload/{f}" for f in DATA]
    paths += git(a.repo, "-c", "core.quotepath=off", "ls-tree", "-r", "--name-only", sha, "payload/templates/icons").decode().split("\n")
    files = {}
    for p in filter(None, paths):
        if p.removeprefix("payload/") in SKIP:
            continue
        out = HERE / p.removeprefix("payload/")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(git(a.repo, "show", f"{sha}:{p}"))
        files[str(out.relative_to(HERE))] = digest(out)
    ver.write_text(json.dumps({"source": URL, "commit": sha, "files": files}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(files)} 個を写した（{sha[:8]}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
