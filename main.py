#!/usr/bin/env python3
"""Emit the entry headline for make.fun's 'The Headline From Crypto's Last Day'.

The bounty asks for one newspaper headline from crypto's last day, one line
only. This program carries exactly one headline and writes it, unchanged, to
the file the grader reads. It uses nothing but the standard library, reads no
input, touches no network, and always produces the same bytes.
"""

import hashlib
import os
import sys

HEADLINE = "CRYPTO DEAD AT 17; IN LIEU OF FLOWERS, FAMILY ASKS FOR SEED PHRASES"

# The sealed gate accepts UTF-8 text of 1 to 200 characters.
CHAR_LIMIT = 200

FILENAME = "entry.txt"


def choose_folder():
    """Return the folder to write into, preferring the grader's output dir.

    The grader mounts the repository read-only, so a write into the repo
    folder fails there. The output directory (from MAKEFUN_OUTPUT_DIR, else
    /output) is tried first; the repo folder is only a last resort and only
    when it is actually writable.
    """
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate and os.path.isdir(candidate):
            return candidate
    here = os.path.dirname(os.path.abspath(__file__))
    if os.access(here, os.W_OK):
        return here
    raise SystemExit("no writable output folder found")


def sound(text):
    """Reject anything that is not a single clean headline line."""
    if not isinstance(text, str):
        raise ValueError("headline must be text")
    if not text or text != text.strip():
        raise ValueError("headline must not be empty or padded with spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be one line")
    if len(text) > CHAR_LIMIT:
        raise ValueError("headline is over %d characters" % CHAR_LIMIT)
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("headline holds a control character")
    if "  " in text:
        raise ValueError("headline holds a double space")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("headline holds no letters")
    return True


def main():
    sound(HEADLINE)
    folder = choose_folder()
    target = os.path.join(folder, FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(HEADLINE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != HEADLINE:
        raise SystemExit("read-back differs from the headline")
    digest = hashlib.sha256(back.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (target, len(HEADLINE), digest))
    print(HEADLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
