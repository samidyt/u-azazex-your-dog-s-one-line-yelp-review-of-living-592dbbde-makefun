"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line — a Yelp-style review of living with its owner, from the
dog's point of view — to /output/entry.txt.

Gate (per RULES.txt): the text must be UTF-8 text of 1 to 199 characters,
exactly one line, not only white space.
"""

import os
import sys

ENTRY = (
    "He snores so loud the windows shake, then tells guests "
    "I am the noisy one \u2014 5 stars, his pillow is mine now."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the gate; raise ValueError on any failure.

    Explicit ValueError (not assert) so the gate still holds under
    ``python -O``, where asserts are stripped.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")


def gate_report(line: str) -> str:
    lines = line.count("\n") + 1
    chars = len(line)
    try:
        validate(line)
        valid = True
    except ValueError:
        valid = False
    return f"[gate] lines={lines} chars={chars} valid={valid}"


def normalise(line: str) -> str:
    """Collapse any stray whitespace runs to single spaces and strip ends.

    A no-op for the chosen line, but guarantees the validated text is the
    text written even if the constant ever gains a stray space or tab.
    """
    return " ".join(line.split())


def main() -> int:
    line = normalise(ENTRY)
    try:
        validate(line)
    except ValueError as exc:
        print(f"[gate] invalid: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)

    print(line)
    print(gate_report(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
