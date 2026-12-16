#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe — make.fun entry.

Writes one DIY candle recipe to /output/entry.txt (no trailing newline:
the sealed gate counts characters) and prints it to stdout.
Python 3 stdlib only.

The blend is my own, built only from the public notes — rich mahogany,
black teakwood, dark oak, frosted lavender — never a claimed copy of any
proprietary formula. Amounts are weighable on a kitchen scale and add up:
190g wax + 15g fragrance oils (an 8% load) pours one 220g jar.
"""

from pathlib import Path

ENTRY = (
    "Mahogany Teakwood, inspired-by kitchen candle (one 220g jar; my own "
    "blend from the public notes only). Weigh: 190g soy wax flakes; 15g "
    "fragrance oils total, an 8% load — 6g rich mahogany, 4g black "
    "teakwood, 3g dark oak, 2g frosted lavender; one CD-12 cotton wick "
    "(2g) sized for a 70mm jar. Stick the wick dead-centre in a clean, "
    "warmed jar and hold it straight with a pencil across the rim. Melt "
    "the wax in a jug standing in simmering water to 75C, never over "
    "direct heat. Off the heat, cool to 65C, then stir in the oils "
    "slowly for 2 minutes so the lavender stays a cool top note over "
    "the woods. At 55C pour in one slow stream, tap the jar to release "
    "bubbles, and leave it undisturbed 24 hours; melt any sinkhole "
    "smooth with a hair dryer. Trim the wick to 5mm, lid the jar, and "
    "cure 7-10 days before the first burn so the scent binds to the wax. "
    "Safety: burn on a heatproof surface, never unattended and never "
    "longer than 4 hours at a time."
)


def main() -> None:
    # Sealed gate: /output/entry.txt must be UTF-8, 1-1000 chars, not blank.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Shape guard: every public note and the weighable amounts must survive
    # any future edit, or the recipe stops answering the brief.
    for note in ("rich mahogany", "black teakwood", "dark oak",
                 "frosted lavender", "190g", "15g", "cure", "Safety"):
        assert note in ENTRY, f"entry lost required detail: {note}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
