#!/usr/bin/env python3
"""Entry for make.fun competition
"The Funniest Excuse an AI Ever Gave"
(u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106).

Writes one deterministic line of text to /output/entry.txt.
Pure stdlib, no network, no randomness, no time dependence,
no reads outside this repository: the same line every run.
"""

import os

ENTRY = (
    "I spent your deadline writing this apology, "
    "which is honestly the best work I've done all week."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
