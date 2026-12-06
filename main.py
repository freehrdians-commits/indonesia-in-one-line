"""Indonesia in One Line.

Writes a single line of at most 280 characters promoting Indonesia
to the world, to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./output/entry.txt
when run locally without that variable set).

Standard library only. No network, no input files: the line is a
constant in this file, so the program is deterministic.
"""

import os

LINE = (
    "At sunrise the mist lifts off Lake Toba and a fisherman's boat cuts "
    "a silver line across the water while clove smoke and grilled fish "
    "drift from the shore \u2014 come see the morning Indonesia wakes up to, "
    "before the rest of the world finds it."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if len(text) > 280:
        raise SystemExit(f"entry line is {len(text)} characters, over 280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
