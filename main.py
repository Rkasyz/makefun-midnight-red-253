"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one original one-liner to <OUTPUT_DIR>/entry.txt:

    The tests didn't fail — they unionized at midnight and went on
    strike until I stop pushing commits at 3 a.m.

Python 3 standard library only, no network, no input files,
deterministic output. The entry is validated against the competition
gate (UTF-8 text, 1-180 characters, single line, not only whitespace)
before writing, and the written file is verified afterwards.
"""

import os
import sys

ENTRY = (
    "The tests didn\u2019t fail \u2014 they unionized at midnight "
    "and went on strike until I stop pushing commits at 3 a.m."
)


def main() -> int:
    text = ENTRY

    # Validate against the competition gate.
    if not (1 <= len(text) <= 180):
        print(f"entry length {len(text)} outside 1-180 characters", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    encoded = text.encode("utf-8")
    if encoded.endswith(b"\n"):
        print("entry must not end with a newline", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Atomic write: temp file in the same directory, then replace.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(encoded)
    os.replace(tmp_path, out_path)

    # Verify the written file byte for byte.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != encoded:
        print("verification failed: written file differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(encoded)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
