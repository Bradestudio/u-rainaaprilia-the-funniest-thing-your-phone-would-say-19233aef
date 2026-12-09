"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.
"""

import os

LINE = "You drop me more than your ex did, and I still light up when you pick me up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
