"""Write the make.fun The One Percent Excuse entry to /output/entry.txt

Deterministic, offline, no randomness: the text is a constant.
The gate requires 1 to 200 characters of UTF-8 text, so guard the
length before writing anything.
"""

import os

LINE = 'I gave you three hours of warning, two low-battery pop-ups, and one final blink — you chose “remind me later”, so I chose drama: dead, mid-sentence, at 1%.'

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects /output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
