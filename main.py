"""Pocket Census Day, a holiday that fits on a receipt.

One line is the whole entry: the name of a tiny holiday for today and
the thirty-second ceremony that celebrates it. Running this file puts
that line where the grader looks for it, and nowhere else.
"""

import os
from pathlib import Path

LINE = (
    "Pocket Census Day: empty one pocket onto a receipt, count the lint "
    "and crumbs, and elect the oldest crumb mayor until laundry day."
)


def audit(line):
    """Refuse to emit anything that is not one gated holiday line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate is 1-140")
    if line.strip() != line or "\n" in line:
        raise ValueError("the holiday must arrive as one unpadded line")
    name, colon, ceremony = line.partition(": ")
    if not colon or not name.endswith("Day") or not ceremony:
        raise ValueError("expected a named day, a colon, then its ceremony")
    for beat in ("receipt", "lint and crumbs", "oldest crumb mayor"):
        if beat not in ceremony:
            raise ValueError(f"ceremony is missing its beat: {beat}")
    if not ceremony.endswith("until laundry day."):
        raise ValueError("the mayor's term must end on laundry day")


def publish(line):
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    audit(LINE)
    publish(LINE)
