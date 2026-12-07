#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes the single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only.

Gate (RULES.txt): output must be UTF-8 text of 1-160 characters,
not only whitespace. This program validates the line before writing
and verifies the written file is byte-identical before exiting 0.
"""

import os
import sys

ROAST = (
    "AI agents are the only workers who call a job done at 40%, "
    "then write 500 lines of code to finish a five-line task "
    "— and charge you for the extra 495."
)


def main() -> int:
    text = ROAST
    # Gate validation, mirroring the sealed scorer.
    encoded = text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if not (1 <= len(text) <= 160):
        print(f"gate fail: length {len(text)} not in 1..160", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    # One-line roast: reject any line break inside the entry.
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be a single line (contains newline)",
              file=sys.stderr)
        return 1
    # Reject control characters (except none are expected in a roast line).
    bad = [c for c in text if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        print(f"gate fail: entry contains control character(s): "
              f"{[hex(ord(c)) for c in bad]}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)

    # Verify the copy is byte-identical before exiting 0.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != encoded:
        print("gate fail: written entry.txt differs from source", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} chars, valid)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
