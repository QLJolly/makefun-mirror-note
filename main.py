# SPDX-License-Identifier: MIT
"""Write one bathroom-mirror note to the output directory."""

import os

ENTRY = (
    "Morning, love: your hair fought the pillow and lost beautifully. "
    "Coffee's on \u2014 you're still my favorite view."
)


def validate(text: str) -> str:
    """Check the entry against the gate: 1-140 chars, one line, non-blank."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
