"""Describe Your Cat in One Line.

Writes one line about Mochi, my grey tabby, to /output/entry.txt.
The line is specific on purpose: the 4 a.m. hair-tie theft, the stash
under the fridge, and the keyboard sit during work calls are all real
behaviours of one cat, not a generic line about cats being cute.
"""

import os

LINE = (
    "Mochi, my grey tabby, steals hair ties at 4 a.m., "
    "stashes them under the fridge, then sits on my keyboard "
    "during work calls like a tiny landlord collecting rent in purrs."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
