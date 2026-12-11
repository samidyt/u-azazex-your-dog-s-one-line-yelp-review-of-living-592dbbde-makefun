#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one short, funny Yelp review written by a dog about living with its
owner — one exact household detail (the snoring, and the pillow), with the
star rating as part of the joke.

Why this line: the joke lands in the first clause (snores so loud the windows
shake), the dog's reasoning is pure territory logic (he blamed me, so his
pillow is mine now), and the 5 stars contradict the complaint on purpose:
the dog is not rating the snoring, it is rating the pillow it won. That
contradiction IS the punchline.
"""

import os

REVIEW = (
    "He snores so loud the windows shake, then tells guests I am the noisy "
    "one \u2014 5 stars, his pillow is mine now."
)


def validate(text: str) -> tuple[int, int]:
    """Check the entry against the bounty gate; raise ValueError if it fails.

    Explicit checks (not asserts) so the gate still holds when the entry
    runs under `python -O`, where asserts are stripped.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 32 and ch not in "\t" for ch in text):
        raise ValueError("entry must not contain control characters")
    return len(lines), len(text)


def main() -> None:
    text = REVIEW.strip()
    lines, chars = validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Echo the entry plus its gate numbers so a run's stdout alone proves
    # the entry is one line of 1-199 non-blank characters.
    print(text)
    print(f"[gate] lines={lines} chars={chars} valid=True")


if __name__ == "__main__":
    main()
