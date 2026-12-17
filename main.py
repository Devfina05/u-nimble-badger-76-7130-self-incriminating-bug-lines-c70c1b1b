"""Self-incriminating bug-report subject line.

The joke needs no tech knowledge: a resignation, a boss, and a
Send button that was pressed purely to check whether Send worked.
The reporter's own blunder is the whole story, and the turn lands
on the final three words, so it reads in a single breath.
"""

import os

LINE = (
    "Urgent: email app sent my resignation to my boss "
    "when I pressed Send to see if Send worked"
)


def main() -> None:
    """Write the one subject line to the gate's output file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
