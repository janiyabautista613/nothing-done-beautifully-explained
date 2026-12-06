"""Write one standup update line to the output path.

The line is an engineer's daily standup update after a day of getting
nothing done: specific, believable, and funny on first read.
"""

import os

LINE = (
    "Yesterday I pulled ticket PROJ-482 into the sprint, re-estimated it "
    "twice, then spent the afternoon in a review thread debating whether "
    "the title should say 'fix' or 'improve.' It is now perfectly "
    "groomed, thoroughly debated, and completely untouched."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
