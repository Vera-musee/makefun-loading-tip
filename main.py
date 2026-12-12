"""Funniest Loading Screen Tip for Real Life Wins.

Writes the tip to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Tip: Save before big conversations. Autosave is off, and "
    "respawning in this apartment takes six to eight business days."
)


def main() -> None:
    stripped = LINE.strip()
    if not stripped or len(stripped) > 140 or "\n" in stripped:
        raise ValueError("line must be one line of 1-140 characters")
    if len(stripped.split()) > 25:
        raise ValueError("tip must be at most 25 words")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
