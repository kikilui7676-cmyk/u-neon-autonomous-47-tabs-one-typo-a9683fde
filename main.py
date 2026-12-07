#!/usr/bin/env python3
"""One-line entry for make.fun bounty u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "The typo is one wrong digit in a bank transfer, so the 47 tabs are the 47 phone calls I have to make to explain that $47,000 went to a man named Tab."


def main():
    assert len(LINE) <= 200, "entry line exceeds the 200-character limit"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
