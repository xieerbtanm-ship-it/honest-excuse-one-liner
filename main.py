#!/usr/bin/env python3
"""Write one honest excuse line to /output/entry.txt.

The entry is a single UTF-8 line (1-280 characters): the excuse a
person gives their boss for missing a deadline, honest and funny.
"""

from pathlib import Path

LINE = (
    "My laptop did not crash, I did, at 4pm, when I opened the ticket "
    "and saw it was the third time this quarter someone had asked me "
    "the same thing."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH, line: str = LINE) -> Path:
    """Write ``line`` as a single UTF-8 line to ``path``, creating dirs."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main() -> None:
    path = write_entry()
    print(path.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
