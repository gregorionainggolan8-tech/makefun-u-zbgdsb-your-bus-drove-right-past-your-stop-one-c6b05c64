#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the entry output file."""

import os

SENTENCE = (
    "Sorry, I saw you waving in my wing mirror, but my laminated timetable "
    "insists I already stopped for you at 8:04, and I am not about to let "
    "a passenger make a liar of official plastic."
)


def main() -> None:
    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        os.makedirs("out", exist_ok=True)
        output_path = os.path.join("out", "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
