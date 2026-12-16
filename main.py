"""The Funniest One-Line Text From Your Cat at 3 A.M.

Revised after reading the line aloud: the trailing paw-typed apology
stays, because it lands the joke in the cat's own voice.

The line is written like a real 3 A.M. cat text: lowercase, urgent,
and bureaucratically over-organised about things that are not
emergencies. The cat has called an "emergency meeting in kitchen"
with a three-item agenda -- a bowl that is only 80% full (a crisis
by cat standards), a moth that has "breached security", and the
confession that it sat on your phone, which is how the text got
sent at all. The paw-mashed "sorryyy" at the end sells the typing.
No "feed me, human" cliches; the humour is in the deadpan agenda.
"""

import os
from pathlib import Path

LINE = (
    "emergency meeting in kitchen. agenda: bowl is 80% full, "
    "a moth breached security, and i sat on your phone. sorryyy"
)

# Hard gate: exactly one line, at most 120 characters.
LIMIT = 120


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if line != line.strip():
        raise ValueError("entry line must not have surrounding whitespace")
    if not line:
        raise ValueError("entry line must be non-empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters; limit is {LIMIT}")
    return line


def main() -> None:
    line = validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Graceful fallback: still emit the line so the run is not lost.
        fallback = Path("/tmp/entry.txt")
        fallback.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
