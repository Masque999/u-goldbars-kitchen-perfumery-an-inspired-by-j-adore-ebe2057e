#!/usr/bin/env python3
"""Golden Orchard — an original kitchen-table perfume inspired by
J'adore's public notes (style only, not any proprietary formula).
Writes one short recipe to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os

TITLE = "Golden Orchard (inspired-by, 10 ml bottle)"

# One small bottle: fragrance oils in drops, carrier in grams.
# Proportions keep the bright fruit top light, the white-floral heart
# full, and the warm base soft so the blend wears balanced, not sharp.
BASE = [("musk", 4), ("vanilla", 3), ("cedar", 2), ("blackberry", 2)]
HEART = [
    ("jasmine", 5), ("lily-of-the-valley", 4), ("tuberose", 3),
    ("freesia", 3), ("rose", 3), ("orchid", 2), ("plum", 2), ("violet", 2),
]
TOP = [
    ("pear", 4), ("melon", 3), ("magnolia", 3),
    ("peach", 3), ("mandarin", 3), ("bergamot", 2),
]
CARRIER_GRAMS = 8  # perfumer's alcohol or fractionated coconut oil


def line(label, items):
    parts = ", ".join(f"{name} {drops} drops" for name, drops in items)
    return f"{label}: {parts}."


def build_recipe():
    lines = [
        TITLE,
        "Fragrance oils, in drops:",
        line("Base", BASE),
        line("Heart", HEART),
        line("Top", TOP),
        f"Carrier: {CARRIER_GRAMS} g perfumer's alcohol or fractionated coconut oil.",
        (
            "Mixing: Put the base oils in a clean 10 ml bottle, add the "
            "heart oils, and swirl gently. Add the top oils last, fill "
            "with carrier, cap, and roll until clear."
        ),
        (
            "Maceration: Rest 10-14 days in a dark cupboard, rolling "
            "daily, so bright fruit melts into soft flowers over warm musk."
        ),
        (
            "Patch test: Dab one drop inside the elbow and wait 24 hours; "
            "do not use if redness or itching appears."
        ),
    ]
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_recipe()
    # Gate guard: 1..900 characters, not only whitespace.
    assert 1 <= len(text) <= 900 and text.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
