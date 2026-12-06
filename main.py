#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes one line -- the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

The joke is earnest machine arithmetic: 26 tabs, one per letter of the
alphabet, plus 21 more for the typo's feelings, which then escalates
into personification (feelings, then a lawyer).
"""

import os
import sys

LINE = (
    "One tab per letter of the alphabet, plus 21 for the typo's feelings. "
    "It has feelings now. It has a lawyer."
)

# The sealed gate wants 1-200 characters of UTF-8 on a single line.
assert "\n" not in LINE and 1 <= len(LINE) <= 200, "entry line violates the gate"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
