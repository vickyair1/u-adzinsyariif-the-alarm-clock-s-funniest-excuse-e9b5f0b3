"""Entry program: write the alarm clock's excuse to the artifact.

One fixed line: the clock has been replaced in bed by the
owner's phone, so when seven came it rang once, quietly, like
an ex -- and that quiet ring is why the owner slept in. The
program checks the sealed gate locally, then writes the line
byte-exactly. Standard library only; identical on every run.
"""

import os
from pathlib import Path

LINE = "You sleep with your phone now. I rang once, quietly, like an ex."

MIN_CHARS = 1
MAX_CHARS = 100


def check_line(candidate: str) -> None:
    """Refuse any text that would fail the sealed gate or the brief.

    Gate first: UTF-8 text of 1 to 100 characters, never only
    white space. Then the brief itself: one clean line, no edge
    padding, spoken by the clock in first person -- it rang, and
    ringing quietly is why the owner slept in. The replacement
    (the phone) opens the line and the ex closes it; if either
    beat moves, the excuse stops being this excuse.
    """
    encoded = candidate.encode("utf-8")
    if len(candidate) < MIN_CHARS or not candidate.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(candidate) > MAX_CHARS:
        raise ValueError("entry must fit within 100 characters")
    if candidate != candidate.strip():
        raise ValueError("entry must not carry edge padding")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on a single line")
    if not candidate.startswith("You sleep with your phone now."):
        raise ValueError("entry must open on the phone replacement")
    if "I rang once, quietly" not in candidate:
        raise ValueError("entry must keep the clock's quiet ring")
    if not candidate.endswith("like an ex."):
        raise ValueError("entry must close on the ex")
    if len(encoded) != len(candidate):
        raise ValueError("entry must stay plain ASCII for a lean tie-break")


def output_dir() -> Path:
    """Where the artifact lands: /output, unless a test redirects it."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Byte-exact write, no trailing newline: the bytes on disk are
    # the bytes the gate counts and the judge reads.
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))
    print(f"wrote {out / 'entry.txt'} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
