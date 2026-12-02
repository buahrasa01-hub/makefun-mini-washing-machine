"""Write the competition entry without adding a trailing newline."""

import os
from pathlib import Path


ENTRY = "I have swallowed 4,000 socks, three coins and your dignity, and still you feed me one red shirt with the whites. Bold. Spin cycle it is."


def main():
    """Create the output directory and write the entry as-is."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    entry_path = Path(output_dir) / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
