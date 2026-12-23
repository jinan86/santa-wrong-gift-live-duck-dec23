#!/usr/bin/env python3
"""Santa's excuse for the wrong gift, in one line.

The program is deliberately tiny and deterministic: it checks the
excuse against the competition gate (UTF-8 text, 1 to 200 characters,
a single line) and then writes it to /output/entry.txt. Setting
MAKEFUN_OUTPUT_DIR redirects the output folder for local testing.
Standard library only; no network, no randomness, no clock.
"""

import os
import sys

# The excuse is assembled from its three beats so each one can be
# sanity-checked on its own: Santa's flustered greeting, the cause
# of the mix-up, and the wrong gift that lands as the punchline.
GREETING = "Ho ho ho, sorry, kiddo!"
CAUSE = "Mrs. Claus hid my reading glasses in the cookie jar,"
PUNCHLINE = "so your toy truck arrived as a live duck."
ENTRY = " ".join((GREETING, CAUSE, PUNCHLINE))

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text=ENTRY):
    """Return text unchanged if it passes every gate rule, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if text.strip() == "":
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with a space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters; the gate allows %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    # The gate counts UTF-8 text; encoding here proves the line can
    # be written as UTF-8, and printable ASCII keeps it clean.
    encoded = text.encode("utf-8")
    if len(encoded) != len(text) or not text.isprintable():
        raise ValueError("entry must be printable ASCII text")
    # Santa has to sound like Santa, and the excuse has to be his:
    # his laugh up front, his household in the middle, the wrong
    # gift named at the end where the punchline belongs.
    if not text.startswith("Ho ho ho"):
        raise ValueError("entry must open in Santa's voice")
    if "Mrs. Claus" not in text or "cookie jar" not in text:
        raise ValueError("entry must name the cause of the mix-up")
    # Both gifts must be named: the one that was asked for and the
    # wrong one that showed up, or the excuse explains nothing.
    if "toy truck" not in text:
        raise ValueError("entry must name the gift that was asked for")
    if not text.endswith("live duck."):
        raise ValueError("entry must end on the wrong gift")
    return text


def main():
    line = validate()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
