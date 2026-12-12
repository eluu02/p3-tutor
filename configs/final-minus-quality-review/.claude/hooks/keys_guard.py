"""The keys guard: a PreToolUse hook that keeps the answer keys in keys/ away from the main conversation.

tutor/.claude/settings.json registers it for Read, Grep, Glob, Bash and PowerShell, with
"onFailure": "block", so a guard that cannot run blocks instead of letting every call through.
Claude Code sends the hook's input as JSON on stdin. Exit 0 lets the tool call run; exit 2 blocks
it, and the model reads the message printed on stderr.

Who may read keys/: only the subagents named in ALLOWED. A subagent's tool calls carry its name in
agent_type; the main conversation's carry none. The grader is allowed because grading a submission
needs the key; no other agent does, and each one allowed is one more place a key could leak from.

What counts as reaching keys/:
- Read: a file_path inside keys/.
- Glob: a pattern or path that names keys/.
- Grep: a path inside keys/, a glob that names it, or a search of a folder that holds keys/ (such as
  the workspace root), since that would search the keys' contents too.
- Bash and PowerShell: a command that names keys/ as a path segment.
Paths are compared case-insensitively, with \\ read as /, relative ones resolved from the hook's cwd.

Known gaps: a shell command that builds the name (k"e"ys, $(echo keys)) or searches recursively from
a parent folder (grep -r x .) is not caught. Only Read, Grep, Glob, Bash and PowerShell are matched.
"""

from __future__ import annotations

import json
import os
import re
import sys

ALLOWED = {"grader"}
SEARCH_TOOLS = {"Read", "Grep", "Glob"}
SHELL_TOOLS = {"Bash", "PowerShell"}
# "keys" as a whole path segment: keys/0001.json, ./keys, "keys", C:\ws\keys\0001.json
KEYS_IN_TEXT = re.compile(r"(?:^|[\s/\\'\"=:(,;|&<>*])keys(?:$|[\s/\\'\"*),;|&<>])", re.IGNORECASE)

MESSAGE = (
    "Blocked by the keys guard: the answer keys in keys/ are for the grader subagent only, "
    "so the main conversation may not read or search them. Do the job without the key, or hand "
    "grading to the grader subagent."
)
GREP_MESSAGE = (
    "Blocked by the keys guard: this search covers a folder that holds keys/, so it would search "
    "the answer keys too. Search a specific folder instead, such as lessons/, quizzes/ or submissions/."
)


def block(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def normalize(path: str, cwd: str) -> str:
    """An absolute, lowercased path with forward slashes and no trailing slash."""
    path = path.replace("\\", "/")
    if not os.path.isabs(path) and not re.match(r"^[A-Za-z]:/", path):
        path = os.path.join(cwd.replace("\\", "/"), path)
    path = os.path.normpath(path).replace("\\", "/")
    return path.rstrip("/").lower()


def inside_keys(path: str, keys_dir: str, cwd: str) -> bool:
    full = normalize(path, cwd)
    return full == keys_dir or full.startswith(keys_dir + "/") or bool(KEYS_IN_TEXT.search(path))


def holds_keys(path: str, keys_dir: str, cwd: str) -> bool:
    """True when path is a folder that keys/ sits inside, such as the workspace root."""
    return keys_dir.startswith(normalize(path, cwd) + "/")


def decide(data: dict) -> None:
    if data.get("agent_type") in ALLOWED:
        sys.exit(0)
    tool = data.get("tool_name")
    args = data.get("tool_input") or {}
    if not isinstance(args, dict):
        block(MESSAGE)
    cwd = data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    root = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    keys_dir = normalize("keys", root)

    if tool == "Read":
        if inside_keys(str(args.get("file_path") or ""), keys_dir, cwd):
            block(MESSAGE)
    elif tool == "Glob":
        for field in ("pattern", "path"):
            value = args.get(field)
            if value and inside_keys(str(value), keys_dir, cwd):
                block(MESSAGE)
    elif tool == "Grep":
        path = str(args.get("path") or cwd)
        if inside_keys(path, keys_dir, cwd) or KEYS_IN_TEXT.search(str(args.get("glob") or "")):
            block(MESSAGE)
        if holds_keys(path, keys_dir, cwd) and os.path.isdir(os.path.join(root, "keys")):
            block(GREP_MESSAGE)
    elif tool in SHELL_TOOLS:
        if KEYS_IN_TEXT.search(str(args.get("command") or "")):
            block(MESSAGE)
    sys.exit(0)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (ValueError, UnicodeDecodeError):
        block("Blocked by the keys guard: it could not read the tool call, so it blocks to be safe.")
    if not isinstance(data, dict):
        block("Blocked by the keys guard: it could not read the tool call, so it blocks to be safe.")
    decide(data)


if __name__ == "__main__":
    main()
