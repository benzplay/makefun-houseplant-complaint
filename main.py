#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Houseplant's One-Line Complaint: Comedy Sprint.

This tiny program exists for one reason: it writes a single text message
to ``entry.txt`` in the output directory the make.fun harness provides.
The message is the one a houseplant sends its owner after a week without
water, and the whole joke has to survive inside that one line, because
the gate accepts only UTF-8 text of 1 to 160 characters and the judge
compares lines two at a time, weighing the laugh, the plant's voice,
how well the joke grows out of the neglect, and tight phrasing.

Why this line works, beat by beat:

* "Day seven without water." opens like a diary entry or a hostage log.
  It states the brief (a week of neglect) in four words and gives the
  plant a flat, patient voice instead of a whiny one. The restraint is
  what makes the next sentence land.
* "I've told the other plants you're dead" is the turn. The plant has
  not merely suffered; it has held a meeting, reached a conclusion, and
  delivered the news to the household. That social detail is the
  surprise: the owner has already been mourned by the windowsill.
* "so either water me or commit to the bit" closes with an ultimatum
  that treats the owner's absence as a performance. "Commit to the bit"
  reframes dying of thirst as a comedy routine the owner is now
  obligated to finish, which gives the plant quiet menace without
  raising its voice.

The line is deliberately plain in diction. A real text message from a
real (impossible) plant would not be decorated, and every extra word
would blunt the timing. At 105 characters it sits comfortably inside
the 160-character gate with room to spare, so no truncation or encoding
surprise can hurt it in the sandbox.

The program itself is stdlib-only and deterministic: no network, no
randomness, no input files. It resolves the output directory from the
MAKEFUN_OUTPUT_DIR environment variable when the harness sets one and
falls back to /output, which is where the sealed scorer looks. It
creates the directory if needed, asserts the line satisfies the gate
before writing, and writes exactly the line plus a trailing newline.
"""

import os
from pathlib import Path

# The entry itself. Kept as one literal so the exact bytes that reach
# the judge are obvious at a glance and cannot drift through string
# formatting, joins, or template substitution.
ENTRY = (
    "Day seven without water. I've told the other plants you're dead, "
    "so either water me or commit to the bit."
)

# Gate bounds from the kit rules: UTF-8 text, 1 to 160 characters,
# not only whitespace. Mirroring them here means a future edit that
# breaks the gate fails loudly in this program instead of silently
# scoring zero in the sandbox.
MIN_CHARS = 1
MAX_CHARS = 160


def output_dir() -> Path:
    """Return the directory entry.txt belongs in.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder (that
    is how this program is exercised locally), while the sealed scorer
    reads /output/entry.txt. Honouring the variable first and falling
    back to /output covers both without any configuration files.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def check_gate(text: str) -> None:
    """Assert the text satisfies the published gate before writing.

    Three conditions, exactly as the rules state them: the length is
    between 1 and 160 characters, the text is not only whitespace, and
    it encodes cleanly as UTF-8. The encode check is belt and braces
    for a pure-ASCII line, but it keeps the contract explicit if the
    line is ever polished with an accented character or an em dash.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, gate allows "
        f"{MIN_CHARS} to {MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    assert "\n" not in text.strip(), "entry must stay on one line"


def main() -> None:
    """Write the complaint to entry.txt and echo it for the logs.

    The directory is created with parents=True so a fresh sandbox or a
    fresh local scratch folder both work on the first run. The file
    holds the line plus one trailing newline, the conventional shape
    for a text artifact, and is written with an explicit UTF-8
    encoding rather than whatever locale the sandbox happens to use.
    """
    check_gate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    # Echoing the line makes local runs and harness logs self-checking:
    # what printed is what was written, character for character.
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
