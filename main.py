"""Describe Your Cat in One Line.

Writes one line describing the author's ginger cat — one white sock,
evictor of the household from the good armchair, and 4 a.m. fern-knocker —
to /output/entry.txt.
"""

import os

LINE = (
    "Marmalade, my ginger cat with one white sock, evicted me from the "
    "good armchair years ago and now knocks the fern off the shelf at "
    "4 a.m. just to watch me get up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
