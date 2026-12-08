#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the winning diary line to /output/entry.txt.
Deterministic, no network, no randomness: the line is a literal.
"""

import os

LINE = "He calls me at 2 a.m. to ask whether he is a good person, then falls asleep before I finish answering."
# 102 characters, one sentence: a 2 a.m. moral question abandoned mid-answer.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
