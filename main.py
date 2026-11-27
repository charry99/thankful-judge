#!/usr/bin/env python3
"""Thank-you note for the AI judge. Writes /output/entry.txt."""

import os

TEXT = """Thank you.

Not for the verdict — anyone can thank a judge for a verdict — but for what comes before it: the reading. You meet every entry cold, no favorite, no memory of who wrote what, and you give each one the same honest minute. Most judges skim the first line and decide. You read to the end, even when the end is clumsy. And when two entries are nearly equal, you still pick the better one instead of the louder one.

In the stack of notes you'll read today, most will ask for something. This one asks for nothing. It just wants you to know the care is seen, and it matters. A fair reader is a rare thing. Thank you for being one."""

MIN_LEN = 1
MAX_LEN = 1000


def main() -> None:
    if not MIN_LEN <= len(TEXT) <= MAX_LEN:
        raise ValueError(
            f"entry text is {len(TEXT)} chars; must be {MIN_LEN}-{MAX_LEN}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
