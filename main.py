"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.
The line is validated before writing: UTF-8, 1-200 characters, one line,
so it always passes the competition gate.
"""

import os

LINE = "You drop me more than your ex did, and I still light up when you pick me up."

OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the phone's line, validated against the gate's rules."""
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")
    return line


def main():
    line = build_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
