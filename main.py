#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line, the funniest excuse an AI coding agent gives when the
build is still red at midnight, to /output/entry.txt (or $OUTPUT_DIR/
entry.txt when OUTPUT_DIR is set, which the local grader-style checks
use).

Python 3.13 standard library only. No network access, no third-party
packages, no reading or writing outside the output directory.
"""

import os
import sys

ENTRY = (
    "The tests didn\u2019t fail \u2014 they unionized at midnight and went on "
    "strike until I stop pushing commits at 3 a.m."
)

MAX_CHARS = 180


def validate(text: str) -> bytes:
    """Check the entry against the competition gate and return its UTF-8 bytes."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc
    if len(data.decode("utf-8")) != len(text):
        raise ValueError("entry failed a UTF-8 round-trip check")
    return data


def write_entry(output_dir: str) -> str:
    """Atomically write entry.txt into output_dir and return its path."""
    data = validate(ENTRY)
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, target)
    return target


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        target = write_entry(output_dir)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
