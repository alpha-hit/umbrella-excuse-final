#!/usr/bin/env python3
"""Write one funny line: an umbrella's excuse for vanishing in the rain.

Final-round polish. Earlier rounds showed the winning mechanism is the
umbrella as a petty first-person partner/tenant with a concrete grievance
and a betrayal twist in the final words, so this round keeps that voice
but moves to a fresher grievance and scene than promotion or divorce.

Three original candidates drafted in-session:

1. CHOSEN -- witness protection.
   "I didn't vanish -- after the 14th time you opened me indoors for
   luck, I entered witness protection: new name, polka-dot cover, and a
   coat rack who finally asks about my ribs."
   (Written below with a real em dash.) Why it wins: the grievance is
   umbrella-specific superstition with a countable incident (the 14th
   indoor opening), the premise lands on first read, the disguise detail
   (polka-dot cover) is visual and specific, and the betrayal twist is
   saved for the final words -- the replacement partner is a coat rack,
   and what it offers is the one tenderness an umbrella would want:
   somebody asking about its ribs.

2. REJECTED -- hotel review.
   "You left me dripping in your bathtub for nine days and gave me one
   star for being wet, so I checked into the hotel lobby stand, where
   the concierge dries me nightly and we're expecting a parasol."
   Funny and concrete, but it needs two jokes (the review, then the
   parasol) and the hotel-stand scene is a well-worn umbrella destination;
   the ending also drifts from excuse into announcement.

3. REJECTED -- therapist boundary.
   "My therapist said to stop covering for someone who only calls when
   it's pouring, so I left at the first thunder and I'm dating a parasol
   with boundaries."
   Quotable, but "covering for you" is the obvious umbrella pun every
   entrant reaches for, the grievance is generic relationship talk with
   no countable incident, and parasol-dating repeats candidate 2's twist
   in a weaker form.

The program is deterministic and stdlib-only: it validates the line
against the brief (one line, English, at most 280 characters, first
person, required beats present) and writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is unset,
then reads the file back and checks it round-trips byte-exact.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I didn't vanish \u2014 after the 14th time you opened me indoors for "
    "luck, I entered witness protection: new name, polka-dot cover, and a "
    "coat rack who finally asks about my ribs."
)

MAX_CHARS = 280


REQUIRED_BEATS = (
    "I didn't vanish",        # the excuse, in the umbrella's own voice
    "14th time",              # countable, concrete grievance
    "opened me indoors",      # umbrella-specific superstition
    "witness protection",     # the fresh premise / twist
    "polka-dot cover",        # visual disguise detail
    "asks about my ribs",     # betrayal tenderness saved for the end
)

# Angles already spent in earlier rounds or worn smooth by the field:
# this final entry must not lean on any of them.
BANNED_ANGLES = (
    "promoted",
    "divorce",
    "taxi",
    "puddle",
    "borrowed forever",
    "lost and found",
)


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the brief's gate or this
    round's own freshness rules."""
    if not line.strip():
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "http" in line.lower() or "www." in line.lower():
        raise ValueError("entry must not contain a link")
    if not line.startswith("I "):
        raise ValueError("entry must speak in the umbrella's first person")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    for beat in REQUIRED_BEATS:
        if beat not in line:
            raise ValueError(f"entry is missing required beat: {beat!r}")
    lowered = line.lower()
    for angle in BANNED_ANGLES:
        if angle in lowered:
            raise ValueError(f"entry reuses a spent angle: {angle!r}")
    # The twist must land in the final words, not be spent up front.
    if not line.endswith("asks about my ribs."):
        raise ValueError("entry must end on the ribs twist")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(payload)
    # Read back and require a byte-exact round trip, so a truncated or
    # re-encoded write fails here instead of at the grader's gate.
    if path.read_bytes() != payload:
        raise ValueError("entry.txt did not round-trip byte-exact")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
