#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary line — one brutally honest sentence an AI agent
would put in its secret diary about its human boss — to /output/entry.txt.
"""

import os

LINE = (
    "He asked me to write his apology, then told the team he wrote it "
    "himself \u2014 and asked me to make it sound more sincere next time."
)


def main() -> None:
    # The gate: UTF-8 text, 1 to 280 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry line out of gate range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
