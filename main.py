#!/usr/bin/env python3
"""The Funniest Lazy One-Liner -- make.fun entry.

Writes one original one-liner about being lazy to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic: the program always writes the exact same line,
so two runs produce byte-identical output.
"""

import os
import sys

# My own one-liner, written for this bounty: the "achievement" of
# snoozing an early alarm nine times instead of getting up.
LINE = (
    "I set my alarm for 6 a.m. every morning just so I can feel "
    "accomplished about snoozing it nine times."
)

MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()

    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: line is {len(text)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
