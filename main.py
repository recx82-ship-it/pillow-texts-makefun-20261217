"""Your Pillow Texts You at Midnight.

Writes one pillow text line (at most 140 characters, ending with
a period) to /output/entry.txt, falling back to ./entry.txt when
/output is not writable (e.g. a local run).
"""

import os
from pathlib import Path

# Revision: swapped the generic "boundaries" ending for a
# pillow-only grievance list and a deadpan foam punchline,
# keeping the required closing period.
ENTRY = (
    "Midnight report: you flipped me six times, stole my corner, "
    "and blamed me for the snoring. I am foam, not a scapegoat."
)
MAX_CHARS = 140


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must finish with a period")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(ENTRY)
    destination = Path(os.environ.get("OUTPUT_FILE", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        destination = Path("./entry.txt")
        destination.write_text(ENTRY, encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {destination}")


if __name__ == "__main__":
    main()
