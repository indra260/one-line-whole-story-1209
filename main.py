"""Write one complete tiny story to /output/entry.txt.

The line was chosen by an internal duel (see DUEL.md): a named character,
a rehearsed intention, a turn that reverses it, and a short final clause
that closes the arc. Standard library only; fully deterministic.
"""

import os

STORY = (
    "Nia rehearsed 'I quit' 212 times in the elevator; when her boss "
    "opened with 'We're closing the studio,' she heard herself say, "
    "'Then let me save it.'"
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-240 UTF-8 characters.
    assert 1 <= len(STORY) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(STORY + "\n")


if __name__ == "__main__":
    main()
