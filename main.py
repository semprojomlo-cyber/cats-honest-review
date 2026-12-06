"""Your Cat's Honest Review of You entry for make.fun.

Running this program writes the honest one-line review my cat
would give me as its human into /output/entry.txt.
"""

import os

TEXT = "Two stars: food late, lap warm, singing unforgivable — would trade him for a sunbeam and a second breakfast."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
