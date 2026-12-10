"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line -- the "your session has expired, please log in
again" notice, rewritten as funny and as painful as possible -- to
/output/entry.txt.

Deterministic: the line is a constant. No network, no clock, no random
numbers, no timestamps, no absolute paths in the output. Two runs produce
byte-identical output.
"""

import os

LINE = "Your session has expired. Please log in again \u2014 your work timed out while you were reading the warning that it was about to."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        # Exactly the line, no trailing newline: the gate counts the file's
        # characters, and the tie-break favours the smaller text in bytes.
        f.write(LINE)


if __name__ == "__main__":
    main()
