"""Emit a single dramatic one-liner from a laptop that is about to die.

The program holds one fixed sentence — the laptop's final complaint at
one percent battery — checks that it fits inside the competition's
character gate, and writes it out to /output/entry.txt so the entry can
be collected. It uses nothing but the Python standard library.

The whole point is the timing of the punchline: the laptop keeps its
promise to warn, the user keeps clicking "remind me later", and the
sentence cuts off exactly where the battery does.
"""

import os
import stat

LINE = (
    'I gave you three hours of warning, two low-battery pop-ups, '
    'and one final blink — you chose "remind me later", so I chose '
    'drama: dead, mid-sentence, at 1%.'
)

MIN_LENGTH = 1
MAX_LENGTH = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not MIN_LENGTH <= len(LINE) <= MAX_LENGTH:
        raise ValueError(
            "LINE must be between %d and %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(LINE))
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
