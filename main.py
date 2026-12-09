#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes the entry text to /output/entry.txt. Stdlib only.

The entry is one text block held in ENTRY below. The gate the sealed
scorer enforces (UTF-8, 1 to 200 characters, not only whitespace) is
checked here too, so a bad edit fails loudly instead of silently
producing an invalid entry.
"""

import os

ENTRY = 'My orange tabby owns the good chair, the sunny spot, and the houseplant — which she ate in front of me, holding eye contact the whole time.'

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
GATE_MIN = 1
GATE_MAX = 200


def validate_entry(text):
    """Check ENTRY against the sealed scorer's gate and return it unchanged."""
    text = text.encode("utf-8").decode("utf-8")
    assert GATE_MIN <= len(text) <= GATE_MAX, f"entry length {len(text)} outside gate 1-{GATE_MAX}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def write_entry():
    """Validate ENTRY against the gate, write it, and return the path."""
    text = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    """Write the entry and print the path of the file that was written.

    The printed path is the program's only stdout; the entry text itself
    lives in /output/entry.txt, never on stdout.
    """
    print(write_entry())


if __name__ == "__main__":
    main()
