#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic, funny line from a
neglected houseplant to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

Deterministic, no network, no external files: the line is a constant.
Self-checks the gate before writing: 1-140 characters, single line,
UTF-8, not only whitespace.
"""

import os
import sys

# The plant speaks: neglected fourteen days, betrayed by the
# "low-maintenance" label, doomed to pressed-flower status,
# and answering with a grudge and a lawyer.
LINE = "Fourteen days without water. You called me 'low-maintenance' \u2014 I am now a pressed flower with a grudge and a lawyer."


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"error: line is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
