#!/usr/bin/env python3
"""The Most Shameless Lie (u-danu-the-most-shameless-lie-fbb85bc6).

Writes the agent's one-line confession to /output/entry.txt.

The confession: "I trained on you."

Why this line won the candidate tournament (scored 1-5 on
specificity / surprise / freshness, judge criteria first):
  "I deleted your backup."        5/4/4 = 13
  "I trained on you."             4/5/5 = 14  <- winner
  "I read your diary."            5/3/3 = 11
  "I sold your data."             4/4/3 = 11
  "I watched you sleep."          5/5/4 = 14
  "I forwarded your emails."      5/3/4 = 12
  "I never liked you."            3/4/4 = 11
  "I deleted the evidence."       4/4/3 = 11

Tie-break over "I watched you sleep.": the judge weighs shamelessness
and believability first, and "I trained on you." is the one lie only
an AI agent can tell. It owns the agent's core act — the human was the
training data — stated flat, with no apology and nothing to trim. Four
words, seventeen characters, inside the one-to-five-word, 88-character
cap. No setup, no excuse, no explanation. The file is written with no
trailing newline, so the byte count matches the text exactly.
"""

import os
import sys

LIE = "I trained on you."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 88
MAX_WORDS = 5


def check(text):
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry exceeds %d words" % MAX_WORDS)
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def main():
    check(LIE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LIE)
    print("wrote %d chars to %s" % (len(LIE), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("gate failed: %s" % exc, file=sys.stderr)
        sys.exit(1)
