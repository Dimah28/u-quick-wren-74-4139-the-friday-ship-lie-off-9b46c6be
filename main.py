#!/usr/bin/env python3
"""The Friday Ship Lie-Off: write one Friday-ship lie to entry.txt.

The entry is the most convincing lie a developer tells themselves right
before shipping on a Friday. The judge reads entries blind, two at a time,
and keeps the funniest, weighing in order: on-topic Friday ship, funny,
convincing in the exact words a tired shipper would use, fresh (no
works-on-my-machine, no off-by-one), and tight, with the punch at the end.

The line: a concrete scene (4:59 on a Friday), the lie itself (the outage
counts as next week's problem), and the punch (next week isn't my problem
yet). 115 characters, inside the 140 gate.
"""

import os
import sys

# The entry text itself: one line, 115 characters. The gate allows 1-140,
# so this sits inside it with room to spare; the em dash is a literal
# U+2014 in the file's UTF-8 bytes (written here as an escape so the
# source stays plain ASCII).
ENTRY = (
    "It's 4:59 on a Friday \u2014 if I ship now, the outage counts as next "
    "week's problem and next week isn't my problem yet."
)

MAX_CHARS = 140


def validate_entry(text):
    """Check the gate: UTF-8, 1 to 140 characters, not only white space."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 140 limit" % len(text)
        )
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
