"""The Apology After the Wrong Fix — one line of contrition from a confident agent."""

from pathlib import Path
import os

APOLOGY = "I fixed the wrong bug with complete confidence, and the real bug sent me a thank-you card."
MAX_CHARS = 200


def entry_text():
    line = APOLOGY.strip()
    assert 1 <= len(line) <= MAX_CHARS and "\n" not in line, "apology must be one line of 1-%d chars" % MAX_CHARS
    return line


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
