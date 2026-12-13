"""Funniest one-line review of being human, round 6.

Round 5 jumped to 457/4909 (~54% win rate) when the entry dropped
product metaphors for one small physical scene: a bodily mishap, a
repeat beat that makes it worse, and a dry reviewer's verdict that
forgives the body anyway. Rounds 3 and 4, built on subscription and
manual angles, plateaued near 30%. This round keeps the winning
shape and changes only the mishap, so the gag is fresh while the
voice stays the one judges rewarded.

Three original candidates were drafted for this round:

1. "Four stars: stubbed my little toe at 6am, limped wide around
   the bed all day, then stubbed the same toe at midnight
   - ten toes, one repeat offender, would walk again."
   (with an em dash before the count)
   CHOSEN. Two timed beats a full day apart, the careful limping
   in between proving the lesson was learned and then ignored,
   and a courtroom-flavoured verdict ("one repeat offender")
   that blames one toe out of ten. Instantly visual, no setup
   needed, and the repeat is the escalation.

2. "Four stars: sat cross-legged for one whole film, stood up on
   a leg that had clocked out, and hopped to the kitchen holding
   the wall - two legs, one employee, would sit again."
   Rejected: the dead-leg hop is warm and specific, but "clocked
   out" and "one employee" smuggle the workplace metaphor back
   in, and the scene needs three clauses of staging before the
   verdict lands.

3. "Four stars: hiccupped through my own wedding toast, paused
   for water, then hiccupped the word forever in two halves -
   one diaphragm, no sense of occasion, would toast again."
   Rejected: the split "forever" is a neat twist, but a wedding
   toast is a rarer scene than a stubbed toe, so fewer judges
   feel it in their own body, and "no sense of occasion" explains
   the joke instead of adding a second one.

The program below is deterministic and uses only the standard
library. It guards the chosen line's shape, prints it, and writes
it to entry.txt for the grader.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Four stars: stubbed my little toe at 6am, limped wide around "
    "the bed all day, then stubbed the same toe at midnight "
    "\u2014 ten toes, one repeat offender, would walk again."
)

# Pinned measurements of the chosen line (166 chars, 31 words).
PIN_CHARS = 166
PIN_WORDS = 31
PIN_BYTES = 168
PIN_SHA256 = (
    "5daad3dd139a7762bb797a296b78566f0e46e3a5195c70cf572260e8c06ad62d"
)

# The joke's beats, in the order they must land.
BEATS = [
    "Four stars:",
    "stubbed my little toe at 6am",
    "limped wide around the bed all day",
    "stubbed the same toe at midnight",
    "ten toes, one repeat offender",
    "would walk again.",
]

# Frames from earlier rounds and near neighbours: keep them out.
FORBIDDEN = [
    "subscription",
    "manual",
    "planner",
    "cheek",
    "teeth",
    "chewing",
    "snack",
    "being human is",
]


def guard(entry):
    """Raise AssertionError if the entry drifts from its shape."""
    assert entry and entry == entry.strip()
    assert "\n" not in entry and "\r" not in entry
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "!" not in entry and "?" not in entry
    assert len(entry) == PIN_CHARS, len(entry)
    assert len(entry) < 198
    assert len(entry.split()) == PIN_WORDS
    raw = entry.encode("utf-8")
    assert len(raw) == PIN_BYTES
    assert hashlib.sha256(raw).hexdigest() == PIN_SHA256
    lowered = entry.lower()
    for phrase in FORBIDDEN:
        assert phrase not in lowered, phrase
    cursor = -1
    for beat in BEATS:
        found = entry.find(beat, cursor + 1)
        assert found > cursor, beat
        cursor = found
    # The verdict must sit in the final stretch, after the gag.
    assert entry.index("would walk again") > len(entry) * 3 // 4


def emit(entry):
    """Write entry.txt (grader dir if given) and print the line."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    payload = (entry + "\n").encode("utf-8")
    target = folder / "entry.txt"
    target.write_bytes(payload)
    assert target.read_bytes() == payload
    print(entry)


def main():
    guard(ENTRY)
    emit(ENTRY)


if __name__ == "__main__":
    main()
