#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

The program writes exactly one sentence to /output/entry.txt: a
restaurant review of the Moon from a diner who has just eaten there.
The sentence is kept as a single constant so the output can never
drift into extra words, a second sentence, or more than 240 chars.
The sentence below is 231 characters, one sentence, one period.
"""

import os

ENTRY = "No air, so nothing smells and the regolith risotto crunches like gravel, yet Earth hangs overhead like a chandelier and the bill — three moon rocks, weighed twice in one-sixth gravity — and I would pay it again for the window seat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
