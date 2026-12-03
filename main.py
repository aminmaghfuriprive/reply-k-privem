"""The Worst Excuse for Replying k to a Three-Paragraph Message — entry program (make.fun program/v1).

Writes the one-line excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The excuse is a fixed string, 105 characters (gate: 1-280 characters,
one line), written with no trailing newline so the file is exactly the
excuse. No randomness, no clock, no network: the two grading runs write
identical bytes.
"""

import os

EXCUSE = "I wrote you a three-paragraph reply, deleted it, and sent 'k' because my courage only comes in lowercase."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
