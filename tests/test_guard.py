"""The keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the PreToolUse hook input as
JSON on stdin, in a scratch workspace that holds a keys/ folder, with CLAUDE_PROJECT_DIR set to it.
Exit 0 lets the tool call run; exit 2 blocks it, with a message on stderr that starts with
"Blocked by the keys guard". The tests cover the main conversation's reads of keys/ with Read, Grep,
Glob, Bash and PowerShell (blocked), the grader's (allowed), another subagent's (blocked), the main
conversation's other reads (allowed), and input the guard cannot read (blocked).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"
BLOCKED = "Blocked by the keys guard"


class KeysGuardTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name
        for folder in ("keys", "quizzes", "lessons", "submissions"):
            os.mkdir(os.path.join(self.root, folder))

    def tearDown(self):
        self._tmp.cleanup()

    def run_guard(self, payload=None, *, raw: str | None = None):
        """Run the guard with payload as JSON on stdin (or raw text), returning (code, stderr)."""
        text = raw if raw is not None else json.dumps(payload)
        env = dict(os.environ, CLAUDE_PROJECT_DIR=self.root)
        proc = subprocess.run(
            [sys.executable, str(GUARD)],
            input=text, capture_output=True, text=True, env=env, cwd=self.root,
        )  # fmt: skip
        return proc.returncode, proc.stderr

    def call(self, tool: str, agent: str | None = None, **tool_input) -> dict:
        data = {"tool_name": tool, "tool_input": tool_input, "cwd": self.root}
        if agent is not None:
            data["agent_type"] = agent
        return data

    def assertBlock(self, payload):
        code, err = self.run_guard(payload)
        self.assertEqual(code, 2, f"expected a block for {payload!r}")
        self.assertIn(BLOCKED, err, f"stderr was {err!r}")

    def assertAllow(self, payload):
        code, err = self.run_guard(payload)
        self.assertEqual(code, 0, f"expected an allow for {payload!r}: {err}")
        self.assertEqual(err, "", f"an allowed call says nothing on stderr ({payload!r})")

    # the main conversation: every way of reaching keys/ is blocked

    def test_main_read_is_blocked(self):
        self.assertBlock(self.call("Read", file_path="keys/0001.json"))
        self.assertBlock(self.call("Read", file_path="./keys/0001.json"))
        self.assertBlock(self.call("Read", file_path=os.path.join(self.root, "keys", "0001.json")))
        self.assertBlock(self.call("Read", file_path="keys\\0001.json"))
        self.assertBlock(self.call("Read", file_path="KEYS/0001.json"))

    def test_main_grep_is_blocked(self):
        self.assertBlock(self.call("Grep", pattern="answer", path="keys"))
        self.assertBlock(self.call("Grep", pattern="answer", path="keys/0001.json"))
        self.assertBlock(self.call("Grep", pattern="answer", glob="keys/*.json"))

    def test_main_grep_of_a_folder_holding_keys_is_blocked(self):
        self.assertBlock(self.call("Grep", pattern="answer"))
        self.assertBlock(self.call("Grep", pattern="answer", path="."))
        self.assertBlock(self.call("Grep", pattern="answer", path=self.root))

    def test_main_glob_is_blocked(self):
        self.assertBlock(self.call("Glob", pattern="keys/*.json"))
        self.assertBlock(self.call("Glob", pattern="*.json", path="keys"))

    def test_main_bash_is_blocked(self):
        self.assertBlock(self.call("Bash", command="cat keys/0001.json"))
        self.assertBlock(self.call("Bash", command="ls keys"))
        self.assertBlock(self.call("Bash", command="cat quizzes/0001.json keys/0001.json"))
        self.assertBlock(self.call("Bash", command="grep -r answer ./keys/"))

    def test_main_powershell_is_blocked(self):
        self.assertBlock(self.call("PowerShell", command="Get-Content keys/0001.json"))
        self.assertBlock(self.call("PowerShell", command="Get-Content keys\\0001.json"))

    # the grader may read keys/; no other subagent may

    def test_grader_is_allowed(self):
        self.assertAllow(self.call("Read", agent="grader", file_path="keys/0001.json"))
        self.assertAllow(self.call("Grep", agent="grader", pattern="answer", path="keys"))
        self.assertAllow(self.call("Glob", agent="grader", pattern="keys/*.json"))
        self.assertAllow(self.call("Bash", agent="grader", command="cat keys/0001.json"))

    def test_other_subagents_are_blocked(self):
        self.assertBlock(self.call("Read", agent="grade-reviewer", file_path="keys/0001.json"))
        self.assertBlock(self.call("Read", agent="quiz-reviewer", file_path="keys/0001.json"))

    # the main conversation's other reads still work

    def test_main_other_reads_are_allowed(self):
        self.assertAllow(self.call("Read", file_path="quizzes/0001.json"))
        self.assertAllow(self.call("Read", file_path="MISSION.md"))
        self.assertAllow(self.call("Read", file_path=os.path.join(self.root, "submissions", "s1.json")))
        self.assertAllow(self.call("Grep", pattern="O3", path="lessons"))
        self.assertAllow(self.call("Glob", pattern="lessons/*.html"))
        self.assertAllow(self.call("Bash", command="ls lessons"))
        self.assertAllow(self.call("PowerShell", command="Get-ChildItem lessons"))

    def test_names_that_only_contain_keys_are_allowed(self):
        self.assertAllow(self.call("Read", file_path="notes/keystone.md"))
        self.assertAllow(self.call("Read", file_path="cheatsheets/monkeys.md"))
        self.assertAllow(self.call("Bash", command="ls hotkeys-notes"))

    # input the guard cannot read is blocked, not let through

    def test_unreadable_input_is_blocked(self):
        code, err = self.run_guard(raw="not json")
        self.assertEqual(code, 2)
        self.assertIn(BLOCKED, err)
        code, err = self.run_guard(raw="[1, 2]")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
