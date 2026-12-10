"""Write one complete tiny story to /output/entry.txt.

Chosen by the v3 duel in DUEL.md after the previous line placed below
the median in two rounds: six years of one-way care reverse in a
single morning, and the final clause closes the scene. Standard
library only; fully deterministic.
"""

import os

STORY = (
    "Every morning for six years, June told her husband, 'I'm June, "
    "your wife'; the morning she forgot her name, he took her hand: "
    "'June. I'm Henry. We have time.'"
)


def main() -> None:
    # The sealed scorer accepts 1-240 characters; fail loudly rather
    # than write an entry outside the gate.
    assert 1 <= len(STORY) <= 240, len(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(STORY + "\n")


if __name__ == "__main__":
    main()
