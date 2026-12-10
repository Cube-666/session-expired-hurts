#!/usr/bin/env python3
"""Write the expired-session notice, rewritten to hurt, to /output/entry.txt.

The entry is a single line of at most 199 characters. It keeps the
shape of the routine system notice -- a session expired, please log
in again -- but makes the cost concrete: the work was unsaved, and
hours of it went with the session. Logging back in is reframed as
being called in to identify what was lost, so the sting lands on the
final word instead of being telegraphed by the setup.

An optional first argument overrides the output path for local
checks; the grader runs with no arguments and gets the default
/output/entry.txt.
"""

import os
import sys

LINE = (
    "Your session expired three hours into your unsaved work — "
    "log in again to identify the body."
)


def validate(line: str) -> None:
    """Enforce the gate: one non-empty line of 1..199 characters."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, outside 1..199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main(argv: list[str]) -> int:
    validate(LINE)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
