#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake — one
short, warm letter: one honest lesson, real encouragement. Writes the
letter to /output/entry.txt. Deterministic: no input, no network, same
bytes on every run.
"""

import os

LETTER = (
    "Hey. I know how this feels \u2014 that hollow stomach-drop when the chart turns "
    "red and money you worked for just evaporates. Everyone who has touched crypto "
    "has a version of this story; mine cost me more than I like to admit.\n"
    "Here is the one thing I would keep: the mistake was not buying, it was betting "
    "money you could not afford to lose. That is a rule, not a lecture \u2014 write it "
    "down somewhere you will see it.\n"
    "You did not lose your judgment, you bought a lesson, and lessons this honest are "
    "expensive for a reason. Step away from the charts for a week, and when you are "
    "ready, start small and boring. The market will still be there. So will I."
)


def main() -> None:
    # The sealed scorer accepts 1 to 700 characters; guard the text at runtime.
    assert 1 <= len(LETTER) <= 700, "entry text must be 1-700 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
