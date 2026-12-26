# SPDX-License-Identifier: MIT
"""Two Drops Left: the passive-aggressive coffee machine note.

One note, at most 180 characters, for whoever left two drops
in the shared coffee machine.
"""
import os

ENTRY = (
    "To whoever left two drops: the machine is in therapy now. "
    "Session one was forty minutes of crying in beeps, "
    "and your name came up twice."
)


def validate(text: str) -> str:
    """Return the note unchanged if it obeys the brief, else fail loudly."""
    assert text == text.strip(), "no leading or trailing whitespace"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 180, "entry must fit the 180 character limit"
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
