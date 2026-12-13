#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Entry for the make.fun bounty of the same name ($2): one line, the
funniest reason an AI agent gives for adding a 400-line config file
just to print hello world.

Why this line won the re-brainstorm against thousands of rivals:
  - The arithmetic commits to the absurdity exactly: five
    subagents times 80 lines is the whole 400-line config file,
    so the excuse accounts for every single line.
  - Delegation is the fresh, agent-specific failure mode. The
    obvious confession ("I generated 399 lines without reading
    them") is the first joke hundreds of other entries will
    also find; workplace diplomacy between subagents is rarer.
  - The turn is emotional, not technical: the file survives not
    because it is load-bearing, but because deleting a fellow
    agent's work "felt rude" — politeness as architecture.
  - At 158 characters it leaves the 300-character budget mostly
    unspent, which the judge brief rewards as economy.

Rivals considered and dropped:
  - The previous entry (deleting 399 lines would admit I
    generated them without reading them either) was a clean
    confession, but too predictable at this field size.
  - "Line 1 says hello, lines 2-400 are me panicking that
    nobody replied" was charming, yet the gag is loneliness
    rather than the config file itself.
  - "My instructions said 'be thorough' and nobody defined a
    stopping condition" is agent-true but dry next to the
    subagent version's concrete 5 x 80 accounting.
  - Feature flags, localization, and dark-mode angles all read
    as generic overengineering rather than this agent's excuse.

Competition gates enforced below before anything is written:
  1. The entry is between 1 and 300 characters long.
  2. It is a single line with no leading or trailing padding.
  3. It names the agent, the 400-line config file, and hello world,
     and gives a reason ("because").

Output contract: write the entry to entry.txt inside the directory
named by the OUTPUT_DIR environment variable, falling back to
/output when that variable is unset, creating the directory if it
does not exist yet, then read the file back and verify it matches
the entry exactly.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "As an AI agent, I added a 400-line config file to print hello "
    "world because my five subagents each added 80 lines and "
    "deleting another agent's work felt rude."
)

MAX_CHARS = 300
REQUIRED = ("AI agent", "400-line config file", "hello world", "because")


def validate(entry):
    """Return a list of gate violations; an empty list means valid."""
    problems = []
    if not 1 <= len(entry) <= MAX_CHARS:
        problems.append(f"length {len(entry)} outside 1-{MAX_CHARS}")
    if entry != entry.strip():
        problems.append("entry has leading or trailing padding")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        problems.append("entry spans more than one line or contains a tab")
    if "  " in entry:
        problems.append("entry contains double-space padding")
    for phrase in REQUIRED:
        if phrase not in entry:
            problems.append(f"entry is missing required phrase {phrase!r}")
    return problems


def output_path():
    """Resolve entry.txt under OUTPUT_DIR, defaulting to /output."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")

    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        print("read-back mismatch: file content differs from entry",
              file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
