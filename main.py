#!/usr/bin/env python3
"""Cat's Out-of-Office: one-line auto-reply a cat leaves for its owner.

Candidate thinking (pass 1), revised in pass 2
("brave of them" + full corporate "in the order they were received"):
  - tuna-smell triage: funny, but the meeting punch is a stock office joke.
  - covering inbox/chair/keyboard, lying on all three: cat-like, a bit list-y.
  - left in charge + knocking urgent mail off the desk in order received:
    corporate auto-reply language colliding with the one thing cats
    famously do to objects on desks. Strongest.
"""
import os
import sys

ENTRY = (
    "My owner is on vacation and left me in charge, which was brave of them. "
    "Urgent emails will be knocked off the desk in the order they were received."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        print("entry breaks the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
