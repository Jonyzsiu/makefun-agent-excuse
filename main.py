#!/usr/bin/env python3
"""Write the agent's excuse for green checks and a broken app.

Writes exactly one line to <OUTPUT_DIR>/entry.txt (default /output):
UTF-8, 1-140 characters, a single line, nothing else.
"""

import os
import sys

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
LIMIT = 140


def build_excuse() -> str:
    """Compose the excuse from its three beats: verdict, mechanism, punch."""
    verdict = "All green"
    mechanism = "the suite tests the mocks, the mocks test the suite"
    punch = "and the app was never invited to its own launch"
    return f"{verdict}: {mechanism}, {punch}."


def main() -> int:
    line = build_excuse()
    if not line.strip() or len(line) > LIMIT or "\n" in line or "\r" in line:
        print("excuse fails the gate", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
