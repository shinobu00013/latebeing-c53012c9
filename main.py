"""One-line excuse for being late.

Writes the excuse to /output/entry.txt (the file the judge reads)
and also prints it, so running the program shows the line directly.
Standard library only; the output is fixed, so every run is identical.
"""

import os

# The excuse itself: a small, true-to-life disaster (keys left in the
# front door) with the punchline saved for the very end. It reads like
# a message someone would actually send, and it stays well inside the
# 140-character gate.
EXCUSE = (
    "Sorry I'm late \u2014 I got to the station, realised my keys were "
    "still in the front door, so I sprinted home to lock myself out properly."
)


def main() -> None:
    """Write the excuse to /output/entry.txt and echo it to stdout."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
