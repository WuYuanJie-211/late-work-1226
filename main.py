#!/usr/bin/env python3
"""Interviewing My Own Replacement — one-line excuse for being late to work.

Assembles the entry from its clause parts, checks the competition gate
(single line, 1-140 characters), and writes it to /output/entry.txt
with no trailing newline.
"""

import os

# The excuse is built from three beats: where he parked, where he walked,
# and the meeting that swallowed his morning. The last beat carries the
# punchline and the closing full stop.
BEATS = (
    "I'm late because I parked in the guest lot",
    "walked past the reception desk",
    "got roped into interviewing my own replacement.",
)

MIN_CHARS = 1
MAX_CHARS = 140


def build_entry():
    """Join the beats: commas between, 'and' before the final beat."""
    head, last = BEATS[:-1], BEATS[-1]
    return ", ".join(head) + ", and " + last


def validate(entry):
    """Enforce the full gate, not just length.

    The entry must be a single line of 1-140 characters, with no leading
    or trailing whitespace and no embedded line breaks, and it must be
    cleanly encodable as UTF-8 for the output file.
    """
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry length out of gate: %d" % len(entry))
    if entry != entry.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry is not a single line")
    entry.encode("utf-8")  # raises if not encodable
    return entry


def main():
    entry = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
