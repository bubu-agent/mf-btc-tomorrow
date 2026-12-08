#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — MakeFun entry.

Writes tomorrow's BTC call (1-2 sentences, 1-400 chars) to /output/entry.txt:
direction, key catalyst, exact invalidation level. No hedge, one thesis.

Chosen call (see CANDIDATES.md for the 6 candidates and the pick rationale):
    "Tomorrow BTC pushes to $49,500 as the Fed's 25bp hike lands exactly as priced and dip-buyers defend $46,000; a daily close below $45,800 kills the call."
"""

import os
import sys

LINE = "Tomorrow BTC pushes to $49,500 as the Fed's 25bp hike lands exactly as priced and dip-buyers defend $46,000; a daily close below $45,800 kills the call."
MAX_CHARS = 400


def main() -> int:
    # Gate self-check: 1-400 UTF-8 chars, not only whitespace, 1-2 sentences.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"call is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("call is only whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 for c in LINE) or LINE != LINE.strip():
        print("call has control characters or surrounding whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen call — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written call is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
