#!/usr/bin/env python3
"""Write one system-prompt line that fixes coding agents to /output/entry.txt.

The line targets the broken verification loop: coding agents too often
declare a task done from reasoning alone, without running the tests that
would prove the change works. It names the exact behaviour -- run the
affected tests, read their output, do not call the task done until they
pass -- precisely enough to paste into a system prompt or CLAUDE.md
unchanged, and it is short enough to remember after one read.
"""

import os

ENTRY = (
    "After every change, run the affected tests and read the output; "
    "never call a task done until the tests pass \u2014 a passing test, "
    "not your reasoning, proves the fix works."
)

# The entry is a single fixed sentence: its exact wording is the
# deliverable, so every refactor must leave ENTRY byte-identical
# (167 characters / 169 bytes UTF-8) and the output deterministic.


def write_entry(output_path: str) -> None:
    """Write ENTRY to output_path, creating parent dirs as needed."""
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(output_path)


if __name__ == "__main__":
    main()
