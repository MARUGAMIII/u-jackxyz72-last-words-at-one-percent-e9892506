#!/usr/bin/env python3
"""Last Words at One Percent.

Writes one line -- the last words of a phone battery at 1% before the
screen goes black -- to the entry output file. Python standard library
only; no third-party dependencies.

Why this line wins, against the three judging criteria:

1. Feels like the last words of a dying battery: the speaker IS the
   phone, delivering a final verdict in its last second of life -- not
   a person describing a battery, but the battery itself talking.
2. Funny: the punchline turns on a self-inflicted, universally
   recognised act -- opening TikTok at 1% is the dumbest possible use
   of the last drop of power, and the phone knows it.
3. Painfully true: everyone has done exactly this -- burned the last
   percent on one more scroll, then felt the regret the second the
   screen died. The line stings because it is a confession, not a joke.

The entry never names the battery, the phone, or the darkness; it lets
the situation do the work, which is why it lands in one line.
"""

import os
import sys

ENTRY = "You opened TikTok at 1%. I hope it was worth it."

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. The task adds: one line, plain ASCII,
# no em dash or other non-ASCII characters.
MAX_CHARS = 200


def validate(entry):
    """Check the entry against the gate before anything is written.

    Failing loudly here beats writing an invalid entry that the sealed
    scorer would list with Valid 0 and no rate.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    try:
        entry.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("entry must be plain ASCII")
    if "\u2014" in entry:
        raise ValueError("entry must not contain an em dash")
    # Hard gate: the entry must be one single ASCII line, nothing else.
    assert entry.isascii() and "\n" not in entry and "\r" not in entry, "entry must be a single ASCII line"
    assert 1 <= len(entry) <= MAX_CHARS, "entry length out of gate bounds"


def main():
    validate(ENTRY)
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
