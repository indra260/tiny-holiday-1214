"""Leftover Coronation, a tiny holiday for tonight.

A small deterministic program: it stores the single entry line for the
tiny-holiday bounty and writes it, unchanged, to the output file the
grader reads. Set ENTRY_OUTPUT to redirect it in local tests.
"""

import os

ENTRY = (
    "Leftover Coronation: serve last night's leftovers on your best "
    "plate, light one candle, and toast the cook: yesterday's you."
)

LIMIT = 140  # the bounty gate allows at most 140 characters


def validate(text):
    """Refuse anything outside the sealed one-line gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("not one clean line")
    if not text.startswith("Leftover Coronation:"):
        raise ValueError("holiday name missing")
    if "best plate" not in text or "one candle" not in text:
        raise ValueError("celebration ritual missing")
    if not text.endswith("toast the cook: yesterday's you."):
        raise ValueError("toast to yesterday's cook missing")


def emit():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit()
