"""The funniest thing a phone would say if it could talk.

makefun anchor f45a28d114b19d2a55e95f4e7315dc82c9524722 round 34666777
"""

import os

LINE = (
    "I've watched you delete the photo, retype the text, and pretend "
    "you never cried at 2 a.m. Relax \u2014 your secrets are safe with me. "
    "I have 12 gigabytes of them."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
