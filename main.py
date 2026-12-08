#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start -- make.fun entry.

Writes one sentence of advice for someone starting over to
/output/entry.txt.

Fully deterministic: the advice is a fixed string, so every run writes
the same bytes. Before writing, the program checks the gate itself:
the text must be UTF-8, 1 to 120 characters, not only white space,
and exactly one sentence.
"""

import os

LINE = (
    "Take one small step today \u2014 momentum beats motivation, "
    "and a fresh start is built one win at a time."
)


def main():
    text = LINE
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"length {len(text)} outside 1-120"
    assert text.strip(), "empty or whitespace only"
    terminators = sum(text.count(c) for c in ".!?")
    assert terminators == 1 and text.endswith("."), "must be exactly one sentence"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
