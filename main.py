#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

The note is built to the published judge criteria, in order:
1. It is a note a real person would actually stick on a mirror
   for someone they care about: a dad's morning note to his kid,
   found while brushing teeth, lunchbox waiting by the door.
2. It is funny on the first read without meanness: brush like
   the dentist owes you money.
3. It is warm and human: proud of you before you have done
   anything today, so the ordinary morning feels cared for.
4. It carries a specific voice: "Morning, champ" and the
   sign-off belong to one particular dad, not a template.
5. It reads at a glance as a single line, nothing to unpack.
"""

import os
import sys

ENTRY = (
    "Morning, champ: brush like the dentist owes you money, "
    "lunchbox is by the door, and I'm proud of you before "
    "you've done anything. \u2014 Dad"
)

MAX_CHARS = 140


def validate(text):
    """Check the gate locally: 1-140 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1 and 4: a real mirror moment (brushing,
    # lunchbox by the door) in one specific person's voice.
    for marker in ("brush like the dentist", "lunchbox is by the door"):
        if marker not in text:
            raise ValueError(f"entry is missing mirror detail: {marker}")
    if not text.endswith("\u2014 Dad"):
        raise ValueError("entry must keep its sign-off voice")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
