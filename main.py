"""The Printer's Defence — a make.fun entry.

Writes the office printer's own first-person excuse, after it jammed
five minutes before the big deadline, to /output/entry.txt.

Gate: UTF-8, one line, 1-200 characters, not only whitespace.
"""

import os

LINE = (
    "In my defence, I was fine all week — then five minutes before "
    "the deadline, six of you discovered me at once and called it teamwork."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    # Count Unicode code points, so the em dash counts as one character.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters (gate limit), got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
