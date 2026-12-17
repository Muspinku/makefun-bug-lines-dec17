#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Writes one bug-report subject line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
The reporter in the line is unmistakably the one at fault: he has
been uploading weekly photos of a plastic fern to a plant app,
to impress his mother -- who is a botanist.
"""

import os
import sys

# The line is assembled from its beats so each comic element the
# judge brief asks for is explicit and checked below: a subject
# line frame, an odd exact number, a repeated ritual, a concrete
# brand-world object, a motive, and a final-word turn.
BEATS = (
    "Bug: Plant app says my fern is thriving",
    "after 9 weekly photos",
    "of the same plastic IKEA fern",
    "I bought to impress my mother,",
    "a botanist",
)

ENTRY = " ".join(BEATS)

# Phrases that would make the line a stock computer joke or echo
# the example in the rules; the entry must contain none of them.
STOCK_PHRASES = (
    "wifi password",
    "caps lock",
    "delete prod",
    "works on my machine",
    "turned it off",
    "cat on the keyboard",
    "coffee",
    "user error",
)


def validate(entry):
    """Check the gate (1-200 UTF-8 chars, one line) and the beats."""
    problems = []
    if not 1 <= len(entry) <= 200:
        problems.append("length %d outside 1-200" % len(entry))
    if entry != entry.strip() or not entry.strip():
        problems.append("entry is blank or padded")
    if "\n" in entry or "\r" in entry:
        problems.append("entry is not a single line")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    if not entry.startswith("Bug: "):
        problems.append("missing bug-report subject-line frame")
    for beat in BEATS:
        if beat not in entry:
            problems.append("missing beat: %r" % beat)
    if not entry.endswith("a botanist"):
        problems.append("final-word turn is not last")
    lowered = entry.lower()
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            problems.append("stock phrase present: %r" % phrase)
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), out_path))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
