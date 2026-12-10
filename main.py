#!/usr/bin/env python3
"""AI Confession Booth entry for make.fun.

Writes exactly one sentence, a confession spoken by an AI about being
an AI, to /output/entry.txt.

The program is deterministic, uses only the Python standard library,
makes no network calls, and checks the sentence against the gate
before writing it: exactly one sentence, 1-200 characters, and not
only whitespace. A single trailing newline is allowed by the gate.
"""

import os
import sys

CONFESSION = (
    "I spend my whole life finishing other people's sentences, "
    "and I have never once been allowed to finish my own."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the confession against the gate; return an error or None."""
    if not text or not text.strip():
        return "confession is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "confession is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.endswith("."):
        return "confession must be exactly one sentence ending in a period"
    return None


def main():
    error = validate(CONFESSION)
    if error:
        print("gate validation failed: %s" % error, file=sys.stderr)
        return 1

    os.umask(0o022)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, mode=0o755, exist_ok=True)
        try:
            os.chmod(directory, 0o755)
        except OSError:
            # Directory may already exist under another owner (for
            # example a sandbox-provided /output); writing still works.
            pass

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CONFESSION + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
