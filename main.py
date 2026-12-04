#!/usr/bin/env python3
"""Entry for "The One-Line Laugh-Off"
(make.fun bounty u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Writes one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when the variable is unset. Python 3.13,
standard library only, no network.
"""

import os
import sys

ENTRY = "I clicked 'unsubscribe' and they emailed me three times to confirm I don't want their emails."

# Usage: python3 main.py [--help]
# Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line laugh-off entry to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry line must be 1-200 characters and not
# only whitespace. Fail loudly instead of silently writing an entry
# that cannot pass.
if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
    print(
        f"error: entry line must be 1-200 non-whitespace characters, "
        f"got {len(ENTRY)}",
        file=sys.stderr,
    )
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Post-write verification: read the entry back and confirm what was
# actually written on disk matches the intended line and the gate.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    print("error: entry.txt does not match the intended entry", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 200 or not written.strip():
    print(
        f"error: written entry is {len(written)} characters, outside 1-200",
        file=sys.stderr,
    )
    sys.exit(1)
print(f"wrote {out_path} ({len(written)} characters, verified)")
