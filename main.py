#!/usr/bin/env python3
"""Write the empty desk mug's 3 PM refill text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "hey. it's your mug. empty since 11. it's 3pm and you're rereading "
    "the same email for the 4th time. refill me and i'll refill you. "
    "that's the deal. ☕"
)


def main() -> None:
    # The gate takes 1 to 159 characters; keep the text inside it.
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert "\n" not in TEXT
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    target = out_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
