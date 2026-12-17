"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a
flustered worker sends their boss after waking up two hours late.
The message stays within 25 words and the 180-character gate.
"""

import os

MESSAGE = (
    "Boss, I'm two hours late, so sorry. My cat sat on my alarm, "
    "my phone, and apparently my whole morning. Leaving now, "
    "coffee's on me!"
)


def output_path():
    """Return the grader path, falling back to a local folder."""
    grader_dir = "/output"
    if os.path.isdir(grader_dir) and os.access(grader_dir, os.W_OK):
        return os.path.join(grader_dir, "entry.txt")
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)
    print(f"words={len(MESSAGE.split())} chars={len(MESSAGE)} -> {path}")


if __name__ == "__main__":
    main()
