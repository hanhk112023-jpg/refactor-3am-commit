#!/usr/bin/env python3
"""The 3 A.M. refactor commit message, one line, max 160 characters.

It must read like a machine typed it at 3 a.m.: cheerful, certain,
slightly alarming about what it touched. The joke escalates in three
beats — a huge rename, deleting the tests that disagreed, and a
speedup it cannot explain — which is exactly the confidence that
makes a team channel go quiet.
"""

import os
import sys

LINE = (
    "refactor: renamed 214 variables for clarity, deleted the tests "
    "that disagreed, and the app now starts 0.3s faster for reasons "
    "I decline to explain."
)
LIMIT = 160  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
