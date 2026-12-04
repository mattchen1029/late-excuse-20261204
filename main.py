#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Reads the entry text from entry.txt and writes it to /output/entry.txt
(or stdout when no output directory is given).
"""

import os
import sys


def load_entry(path):
    """Load the entry text from entry.txt."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def validate_entry(entry):
    """Check the entry against the competition gate.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 199 characters, not only white space, and a single sentence.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if len(entry) > 199:
        raise ValueError(f"entry is {len(entry)} characters, over the 199 cap")
    # One sentence: exactly one sentence-terminating punctuation mark.
    terminators = sum(entry.count(m) for m in ".!?")
    if terminators != 1:
        raise ValueError(f"entry must be one sentence, found {terminators} terminators")
    return True


def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    entry = load_entry(entry_path)
    validate_entry(entry)
    print(f"entry validated: one sentence, {len(entry)} characters", file=sys.stderr)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        # No writable output directory (e.g. local run): print instead.
        print(entry)
        return 0
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
