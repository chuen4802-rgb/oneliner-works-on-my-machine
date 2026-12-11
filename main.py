#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single excuse sentence to /output/entry.txt: the line that comes
right after "it works on my machine" when the demo was perfect on exactly
one laptop and fell apart the moment someone else touched it.

The line names the exact thing that differed (the cache, plus a double
click), the exact hour it broke (2 p.m.) and the exact person watching
(the CEO) — one read, no second pass needed. The cache confessing it has
been lying since March is the punchline: the excuse is a confession, not
a generic bug joke.

The program takes no input, makes no network call and uses only the
Python standard library, so every run writes byte-identical output.
"""

import os

LINE = (
    "The demo was flawless at 2 p.m. on my laptop, then the CEO "
    "clicked the button twice and the cache admitted it had been "
    "lying since March."
)
OUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "round-trip mismatch"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    print(f"Wrote {len(text)} characters to {OUT}")


if __name__ == "__main__":
    main()
