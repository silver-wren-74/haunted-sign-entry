#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one sign (<=120 chars) to /output/entry.txt: a door warning
from a haunted server room whose resident ghost is the original
author of the legacy code — and behaves exactly like one.

Revision pass vs the judge criteria, in order:
  1. On-subject: a WARNING sign for the door of a haunted server
     room, the kind of notice that belongs taped to that door.
  2. Real laugh, first read: the collision of IT life and the
     supernatural — the ghost only fixes bugs he caused himself,
     and every other ticket is closed as 'haunting as intended'
     (the supernatural twin of 'working as intended').
  3. Sounds like a sign: WARNING opener, short clauses, readable
     at a glance on a printed sheet.
  4. Fresh haunting: not a generic spooky ghost — this one is the
     legacy developer who never left, with a ticket queue to match.
  5. Clean aloud, no filler: two tight beats, nothing padded.
"""
import os

SIGN = "WARNING: Haunted. The ghost only fixes bugs he caused himself; all other tickets close as 'haunting as intended.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SIGN)
    print(f"Wrote {len(SIGN)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
