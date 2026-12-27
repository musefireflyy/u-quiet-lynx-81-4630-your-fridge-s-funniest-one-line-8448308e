"""Fridge Complaint: one complaint in the fridge's own voice."""

import os

LINE = (
    "You open me at 2 a.m., stare like I owe you answers, then close me "
    "and order noodles - I keep your leftovers, not your secrets."
)


def main():
    # Cold storage, warm grievances, one line.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
