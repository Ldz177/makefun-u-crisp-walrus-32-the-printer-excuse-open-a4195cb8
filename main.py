#!/usr/bin/env python3
"""The Printer Excuse Open — writes one excuse line to /output/entry.txt.

Deterministic: no randomness, no time, no network. The line is fixed
in source so both grading runs produce byte-identical output.
"""

import os

ENTRY = (
    "It stopped on the page that says \"I agree to the terms and "
    "conditions\" \u2014 even the printer won't sign this."
)


def main() -> None:
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1-160
    # characters, not only whitespace. Fail loudly here instead of
    # letting the sealed scorer reject the entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
