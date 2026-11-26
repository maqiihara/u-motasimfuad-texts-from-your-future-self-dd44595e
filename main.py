#!/usr/bin/env python3
"""Texts From Your Future Self — writes one funny text message from your
future self to /output/entry.txt.

The entry is a single text message, under 200 characters, that reads as if
it arrived from the writer's future self with no setup and no context.
"""

import os

ENTRY = (
    "Future you here: remember the 'temporary' bookshelf you built in 2026? "
    "It's load-bearing now. The house is legally a bookshelf with a roof."
)


def validate(entry):
    """Mirror the sealed gate: /output/entry.txt must be UTF-8 text of
    1 to 200 characters, not only white space."""
    text = entry.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only white space"
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
