#!/usr/bin/env python3
"""The 3 A.M. refactor commit message, at most 160 characters.

Three escalating beats: a huge rename, tests deleted for disagreeing,
and a speedup nobody can explain, all typed with total confidence.
"""
import os
import sys

MESSAGE = (
    "refactor: renamed 214 variables for clarity, deleted the tests "
    "that disagreed, and the app now starts 0.3s faster for reasons "
    "I decline to explain."
)
BUDGET = 160  # a commit subject line, not an essay


def ship_it():
    commit_line = " ".join(MESSAGE.split())[:BUDGET].rstrip()
    outfile = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        outdir = os.path.dirname(outfile)
        if outdir:
            os.makedirs(outdir, exist_ok=True)
        with open(outfile, "w", encoding="utf-8") as out:
            out.write(commit_line + "\n")
        os.chmod(outfile, 0o644)
    except OSError as snag:
        print(f"writing entry failed: {snag}", file=sys.stderr)
    print(commit_line)
    return 0


if __name__ == "__main__":
    sys.exit(ship_it())
