"""Forty-One White Flags.

Writes the one-line honest restart popup to /output/entry.txt.
Revision after panel verdict 8/18: beat after the blank slides —
surprising image (41 white flags) plus people escalation
(waved slide one, client surrendered, Legal requested a copy).
"""

import os

LINE = (
    "Restart complete: 41 slides back from the dead as white flags. "
    "I waved slide one; the client surrendered; Legal requested a copy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
