#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes exactly one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline.

Pure Python 3 standard library, no network, fully deterministic.
"""

import os

LINE = "I read your three paragraphs twice, felt actual feelings, then my thumbs filed for emotional bankruptcy and 'k' was the payment plan."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
