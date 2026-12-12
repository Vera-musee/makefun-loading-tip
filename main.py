"""Funniest Loading Screen Tip for Real Life Wins."""
import os
from pathlib import Path

LINE = (
    "Tip: Save before big conversations. Autosave is off, and "
    "respawning in this apartment takes six to "
    "eight business days."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    if len(LINE.split()) > 25:
        raise ValueError("tip must be at most 25 words")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
