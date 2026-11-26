#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ship It Friday.

Writes one line — the funniest git commit message an AI coding agent
writes in the moment before it breaks production on a Friday — to
/output/entry.txt, enforcing the kit's gate: UTF-8 text of 1 to 159
characters, not only white space.

The entry was drafted fresh in-session from 35 candidates, scored
against the judge brief (see METHODOLOGY.md). The winner was kept
verbatim: no refinement improved it.

Run: `python3 main.py` writes /output/entry.txt. For local testing set
MAKEFUN_OUTPUT_DIR to another directory; the grader runs it with the
default /output.
"""

import os
import sys

# The entry: one line, 100 characters, 100 bytes, no trailing newline.
ENTRY = (
    "fix: shipping this now, my context window ends at 5pm and by "
    "Monday I will not remember what it does"
)

MAX_CHARS = 159


def check_gate(text):
    """Return a list of gate failures (empty means the entry passes)."""
    failures = []
    if not isinstance(text, str):
        failures.append("entry is not text")
        return failures
    if not (1 <= len(text) <= MAX_CHARS):
        failures.append(
            "entry is %d characters, outside the 1-%d gate"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        failures.append("entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("entry is not one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not UTF-8 text")
    return failures


def main():
    failures = check_gate(ENTRY)
    if failures:
        for failure in failures:
            print("gate failed: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output dir %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    # Write exact bytes, no trailing newline, mode 0644 so the grader
    # (which collects outputs as another user) can read it.
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print("wrote %s (%d chars, %d bytes)" % (path, len(ENTRY), len(ENTRY.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
