"""AI の段の数を数える道具の試験。記録の形が変わっても落ちず、段も止めないこと。"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).with_name("ai-run-summary.py")
USE = {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read"}]}}
END = {"type": "result", "num_turns": 7, "duration_ms": 61000, "total_cost_usd": 1.5}


def run(record):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "record.json"
        p.write_text(record if isinstance(record, str) else json.dumps(record), encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k != "GITHUB_STEP_SUMMARY"}
        return subprocess.run([sys.executable, "-B", str(TOOL), str(p)], capture_output=True, text=True, env=env)


class Summary(unittest.TestCase):
    def test_counts_even_when_a_message_is_plain_text(self):
        r = run([{"type": "system", "message": "文だけの記録"}, USE, END])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| Read | 1 |", r.stdout)
        self.assertIn("7 ターン、61 秒、1.50 ドル分", r.stdout)

    def test_any_shape_ends_with_zero_and_never_shows_the_content(self):
        odd = ["秘密の文", 3, None, True, [], ["秘密の文"], {}, {"a": "秘密の文"}]
        for where in ("whole", "line", "message", "content", "block", "name", "input", "url", "denials", "denial", "cost", "time"):
            for x in odd:
                block = {"type": "tool_use", "name": "WebFetch", "input": {"url": "https://zenn.dev/"}}
                line, end, whole = {"type": "assistant", "message": {"content": [block]}}, dict(END), None
                if where == "message": line["message"] = x
                if where == "content": line["message"] = {"content": x}
                if where == "block": line["message"] = {"content": [x]}
                if where == "name": block["name"] = x
                if where == "input": block["input"] = x
                if where == "url": block["input"] = {"url": x}
                if where == "denials": end["permission_denials"] = x
                if where == "denial": end["permission_denials"] = [x]
                if where == "cost": end["total_cost_usd"] = x
                if where == "time": end["duration_ms"] = x
                whole = x if where == "whole" else [x if where == "line" else line, USE, end]
                with self.subTest(where=where, x=x):
                    r = run(whole)
                    self.assertEqual(r.returncode, 0, r.stderr[-300:])
                    self.assertNotIn("Traceback", r.stderr)
                    self.assertNotIn("秘密の文", r.stdout + r.stderr)

    def test_a_broken_file_is_told(self):
        r = run("{")
        self.assertEqual(r.returncode, 0)
        self.assertIn("::warning::", r.stdout)


if __name__ == "__main__":
    unittest.main()
