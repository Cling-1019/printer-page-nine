"""The printer explains why it jammed again, in its own voice (160 chars max)."""

import os
from pathlib import Path

LINE = (
    "I jammed on page nine because you called my toner 'probably fine' "
    "in front of the scanner, and frankly, I have a reputation to protect."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
