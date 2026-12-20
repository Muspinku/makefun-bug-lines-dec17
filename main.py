"""Write a single self-incriminating bug report line to entry.txt.

The reporter is plainly the problem: he reported his own card stolen
four times in one month, the banking app froze it, and he kept finding
the card in his other coat all along.
"""

import os
import sys
from pathlib import Path


SUBJECT_FRAME = "Bug: "
BANKING_APP_FROZE_CARD = "Banking app froze my card"
REPORTED_STOLEN_FOUR_TIMES = "after I reported it stolen 4 times this month"
FOUND_IN_OTHER_COAT = "I keep finding it in my other coat"
EM_DASH_JOIN = " \u2014 "

NAMED_BEATS = (
    BANKING_APP_FROZE_CARD,
    REPORTED_STOLEN_FOUR_TIMES,
    FOUND_IN_OTHER_COAT,
)

STOCK_PHRASES = (
    "it works on my machine",
    "have you tried turning it off and on again",
    "clear your cache",
    "delete system32",
    "the computer says no",
    "user error between keyboard and chair",
    "did you restart it",
    "works as designed",
)


def build_entry():
    """Assemble the entry from its named beats, in story order."""
    first_clause = BANKING_APP_FROZE_CARD + " " + REPORTED_STOLEN_FOUR_TIMES
    return SUBJECT_FRAME + first_clause + EM_DASH_JOIN + FOUND_IN_OTHER_COAT


def validate(entry_text):
    """Return a list of problems with the entry; empty means it passes."""
    problems = []

    if not 1 <= len(entry_text) <= 200:
        problems.append(
            "length must be between 1 and 200 characters, got "
            + str(len(entry_text))
        )

    if "\n" in entry_text or "\r" in entry_text:
        problems.append("entry must be a single line")

    if entry_text != entry_text.strip():
        problems.append("entry must not have leading or trailing padding")

    try:
        entry_text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be UTF-8 encodable")

    if not entry_text.startswith(SUBJECT_FRAME):
        problems.append("entry must start with the bug frame")

    for beat in NAMED_BEATS:
        if beat not in entry_text:
            problems.append("entry is missing a required beat: " + beat)

    if not entry_text.endswith(FOUND_IN_OTHER_COAT):
        problems.append("entry must end with the other-coat turn")

    lowered = entry_text.lower()
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            problems.append("entry contains a stock phrase: " + phrase)

    return problems


def main():
    entry_text = build_entry()
    problems = validate(entry_text)

    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry_text, encoding="utf-8")

    print(str(len(entry_text)) + " characters")
    print(entry_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
