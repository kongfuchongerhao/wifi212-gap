#!/usr/bin/env python3
"""Wi-Fi speed in one word: entry assembler.

The bounty asks for a single word describing your Wi-Fi speed
right now, capped at 160 characters. Our answer leads with the
word, then lands the joke: a frozen Zoom call reads as nodding.
"""

import os
import sys

# --- copy fragments -------------------------------------------------
# Kept as small pieces so the final line is assembled, not typed
# as one opaque literal; each fragment earns its place.

WORD = "Molasses"          # the one-word verdict
SCENE = "Zoom froze"       # what the speed actually did
TWIST = "my boss thinks I'm nodding"  # the punchline

LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"


def assemble(word=WORD, scene=SCENE, twist=TWIST):
    """Join the fragments into the final entry line."""
    return f"{word}. {scene}; {twist}."


def check(entry):
    """Guard rails: non-empty, within the character cap."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit {LIMIT}")
    return entry


def write_entry(entry, path=OUTPUT_PATH):
    """Write the entry, creating the output directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    entry = check(assemble())
    assert len(entry) <= LIMIT, "entry exceeds the 160-char cap"
    assert entry.split(".")[0] == WORD, "must lead with the one word"
    target = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    write_entry(entry, target)
    print(entry)
    print(f"({len(entry)} characters -> {target})")


if __name__ == "__main__":
    main()
