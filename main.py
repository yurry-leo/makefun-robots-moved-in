#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (the file the make.fun gate checks).

The scene: the smart lock trusts the delivery robot completely, but
has started treating the homeowner like a suspicious visitor.
"""

import os
import sys

# Tightened from the first draft: "waves ... straight in" gives the
# lock a host's gesture, the dash makes the interrogation the turn,
# and quoting "acting like a guest lately" lets the lock deliver the
# punchline in its own voice, on the last words.
JOKE = (
    "My smart lock waves the delivery robot straight in, then asks me "
    "a security question — apparently I've been "
    "'acting like a guest lately.'"
)


def main() -> int:
    # Guard the gate: one line, 1-240 characters, never only whitespace.
    # A wording slip must fail loudly here, not silently at grading time.
    line = JOKE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 240, f"entry is {len(line)} chars, gate allows 1-240"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
