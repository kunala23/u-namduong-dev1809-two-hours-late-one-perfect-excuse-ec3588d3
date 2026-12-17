#!/usr/bin/env python3
"""Two hours late, one perfect excuse — authored fresh for this retry."""

import os
import stat
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MESSAGE = "Boss, two hours late, fully my fault: my alarm went off, I negotiated, it won. Dressed, caffeinated, sprinting. First coffee is mine to buy."


def main() -> None:
    if "\n" in MESSAGE or not 1 <= len(MESSAGE) <= 180:
        raise ValueError("one line, 1-180 characters")
    if len(MESSAGE.split()) > 25:
        raise ValueError("at most 25 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"{len(MESSAGE.split())} words, {len(MESSAGE)} chars")


if __name__ == "__main__":
    main()
