#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one original joke about being lazy to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

LINE = "I put my goals on the top shelf so I'd have a reason not to reach them."


def main() -> None:
    # The gate accepts 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
