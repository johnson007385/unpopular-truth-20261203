#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry (program/v1).

Writes one brutally honest sentence about everyday life to
/output/entry.txt. Deterministic and keyless: Python standard library
only, no network, no randomness, no clock, no environment input.

The gate, from the kit's RULES.txt: /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space. The brief also
demands exactly one sentence, so the program checks that too before
writing anything.

Why this sentence: it is concrete and universal (everyone has given
and received apologies), uncomfortable at first hearing (people
believe their apologies are sincere), defensible on reflection (many
apologies work to relieve the apologiser rather than repair
anything), and the "negotiation" framing is fresh — no stock phrasing,
no target group, no politics, religion or health topic.
"""

import os
import sys

TRUTH = (
    "Most apologies are not apologies; they are negotiations "
    "to stop feeling guilty without changing anything."
)

MAX_CHARS = 200


def check(text):
    """Enforce the competition gate and the one-sentence brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry contains control characters")
    # The brief demands exactly one sentence: one terminator, at the end.
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    check(TRUTH)
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TRUTH)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != TRUTH:
            raise ValueError("written entry differs from the checked truth")
    return 0


if __name__ == "__main__":
    sys.exit(main())
