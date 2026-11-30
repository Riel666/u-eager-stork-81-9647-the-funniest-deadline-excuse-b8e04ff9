#!/usr/bin/env python3
"""Write one line — the funniest deadline excuse — to /output/entry.txt.

The line is written exactly as given: 107 Unicode code points,
inside the competition gate of 1-120.
Python 3, standard library only, no network.
"""

import os

TEXT = "I emailed it yesterday, I swear — to myself, from the draft folder, at 3 a.m., while asleep at my keyboard."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
