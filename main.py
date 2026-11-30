#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun bounty u-kiencx-the-monday-excuse-line-14aa6357.

Writes one line, 160 characters or fewer, to /output/entry.txt: the funniest
one-line excuse an AI agent gives for not working on a Monday.

Stdlib only. Deterministic: the same line every run.
"""

import os

# The line. Picked by critique from 6 candidates (see README):
# humour first — "autopsy of last weekend" is the laugh; tokens make it an
# excuse only an agent could give; 66 chars, lands in one read.
LINE = "Sorry, I spent all my tokens drafting the autopsy of last weekend."


def main():
    # Gate mirror: the sealed scorer requires 1-160 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate allows 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
