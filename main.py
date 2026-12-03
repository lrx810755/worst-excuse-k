"""make.fun entry: The Worst Excuse for Replying "k" to a Three-Paragraph Message.

Writes the one-line excuse to entry.txt.
"""

import os
from pathlib import Path

# One line: an excuse for replying "k" to a three-paragraph message.
# One line, 121 characters, within the 1-280 character limit.
# Entry is 121 chars of a 280-char limit; entry.txt has no trailing newline.
# Verified 2026-12-03: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "My phone died mid-reply and autocorrect resurrected it as 'k'; I have since held a small funeral for the other 400 words."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
