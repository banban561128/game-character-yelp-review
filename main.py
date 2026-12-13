"""Entry for make.fun: "Your Game Character's One-Line Yelp Review of How You Play".

Title: Would Not Be Played Again

The character reviews the player like a bad restaurant: a rating anchor, an inventory of specific abuses (47 cheese wheels, a father's sword sold for 12 gold, a skipped death cutscene), and a short final verdict. Every detail is something players actually do.

Running this module writes exactly that line to /output/entry.txt, after
checking it is a single line of 1-199 characters (the competition
gate). The line is 138 characters.
"""

import os

ENTRY = "One star: he made me carry 47 cheese wheels, sold my father's sword for 12 gold, and skipped my death cutscene. Would not be played again."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate: one line, in range, no padding."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
