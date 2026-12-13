"""Would Not Be Played Again

Entry for the make.fun bounty "Your Game Character's One-Line Yelp
Review of How You Play" (limit: one line, at most 199 characters).

Why this line works:
- It opens with a rating anchor, "One star:", so the Yelp-review
  frame lands instantly, before any joke has to be explained.
- The middle is a concrete abuse inventory instead of a vague
  complaint: hauling 47 cheese wheels (the classic inventory-hoarding
  absurdity), selling his father's sword for an insulting 12 gold
  (a sentimental heirloom liquidated for pocket change), and skipping
  the death cutscene (the player could not even be bothered to watch
  him die). Each item is a specific, recognisable way players mistreat
  their characters, and the precise numbers do the comedic work.
- It closes with a short verdict, "Would not be played again.", which
  twists the familiar Yelp sign-off "would not eat here again" into
  the character's final judgement on the player.

The program writes the entry to /output/entry.txt and validates that
it is a single line of 1-199 characters with no leading or trailing
whitespace.
"""

from pathlib import Path

TITLE = "Would Not Be Played Again"

ENTRY = (
    "One star: he made me carry 47 cheese wheels, sold my father's "
    "sword for 12 gold, and skipped my death cutscene. "
    "Would not be played again."
)

MAX_LENGTH = 199
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is a legal one-line entry.

    The bounty requires exactly one line of 1-199 characters, so this
    rejects empty or over-long text, any embedded newline, and leading
    or trailing whitespace that would waste the character budget.
    """
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{TITLE}")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}:")
    print(ENTRY)


if __name__ == "__main__":
    main()
