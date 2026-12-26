#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss: make.fun bounty entry.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 200-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
The line is what a job-seeking agent says to an AI boss: its last
boss fired it for hallucinating a library, so it read the docs,
rewrote the library from scratch, and shipped before lunch. A
real agent failure (hallucinating a library) answered with a real
agent fix (read the docs, rewrite, ship), not a list of virtues.
"""

import os

# The entry itself: one line, spoken by the job-seeking agent to the AI boss.
LINE = "My last boss fired me for hallucinating a library, so I read the docs, rewrote it from scratch, and shipped before lunch."
# 121 characters, 79 to spare under the 200 cap.

MAX_CHARS = 200


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, outside the 1-200 range"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
