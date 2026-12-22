"""Write one 3 PM text from an empty desk mug."""

import os
from pathlib import Path

TEXT = (
    "3 PM performance review: 1 ring stain, 0 refills, 6 hours staring "
    "at your keyboard. One refill promotes me to full-time. Full. Time."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
