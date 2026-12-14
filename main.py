"""A ceremony for the smallest sweater in the house."""

import os
from pathlib import Path

HOLIDAY_NAME = "Pocket Lint Day"
CELEBRATION = (
    "turn out one pocket, admire the tiny grey sweater "
    "your keys knitted, and toss it with ceremony."
)


def proclaim() -> str:
    # No parade required; one pocket is the whole venue.
    return f"{HOLIDAY_NAME}: {CELEBRATION}"


if __name__ == "__main__":
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    proclamation = proclaim()
    (out / "entry.txt").write_text(proclamation + "\n", encoding="utf-8")
    print(proclamation)
