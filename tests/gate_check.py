#!/usr/bin/env python3
"""Gate self-check for the Last Words at One Percent entry.

Re-reads the file main.py wrote and verifies it against the competition
gate (UTF-8, 1-200 characters, not only whitespace) plus the task's own
rules (single line, plain ASCII, no em dash).

Usage:
    python3 main.py
    python3 tests/gate_check.py            # checks /output/entry.txt
    ENTRY_OUTPUT=/tmp/entry.txt python3 main.py && python3 tests/gate_check.py /tmp/entry.txt
"""

import os
import sys

MAX_CHARS = 200


def check(path):
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")  # raises on non-UTF-8
    stripped = text.strip()
    errors = []
    if not stripped:
        errors.append("entry is empty or only whitespace")
    if len(text.rstrip("\n")) > MAX_CHARS:
        errors.append(f"entry is {len(text.rstrip(chr(10)))} characters, over {MAX_CHARS}")
    if "\n" in text.rstrip("\n") or "\r" in text:
        errors.append("entry is not a single line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry is not plain ASCII")
    if "\u2014" in text:
        errors.append("entry contains an em dash")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"PASS: {len(stripped)} characters, {len(raw)} bytes, single ASCII line")
    print(f"entry: {stripped}")
    return 0


if __name__ == "__main__":
    sys.exit(check(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")))
