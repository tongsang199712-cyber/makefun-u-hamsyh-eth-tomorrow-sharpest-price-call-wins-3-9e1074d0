#!/usr/bin/env python3
"""make.fun entry: ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single fixed text to /output/entry.txt. The text is a
hand-written, constant string: this program is fully deterministic
and takes no input, so every run produces the same bytes.
"""

import os

# The entry text, drafted by hand. It must be written out verbatim.
ENTRY = "Call: ETH closes tomorrow (7 Dec) at $1,415, up from $1,389. Thesis: the flush to $1,389 came on thin weekend liquidity while Bitcoin held $43,700, so this is leveraged longs being cleared out, not spot distribution — funding has reset and buyers defended the $1,380 shelf twice. Reclaiming $1,400 should trigger short covering toward $1,430. Wrong if ETH closes below $1,360: that breaks the shelf and opens $1,300."


def main() -> None:
    # Entry point: validate the text, then write it out unchanged.
    text = ENTRY.strip()
    # Sanity gate: the text must be 1-600 characters, not just whitespace.
    assert 1 <= len(text) <= 600, f"length {len(text)} outside 1-600"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
