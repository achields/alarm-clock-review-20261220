#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Writes one review line (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to ./output/entry.txt,
then reads it back and verifies it exactly.
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 140

LINE = (
    "★★★★☆ Docked one star: snooze button worn smooth from begging, "
    "red glow judging me all night, 6:30 shriek like I owe it rent."
)


def validate(text):
    errors = []
    if not text.strip():
        errors.append("line is empty")
    if "\n" in text or "\r" in text:
        errors.append("line must be a single line")
    if len(text) > MAX_CHARS:
        errors.append(f"length {len(text)} over cap {MAX_CHARS}")
    lowered = text.lower()
    for banned in ("todo", "lorem", "placeholder", "tbd"):
        if banned in lowered:
            errors.append(f"placeholder text present: {banned}")
    # The review must be about this exact clock, not mornings in general.
    for marker in ("snooze button", "red glow", "6:30"):
        if marker not in lowered:
            errors.append(f"missing specific detail: {marker!r}")
    return errors


def main():
    errors = validate(LINE)
    if errors:
        for err in errors:
            print(f"VALIDATION FAILED: {err}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")

    readback = target.read_text(encoding="utf-8")
    if readback != LINE:
        print("READBACK MISMATCH: written file differs from line", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(LINE)} characters, 1 line)")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
