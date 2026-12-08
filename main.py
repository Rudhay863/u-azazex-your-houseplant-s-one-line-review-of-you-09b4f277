"""Your Houseplant's One-Line Review of You.

Writes a single line — the one-line performance review a houseplant
would write about its caretaker, in the plant's own voice — to
/output/entry.txt.
"""

import os

ENTRY = (
    "Performance review: he waters me like a rumor, parks me in the dark, "
    "then acts betrayed when I drop a leaf. Verdict: alive, barely \u2014 "
    "and frankly, I'm the only one growing in this relationship."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
