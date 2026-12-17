#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — 3:17 A.M. Sardine Puttanesca.

Writes the structured recipe card to /output/entry.txt.
Deterministic, no network, no arguments. Gate: 600-950 chars, cap 1000.
"""

import os

ENTRY = (
    "3:17 A.M. SARDINE PUTTANESCA \u2014 1 serving, 14 min\n"
    "Need: 90g spaghetti; 100g drained sardines in olive oil; 200g canned "
    "tomatoes; 40g olives, halved; 15g capers, rinsed; 2 sliced garlic "
    "cloves; 1/2 tsp chili flakes; 30g panko; pinch sugar; pepper.\n"
    "1. Boil pasta in salted water 1 min under packet time; save 150ml water.\n"
    "2. Toast panko in 1 tbsp sardine oil 2-3 min till deep gold; set aside.\n"
    "3. Medium heat: rest of oil, garlic + chili 30 sec (never brown). "
    "Tomatoes, olives, capers, sugar in; simmer 6 min till glossy.\n"
    "4. Pasta into sauce + 80ml pasta water; toss 60 sec till clinging, "
    "loosening with splashes.\n"
    "5. Off heat, fold sardines in big chunks, 20 sec only. Pepper hard; "
    "salt last \u2014 capers shout.\n"
    "Pro tip: crumbs on top, never in. Soft pasta, briny sauce, shattering "
    "crunch is the rescue."
)


def main() -> None:
    # Gate self-check: brief asks 600-950 chars, strict cap 1000, multi-line.
    assert 600 <= len(ENTRY) <= 950, f"entry length {len(ENTRY)} outside brief"
    assert ENTRY.count("\n") >= 5, "card must be laid out across several lines"
    assert "Need:" in ENTRY and "Pro tip:" in ENTRY, "card structure incomplete"
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back check: what the grader reads must be exactly the card.
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "output does not match entry"


if __name__ == "__main__":
    main()
