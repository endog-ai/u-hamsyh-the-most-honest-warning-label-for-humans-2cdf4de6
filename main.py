"""Write the entry: a one-line warning label for a human being.

The program writes exactly one line of text to entry.txt; the file is
the entry, nothing is printed to stdout.
"""

import os

ENTRY = (
    "WARNING: Human inside. Runs on sleep, snacks, and being told it's "
    "doing okay. Handle gently. May cry at songs, ads, and Tuesdays."
)

OUTPUT_FILE = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_FILE), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
