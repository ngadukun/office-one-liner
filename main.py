"""The office one-liner.

One short joke about office life. Running this program writes the
joke to entry.txt, in the directory named by MAKEFUN_OUTPUT_DIR
when that variable is set, or next to this script when it is not.
Standard library only.
"""

import os
import sys

JOKE = (
    "We have unlimited vacation days, which is generous, because "
    "the only person who has ever taken one now works somewhere else."
)


def output_file():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, "entry.txt")


def main():
    with open(output_file(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
