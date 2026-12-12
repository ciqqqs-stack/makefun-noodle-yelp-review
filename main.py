#!/usr/bin/env python3
"""A Yelp review spoken by one pack of instant noodles.

How the joke is built:
1. Star rating folded in up front (★★☆☆☆) — the noodle is reviewing
   the human, not the other way round, and the rating is for the
   life choices, not the flavour.
2. Specificity from that particular night: third packet this week,
   the unwashed mug, 2:07am, a 9am deadline. Concrete details beat
   a generic "he stays up late" whine.
3. A turn, not a complaint, to land it: the broth gets five stars
   (the noodle is proud of itself), then "seasons everything except
   his sleep schedule" flips the cooking metaphor back onto the
   human's one unseasoned, neglected ingredient — sleep.
The whole line stays inside the 199-character limit.
"""

import os

LINE = (
    "★★☆☆☆ Third packet this week, slurped from the unwashed mug at "
    "2:07am before a 9am deadline — five stars for my broth, but this "
    "man seasons everything except his sleep schedule."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
