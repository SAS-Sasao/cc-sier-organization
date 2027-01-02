"""毎日の 2 本の workflow で、文を読む段と書き込む段が分かれたままであることの試験（字を読むだけ。外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FLOWS = {n: (ROOT / ".github" / "workflows" / f"{n}.yml").read_text(encoding="utf-8")
         for n in ("daily-digest-automation", "daily-todo-sync")}
SOURCES = ROOT / ".companies" / "domain-tech-collection" / "masters" / "digest-sources.tsv"
ACTION = "anthropics/claude-code-action@"


def jobs(text):
    body = text[text.index("\njobs:\n") + 7:]
    parts = re.split(r"(?m)^  ([\w-]+):\n", body)
    return dict(zip(parts[1::2], parts[2::2]))


def permissions(job):
    m = re.search(r"(?m)^    permissions:\n((?:      .+\n)+)", job)
    return dict(ln.split("#")[0].strip().split(": ") for ln in m[1].splitlines()) if m else None


def steps(job):
    return re.split(r"(?m)^      - ", job[job.index("    steps:\n"):])[1:]


def runs(text):
    """run: の中身（1 行のものと、| で始まる塊）。"""
    out, lines = [], text.split("\n")
    for i, ln in enumerate(lines):
        m = re.match(r"^(\s*)(?:- )?run: (.*)$", ln)
        if not m:
            continue
        if m[2].strip() != "|":
            out.append(m[2])
            continue
        depth, body = len(m[1]) + (2 if ln.lstrip().startswith("- ") else 0), []
        for nxt in lines[i + 1:]:
            if nxt.strip() and len(nxt) - len(nxt.lstrip()) <= depth:
                break
            body.append(nxt)
        out.append("\n".join(body))
    return out


def args(step):
    """claude_args の中の、旗ごとの値の並び。"""
    block = step[step.index("claude_args: |"):]
    out, flag = {}, None
    for ln in block.splitlines()[1:]:
        for a, b in re.findall(r'"([^"]*)"|(\S+)', ln):
            tok = a or b
            if tok.startswith("--"):
                flag = tok[2:]
                out.setdefault(flag, [])
            elif flag:
                out[flag] += tok.split(",")
    return out


class Split(unittest.TestCase):
    def each(self):
        for name, text in FLOWS.items():
            with self.subTest(name):
                yield name, text, jobs(text)

    def test_only_one_job_runs_claude(self):
        for _, _, js in self.each():
            self.assertEqual([n for n, j in js.items() if ACTION in j], ["ai"])

    def test_every_job_names_its_permissions_and_the_default_is_none(self):
        for _, text, js in self.each():
            self.assertRegex(text, r"(?m)^permissions: \{\}")
            for n, j in js.items():
                self.assertIsNotNone(permissions(j), n)
                self.assertNotIn("id-token", str(permissions(j)))

    def test_the_claude_job_can_only_read(self):
        for _, _, js in self.each():
            self.assertEqual(permissions(js["ai"]), {"contents": "read"})

    def test_the_claude_job_holds_no_other_secret(self):
        for _, _, js in self.each():
            found = set(re.findall(r"secrets\.(\w+)", js["ai"]))
            self.assertEqual(found, {"CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY"})
            for s in steps(js["ai"]):
                if ACTION in s:
                    self.assertIn("github_token: ${{ github.token }}", s)
                else:
                    self.assertNotIn("secrets.", s)
            head = js["ai"][:js["ai"].index("    steps:\n")]
            self.assertNotIn("secrets.", head)
            self.assertIn("persist-credentials: false", js["ai"])

    def test_other_jobs_never_receive_the_claude_keys(self):
        for _, _, js in self.each():
            for n, j in js.items():
                if n != "ai":
                    for m in re.finditer(r"secrets\.(CLAUDE_CODE_OAUTH_TOKEN|ANTHROPIC_API_KEY)(.{6})", j):
                        self.assertEqual(m[2], " != ''", n)

    def test_the_project_key_is_only_where_it_is_used(self):
        js = jobs(FLOWS["daily-todo-sync"])
        for n, j in js.items():
            uses = [s for s in re.split(r"(?m)^      - ", j) if re.search(r"secrets\.PROJECTS_PAT(?! != '')", s)]
            self.assertEqual([s.splitlines()[0] for s in uses],
                             {"bootstrap": ["name: Bootstrap Issues & Project v2"],
                              "publish": ["name: Sync to Project v2"]}.get(n, []), n)

    def test_only_the_last_jobs_can_write_and_a_dry_run_skips_them(self):
        for name, _, js in self.each():
            writers = {n for n, j in js.items() if "write" in permissions(j).values()}
            self.assertEqual(writers, {"publish"} | ({"bootstrap"} if name == "daily-todo-sync" else set()))
            head = js["publish"][:js["publish"].index("    steps:\n")]
            self.assertRegex(head, r"(?m)^    if: .*github\.event\.inputs\.dry_run != 'true'")

    def test_no_expression_inside_a_shell_script(self):
        for _, text, _ in self.each():
            self.assertTrue(runs(text))
            for r in runs(text):
                self.assertNotIn("${{", r)

    def test_every_reference_points_to_something(self):
        # 無い名前を指しても、実行の時は黙って空になる
        for _, _, js in self.each():
            for n, j in js.items():
                ids = set(re.findall(r"(?m)^        id: ([\w-]+)$", j))
                self.assertLessEqual(set(re.findall(r"\bsteps\.([\w-]+)\.outputs", j)), ids, n)
                for other, key in re.findall(r"\bneeds\.([\w-]+)\.outputs\.([\w-]+)", j):
                    head = js[other][:js[other].index("    steps:\n")]
                    self.assertRegex(head, rf"(?m)^      {key}: ", f"{n}: {other}.{key}")

    def test_what_crosses_over_is_checked_in_both_jobs(self):
        for name, _, js in self.each():
            tool = "digest-result.py accept" if name == "daily-digest-automation" else "todo-result.py accept"
            for n in ("check", "publish"):
                self.assertIn(tool, js[n])
                self.assertLess(js[n].index("name: result"), js[n].index(tool))


class SameDaysAsBefore(unittest.TestCase):
    """分ける前なら出た日に、段の組み方のせいで出なくなることが無い。"""

    def setUp(self):
        self.js = jobs(FLOWS["daily-digest-automation"])
        self.ai = {s.splitlines()[0].removeprefix("name: "): s for s in steps(self.js["ai"])}

    def minutes(self, text, depth):
        return int(re.search(rf"(?m)^{' ' * depth}timeout-minutes: (\d+)$", text)[1])

    def test_the_fix_can_neither_stop_the_day_nor_use_up_its_time(self):
        first, fix = self.ai["Run Claude Code (Phase 2-5 + task-log)"], self.ai["Run Claude Code (fix once)"]
        self.assertIn("if: steps.l1.outputs.again == 'true'", fix)
        self.assertIn("        continue-on-error: true\n", fix)
        self.assertEqual((self.minutes(first, 8), self.minutes(fix, 8)), (60, 15))
        self.assertGreaterEqual(self.minutes(self.js["ai"], 4), 60 + 15 + 5)

    def test_the_last_check_keeps_the_first_result_and_can_still_fail(self):
        last = self.ai["Stage again & final L1 check"]
        self.assertIn("if: steps.l1.outputs.again == 'true'", last)
        self.assertNotIn("continue-on-error", last)
        stage, check = re.findall(r"digest-result\.py (.*)", runs(last)[0])
        self.assertRegex(stage, r"^stage --box /tmp/fixed .*\|\| ")
        self.assertRegex(check, r"^l1 --final --box /tmp/result --fixed /tmp/fixed ")

    def test_an_empty_collection_does_not_stop_the_day(self):
        prep = steps(self.js["prep"])
        ready = next(n for n, s in enumerate(prep) if "> /tmp/material/date.txt" in s)
        gather = [n for n, s in enumerate(prep) if s.startswith("name: Collect ")]
        self.assertEqual(len(gather), 2)
        self.assertLess(ready, min(gather))
        for n in gather:
            self.assertIn("        continue-on-error: true\n", prep[n])

    def test_a_mistyped_trial_source_stops_before_claude_runs(self):
        step = next(s for s in steps(self.js["prep"]) if "only=$ONLY" in s)
        self.assertNotIn("continue-on-error", step)
        for only, code in (("", 0), ("devio", 0), ("devoi", 1), ("devio x", 1), ("#", 1)):
            with self.subTest(only), tempfile.TemporaryDirectory() as t:
                p = subprocess.run(["bash", "-e", "-c", runs(step)[0].replace("/tmp/material", f"{t}/m")], cwd=ROOT, capture_output=True,
                                   text=True, env=dict(os.environ, ONLY=only, ORG_SLUG="domain-tech-collection",
                                                       DATE_JST="2027-01-02", GITHUB_OUTPUT=f"{t}/out"))
                self.assertEqual(p.returncode, code, p.stdout + p.stderr)
                if code == 0:
                    self.assertEqual(Path(t, "out").read_text(), f"only={only}\n")

    def test_counting_can_never_stop_the_day(self):
        for name, text in FLOWS.items():
            found = [s for j in jobs(text).values() for s in steps(j) if "ai-run-summary.py" in s]
            self.assertTrue(found, name)
            for s in found:
                self.assertIn("continue-on-error: true", s, name)

    def test_what_claude_wrote_is_kept_when_a_later_step_fails(self):
        for name, text in FLOWS.items():
            kept = [s for s in steps(jobs(text)["ai"]) if "name: unfinished" in s]
            self.assertEqual(len(kept), 1, name)
            self.assertIn("if: failure() && steps.claude.outcome == 'success'", kept[0])


class Publish(unittest.TestCase):
    def test_nothing_is_written_unless_the_check_passed(self):
        for name, text in FLOWS.items():
            for s in steps(jobs(text)["publish"]):
                head = s.splitlines()[0]
                if head in ("name: Checkout", "name: Checkout repository", "name: Update tracking issue"):
                    continue
                with self.subTest(name, step=head):
                    self.assertEqual(re.findall(r"(?m)^        if: (.*)$", s), ["needs.check.result == 'success'"])


class Watch(unittest.TestCase):
    def test_a_change_to_any_part_runs_these_tests(self):
        text = (ROOT / ".github" / "workflows" / "knowledge-index-check.yml").read_text(encoding="utf-8")
        paths = re.findall(r'(?m)^      - "(.+)"$', text[:text.index("\npermissions:")])
        parts = {".github/workflows/daily-digest-automation.yml", ".github/workflows/daily-todo-sync.yml", ".claude/hooks/result_box.py",
                 ".claude/hooks/parse-wbs.py", ".companies/domain-tech-collection/masters/digest-sources.tsv",
                 *(f".claude/hooks/test_{n}.py" for n in ("daily_workflows", "digest_result", "todo_result", "fetch_digest_sources"))}
        for flow in FLOWS.values():
            parts |= set(re.findall(r"\.claude/hooks/(?:digest|todo|fetch|ai)-[\w-]+\.py", flow))
        self.assertGreater(len(parts), 11)
        self.assertEqual(sorted(parts - set(paths)), [])


class Tools(unittest.TestCase):
    def calls(self, name):
        return [args(s) for s in steps(jobs(FLOWS[name])["ai"]) if ACTION in s]

    def every(self):
        for name in FLOWS:
            for n, a in enumerate(self.calls(name)):
                with self.subTest(name, call=n):
                    yield name, a

    def test_no_shell_and_nothing_is_allowed_by_default(self):
        for _, a in self.every():
            self.assertEqual(a["permission-mode"], ["dontAsk"])
            self.assertIn("strict-mcp-config", a)
            for t in ("Bash", "WebSearch"):
                self.assertNotIn(t, a["tools"])
                self.assertIn(t, a["disallowedTools"])
            # web-fetch の担当が居ると、主の会話の道具から WebFetch が外れ、巡回の仕方が変わる
            for t in ("mcp__*", "Read(/.git/**)", "Read(//proc/**)", "Agent(web-fetch)"):
                self.assertIn(t, a["disallowedTools"])

    def test_file_and_web_tools_are_allowed_only_by_place(self):
        for _, a in self.every():
            for t in a["allowedTools"]:
                self.assertRegex(t, r"^(Task|(Read|Edit|WebFetch)\(.+\))$")
                self.assertNotRegex(t, r"~|/proc|runner\.temp|_temp|/home")
                if t.startswith("Edit("):
                    self.assertNotIn("*", t)

    def test_what_claude_may_write(self):
        org = "/.companies/${{ env.ORG_SLUG }}"
        for a in self.calls("daily-digest-automation"):
            self.assertEqual([t for t in a["allowedTools"] if t.startswith("Edit(")],
                             [f"Edit({org}/docs/daily-digest/${{{{ needs.prep.outputs.date_jst }}}}.md)",
                              f"Edit({org}/.task-log/${{{{ needs.prep.outputs.task_id }}}}.md)"])
        for a in self.calls("daily-todo-sync"):
            edits = [t for t in a["allowedTools"] if t.startswith("Edit(")]
            self.assertEqual(len(edits), 4)
            self.assertIn("Edit(//tmp/signals/top-n.json)", edits)
            for e in edits:
                self.assertTrue(e == "Edit(//tmp/signals/top-n.json)" or (ROOT / e[6:-1]).is_file(), e)

    def test_web_is_limited_to_the_sources(self):
        rows = [ln.split("\t") for ln in SOURCES.read_text(encoding="utf-8").splitlines() if ln and ln[0] != "#"]
        hosts = {h for r in rows for h in r[3].split(",")}
        first, *rest = self.calls("daily-digest-automation")
        self.assertEqual({t[16:-1] for t in first["allowedTools"] if t.startswith("WebFetch(")}, hosts)
        for a in rest + self.calls("daily-todo-sync"):
            self.assertNotIn("WebFetch", a["tools"])
            self.assertIn("WebFetch", a["disallowedTools"])
            self.assertFalse([t for t in a["allowedTools"] if t.startswith("Web")])

    def test_helpers_are_told_to_fetch_the_pages_first(self):
        first = [s for s in steps(jobs(FLOWS["daily-digest-automation"])["ai"]) if ACTION in s][0]
        self.assertIn("「取得方法」の項は、言い換えず、略さずに agent へ渡す", first)
        self.assertEqual(first.count("**WebFetch ツールを第一選択**で使用"), 1)

    def test_repository_hooks_are_off(self):
        for name in FLOWS:
            for s in steps(jobs(FLOWS[name])["ai"]):
                if ACTION in s:
                    self.assertIn('"disableAllHooks": true', s)


class Unchanged(unittest.TestCase):
    """分ける前から変えない決め。"""

    def has(self, name, *phrases):
        for p in phrases:
            with self.subTest(name, phrase=p):
                self.assertIn(p, FLOWS[name])

    def test_digest(self):
        self.has("daily-digest-automation", '- cron: "30 22 * * *"', "group: daily-digest-automation", "cancel-in-progress: false",
                 "      force:\n", "      dry_run:\n", "--model claude-opus-4-6", "--max-turns 150",
                 'CLAUDE_CODE_DISABLE_BACKGROUND_TASKS: "1"', "本日分 MD 既存のためスキップ",
                 '--title "feat: 日次ダイジェスト ${DATE_JST} [${ORG_SLUG}] (auto)"', '--label "daily-digest-automation"',
                 'gh pr merge "$PR_NUMBER" --squash --delete-branch',
                 '--title "[${ORG_SLUG}] 日次ダイジェスト ${DATE_JST} (${DOW_JP}) - auto"',
                 'git commit -m "chore: ダッシュボード更新 [daily-digest-automation] (${DATE_JST})"',
                 "general-purpose` agent（tech・retail・method）を並列起動")

    def test_todo(self):
        self.has("daily-todo-sync", '- cron: "0 20 * * *"', "group: daily-todo-sync", "cancel-in-progress: false",
                 "      mode:\n", "      dry_run:\n", "      top_n:\n", "--model claude-opus-4-6", "--max-turns 80",
                 "bash .claude/hooks/bootstrap-todo-issues.sh", 'bash .claude/hooks/sync-board.sh "$org"',
                 '--title "chore: WBS & board 自動同期 (${DATE_JST})"', '--label "daily-todo-sync"',
                 'gh pr merge "$PR_NUMBER" --squash --delete-branch')

    def test_the_tracking_issue_is_told_even_after_a_failure(self):
        for name, text in FLOWS.items():
            with self.subTest(name):
                publish = jobs(text)["publish"]
                head = publish[:publish.index("    steps:\n")]
                self.assertIn("!cancelled()", head)
                step = next(s for s in steps(publish) if s.startswith("name: Update tracking issue"))
                self.assertIn("if: always() && !cancelled()", step)
                self.assertIn("contains(needs.*.result, 'failure')", step)
                self.assertIn("contains(needs.*.result, 'cancelled')", step)


if __name__ == "__main__":
    unittest.main()
