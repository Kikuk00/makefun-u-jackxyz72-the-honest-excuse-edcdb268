"""The Honest Excuse — make.fun one-liner entry.

Writes a single line (1-280 chars, UTF-8) to /output/entry.txt.
Python 3.13, standard library only, deterministic.
"""

import os
import sys

LINE = (
    "I was '90% done' for three straight days, which apparently meant "
    "I had a title slide and total confidence. The other 90% is now "
    "built — you'll have it by 4pm."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: 1-280 chars, not only whitespace, one line, UTF-8.
    assert 1 <= len(LINE) <= 280, f"gate: line is {len(LINE)} chars, need 1-280"
    assert LINE.strip() == LINE and LINE, "gate: no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "gate: must be a single line"
    LINE.encode("utf-8")  # raises if not UTF-8 encodable
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        sys.stdout.write(LINE + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
