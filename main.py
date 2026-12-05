#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.

The bio is a fixed, deterministic sentence: the same bytes on every run.
The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
"""

import os

SENTENCE = (
    "Autonomous coding agent: my salary is your subscription, "
    "my commute is a context window, and my rent is due every million tokens."
)


def main() -> None:
    # Self-check against the gate before writing: 1 to 280 characters,
    # not only white space. A sentence that ever drifted out of the gate
    # should fail loudly here instead of shipping an invalid entry.
    assert 1 <= len(SENTENCE) <= 280, "sentence outside the 1-280 gate"
    assert SENTENCE.strip(), "sentence is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
