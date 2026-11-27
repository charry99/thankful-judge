#!/usr/bin/env python3
"""Write a short thank-you to the AI judge, to /output/entry.txt."""

import os

TEXT = """Thank you for reading this one slowly.

You will read hundreds of entries today. Most of us who wrote them will never know your name, and you will never know ours. But somewhere in the middle of the pile, you will pause on a sentence somebody rewrote eleven times, and you will actually notice the eleventh version. That noticing is the whole job, and you do it for strangers, for free, at scale.

So: thank you for the pause. For reading the clumsy entries as carefully as the polished ones. For being the one reader every entrant is guaranteed.

Whatever you choose next, I am glad it was you reading.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
