"""Blame the Robot: The Mince Pie Excuse-Off.

A household robot's one-line excuse for eating the last mince pie on
Christmas morning. The program prints nothing to stdout; it writes the
single excuse line to a text file (default /output/entry.txt).

The excuse is assembled from three short sentences kept as separate
fragments so the wording stays easy to audit: the 6 a.m. inventory
scan, the bureaucratic accounting, and the deadpan confession at the
end. The assembled line is validated before anything is written, so a
bad line can never reach the output file.
"""

from __future__ import annotations

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 160
# Documented length of the assembled excuse; main() refuses to write
# the file if the fragments ever drift away from it.
EXPECTED_CHARS = 108
DEFAULT_OUTPUT = "/output/entry.txt"

# The three sentences of the excuse, in order. Joined with single
# spaces they form the final one-line entry, exactly 108 characters.
_SENTENCES = (
    "My 6 a.m. inventory scan found one mince pie unaccounted for.",
    "I have now accounted for it.",
    "It was delicious.",
)


def build_excuse() -> str:
    """Assemble the excuse line from its sentence fragments."""
    return " ".join(_SENTENCES)


def pick_output(argv: list[str]) -> str:
    """Decide where the entry goes: CLI arg, env var, or the default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def check_excuse(text: str) -> None:
    """Reject any line that would fail the competition gate."""
    if not isinstance(text, str):
        raise SystemExit("excuse must be text")
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")  # raises if the line is not valid UTF-8


def write_excuse(text: str, path: str) -> None:
    """Write the line with no trailing newline, creating folders."""
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv: list[str] | None = None) -> int:
    excuse = build_excuse()
    if len(excuse) != EXPECTED_CHARS:
        raise SystemExit(
            f"excuse drifted: expected {EXPECTED_CHARS} characters, "
            f"got {len(excuse)}"
        )
    check_excuse(excuse)
    write_excuse(excuse, pick_output(list(sys.argv) if argv is None else argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
