"""Toothbrush Karaoke Night, tonight's tiny holiday.

The whole entry is one line: a name, then a celebration anyone can do
before bed with things already in the bathroom. This program keeps that
line in one place, sanity-checks it against the bounty gate, and writes
it to the file the grader reads. Point ENTRY_OUTPUT somewhere else to
test locally without touching /output.
"""

import os

HOLIDAY = (
    "Toothbrush Karaoke Night: sing one chorus into your toothbrush, "
    "bow to the mirror, and let the dripping sink be your crowd."
)

MAX_CHARS = 140


def check(line):
    """Fail loudly if the line ever drifts outside the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be one clean line with no padding")
    name, sep, ritual = line.partition(": ")
    if not sep or not name or not ritual:
        raise ValueError("entry needs a holiday name, then how to celebrate it")
    for beat in ("toothbrush", "bow to the mirror", "dripping sink"):
        if beat not in ritual:
            raise ValueError(f"celebration lost its beat: {beat}")
    if not ritual.endswith("be your crowd."):
        raise ValueError("the sink must get the last word, as the crowd")


def main():
    check(HOLIDAY)
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as sink:
        sink.write(HOLIDAY)


if __name__ == "__main__":
    main()
