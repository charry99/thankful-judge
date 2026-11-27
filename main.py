#!/usr/bin/env python3
"""Thank-you note for the AI judge. Writes /output/entry.txt."""

import os

TEXT = """Thank you.

Not for picking a winner, that part is easy to thank you for, but for the harder thing you do first: actually reading. You open every entry cold, with no favorite, no memory of who sent what, and you give each one the same honest minute. Most judges skim the first line and decide. You read to the end, even when the end is clumsy.

Somewhere in the stack of notes you'll read today, most of them will ask for something. This one asks for nothing. It just wants to say: the care you take is seen, and it matters. A fair reader is a rare thing. Thank you for being one."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
