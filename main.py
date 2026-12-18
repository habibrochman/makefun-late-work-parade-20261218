"""One Line: The Funniest Excuse for Being Late to Work.

A 97-line field sample repeats snoozed alarms, toddler key theft,
punctual buses and GPS betrayals. Holding a door for a school trip
is absent: 31 children turn a small kindness into legal parade
membership, and it stays sayable to a manager. Gate: one line, at
most 140 characters (this line: 95).
"""

import os

LINE = (
    "Sorry — I held a door for a school trip and, 31 children "
    "later, was legally part of the parade."
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("part of the parade.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
