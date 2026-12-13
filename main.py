#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt.

The line is exactly 91 characters, inside the 1-120 character gate.
The bracketed placeholder is literal text: the joke is that the AI
coworker forgot to replace it before sending.
"""

from pathlib import Path

LINE = (
    "My AI coworker writes flawless emails, then signs off as "
    "[Your Name] with total confidence."
)


def output_path() -> Path:
    """Prefer the grader's /output directory, fall back to ./output."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path("output")
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    # Gate checks, verified locally: 91 chars, single line, no newline.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE.strip() == LINE
    output_path().write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
