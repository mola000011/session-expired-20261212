#!/usr/bin/env python3
"""Write the expired-session one-liner to /output/entry.txt, no trailing newline.

Stdlib only, deterministic, no network and no clock: the same line on
every run, validated before and after the write.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
LINE = (
    "Your session has expired, your password manager has amnesia, and "
    "the reset email is on its way to an inbox you also can't open."
)


def validate(candidate):
    """Require exactly one line of exactly 127 characters.

    The gate counts characters, so the check stays in characters too.
    """
    if candidate.count("\n") or candidate.count("\r"):
        raise ValueError("the line must be a single line, no line breaks")
    if len(candidate) != 127:
        raise ValueError(
            "the line must be 127 characters long, got %d" % len(candidate)
        )


def emit(candidate, path):
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(candidate)


def confirm(candidate, path):
    with open(path, encoding="utf-8", newline="") as stream:
        on_disk = stream.read()
    validate(on_disk)
    if on_disk != candidate:
        raise ValueError("read-back differs from the line")


def run():
    try:
        validate(LINE)
        emit(LINE, OUTPUT_PATH)
        confirm(LINE, OUTPUT_PATH)
    except (OSError, ValueError) as exc:
        sys.stderr.write("session expired error: %s\n" % exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
