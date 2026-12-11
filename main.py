#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single line (at most 200 characters) to /output/entry.txt:
the excuse that comes right after "it works on my machine" when it
very clearly does not work anywhere else.

The excuse: a case-sensitivity confession. On the developer's Mac the
file is ReadMe.md; on prod's Linux it is README.md — and Linux only
believes in one of them. One true detail, one exact differing thing,
no generic bug joke.
"""

import os

LINE = (
    "It works on my machine because the file is ReadMe.md on my Mac "
    "and README.md on prod \u2014 and Linux only believes in one of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify the artifact itself, not just the constant:
    # one line, UTF-8, 1-200 characters, nothing but whitespace excluded.
    written = open(path, encoding="utf-8").read().rstrip("\n")
    assert written == LINE, "entry.txt content differs from the line"
    assert 1 <= len(written) <= 200 and written.strip(), "entry.txt fails the gate"
    print(f"Wrote {len(LINE)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
