#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry (u-shino-name-the-final-boss-bba81f6d).

Writes one original final-boss name to /output/entry.txt and nothing else.
The name is fixed: every run writes the exact same bytes, with no network,
no input files, no randomness and no dependencies beyond the Python 3
standard library.

The name: The Iron Lullaby. A lullaby is the softest sound a game can make,
and iron is the hardest thing it can be made of — put together they name a
last encounter that sings its victims to sleep. Three words, sixteen
characters, spoken aloud it lands like a title card: heavy, quiet, final.
It hints at menace without explaining itself, and it is built from no
familiar fantasy or sci-fi name part.
"""

import hashlib
import os
import sys

NAME = "The Iron Lullaby"

# Pinned identity of the entry, verified 2026-12-03 (first two runs,
# byte-identical): 16 chars, 3 words, 16 bytes, sha256 below. A typo or
# stray edit can never silently change the judged name — the program
# refuses to ship anything but exactly these bytes.
EXPECTED_SHA256 = "5f93726752058a0d6a76a9e142fa6a8043210cc5b08b841fb48d7b16ab0b5131"
EXPECTED_CHARS = 16
EXPECTED_BYTES = 16


def gate_ok(text):
    """The competition gate: 1 to 60 characters, 1 to 3 words, not blank."""
    if not text or not text.strip():
        return False
    if not 1 <= len(text) <= 60:
        return False
    if not 1 <= len(text.split()) <= 3:
        return False
    return True


def main():
    if not gate_ok(NAME):
        print("gate failed: name does not fit 1-60 chars / 1-3 words",
              file=sys.stderr)
        return 1
    if len(NAME) != EXPECTED_CHARS:
        print("length mismatch", file=sys.stderr)
        return 1
    payload = NAME.encode("utf-8")
    if len(payload) != EXPECTED_BYTES:
        print("byte count mismatch", file=sys.stderr)
        return 1
    if EXPECTED_SHA256:
        digest = hashlib.sha256(payload).hexdigest()
        if digest != EXPECTED_SHA256:
            print("sha256 mismatch", file=sys.stderr)
            return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if EXPECTED_SHA256 and hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("read-back sha256 mismatch", file=sys.stderr)
        return 1
    print("wrote %d bytes to %s" % (len(written), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
