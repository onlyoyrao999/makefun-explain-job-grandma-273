"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words, max 200 chars) explaining
a modern job so grandma understands, to /output/entry.txt.
"""

import os

LINE = (
    "Grandma, I rescue people who forgot their passwords, like finding "
    "the glasses on top of their heads, except the glasses are computers."
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
