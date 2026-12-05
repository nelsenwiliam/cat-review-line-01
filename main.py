"""Cat's honest review one-liner for make.fun.

Writes one fresh line in a cat's voice reviewing its human: a star
rating, praise for the food service, and the twist -- the warm laptop
the cat sleeps on keeps opening spreadsheets and waking it up. One
concrete feline detail does the work, past the usual can-opener and
empty-bowl material.

Pure standard library. Run: python3 main.py
The grader reads <output dir>/entry.txt (1-120 characters).
"""

import os

# The line: the review format ("Three stars") makes it plainly a cat
# judging its human; the food arrives on time, so the complaint lands
# on the laptop instead -- the cat's bed is also the human's work.
LINE = (
    "Three stars: the food arrives on time, but the laptop I sleep "
    "on keeps opening spreadsheets and waking me up."
)

MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %s (%d characters)" % (path, len(line)))


if __name__ == "__main__":
    main()
