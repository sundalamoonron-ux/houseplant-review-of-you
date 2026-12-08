"""Your Houseplant's One-Line Review of You.

Writes one line, in the houseplant's own voice: the performance review
the plant would give its caretaker. Gate: 1-199 characters.
"""

import os

ENTRY = "As your plant, I rate you 'needs improvement': you talk to me daily and water me never, so I have learned to drink compliments."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
