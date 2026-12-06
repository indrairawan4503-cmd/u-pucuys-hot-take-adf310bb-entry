#!/usr/bin/env python3
"""Hot Take entry (variant A): code review is now rubber-stamp theatre.

Writes one unhedged hot-take sentence about AI coding agents to
/output/entry.txt (and, best effort, to entry.txt next to this file).
Deterministic, no network, no secrets, exit 0.
"""

import os

LINE = "Code review is theatre now: AI coding agents write pull-request diffs faster than any human can read them, so clicking Approve is a reflex, not a judgement, and every merge is a leap of faith."


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
