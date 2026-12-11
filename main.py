"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line -- a Yelp-style review from the dog's point of view --
to /output/entry.txt and prints it with its gate numbers.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 199
characters, not only white space.
"""

import os
import sys

REVIEW = (
    "He snores so loud the windows shake, then tells guests I am the "
    "noisy one \u2014 5 stars, his pillow is mine now."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the review against the gate; raise ValueError on failure.

    Explicit ValueError (not bare asserts) so the gate still holds when
    the entry runs under ``python -O``, where asserts are stripped.
    """
    if not line.strip():
        raise ValueError("review must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError("review must be 1-199 characters")
    # Control characters (other than the line breaks already rejected
    # above) must not sneak into the entry text.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("review must not contain control characters")


def main():
    # Normalise whitespace first: collapse any accidental runs of
    # whitespace so the gate measures the line as written, then validate.
    line = " ".join(REVIEW.split())

    validate(line)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)

    lines = line.count("\n") + 1
    print(line)
    print(f"[gate] lines={lines} chars={len(line)} valid=True")
    return 0


if __name__ == "__main__":
    sys.exit(main())
