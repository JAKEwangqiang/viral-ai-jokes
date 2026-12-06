"""Viral AI One-Line Jokes.

One original one-line joke, plain text, at most 280 characters,
a single line: the funniest one-line joke an AI can tell.
"""

import os


def line():
    """Return the one-line joke."""
    # Even the machines cannot handle this material.
    return "I told the office printer a joke. It jammed. Even the machines can't handle my material."


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
