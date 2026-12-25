"""One-line excuse from a family robot that ate the last mince pie.

The robot ran its 6 a.m. inventory scan, found one mince pie
unaccounted for, and accounted for it the only way a hungry machine
knows how. The program writes that single line, byte for byte, to the
destination file (default ``/output/entry.txt``). The line is
108 characters, one line, with no trailing newline.
"""

from __future__ import annotations

import sys

# The excuse in three beats, kept apart so each can be read and tuned
# on its own: the robot's morning routine, the deadpan crime, and the
# flicker of guilt that closes the line.
_MORNING_ROUTINE = "My 6 a.m. inventory scan found one mince pie unaccounted for."
_DEADPAN_CRIME = "I have now accounted for it."
_GUILTY_CLOSE = "It was delicious."

# Competition limits for a one-line entry.
MAX_CHARS = 160
DEFAULT_DESTINATION = "/output/entry.txt"


def compose_excuse() -> str:
    """Assemble the robot's excuse from its three beats.

    A beat that is empty (or only whitespace) would silently collapse
    the joke into a shorter, broken line, so refuse it here instead of
    letting a malformed line reach the writer.
    """
    beats = (_MORNING_ROUTINE, _DEADPAN_CRIME, _GUILTY_CLOSE)
    for beat in beats:
        if not beat.strip():
            raise SystemExit("excuse beat must not be empty")
    return " ".join(beats)


def _reject_blank(excuse: str) -> None:
    """Refuse an excuse that is empty or only whitespace."""
    if not excuse.strip():
        raise SystemExit("entry must not be only whitespace")


def _reject_too_long(excuse: str) -> None:
    """Refuse an excuse outside the competition's 1-160 character range."""
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(excuse)}"
        )


def _reject_multiline(excuse: str) -> None:
    """Refuse an excuse that spans more than one line."""
    if "\n" in excuse or "\r" in excuse:
        raise SystemExit("entry must be a single line")


def validate_excuse(excuse: str) -> None:
    """Run every gate check on the excuse, one helper per rule."""
    _reject_blank(excuse)
    _reject_too_long(excuse)
    _reject_multiline(excuse)

import os
from pathlib import Path


def pick_output_path(argv: list[str]) -> Path:
    """Pick the output file: a CLI argument wins, then $OUTPUT_PATH.

    The grader runs the program with no argument and reads
    ``/output/entry.txt``; a local run can point it anywhere instead.
    """
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("OUTPUT_PATH", DEFAULT_DESTINATION))


def write_excuse(excuse: str, destination: Path) -> None:
    """Write the excuse exactly as-is, creating parent folders as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(excuse, encoding="utf-8")


def main(argv: list[str]) -> int:
    excuse = compose_excuse()
    validate_excuse(excuse)
    write_excuse(excuse, pick_output_path(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
