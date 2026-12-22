"""DIY kitchen perfumery: an original inspired-by J'adore style recipe.

Writes a single deterministic entry.txt into MAKEFUN_OUTPUT_DIR.
Standard library only, no network, no randomness.
"""

import os
import sys


ENTRY_LINES = [
    "Golden Orchard Floral — DIY kitchen perfume",
    "(inspired-by J'adore; an original recipe, not the brand product)",
    "",
    "For 30 ml: 24 ml perfumer's alcohol, 3 ml distilled water,",
    "plus drops — pear 12, melon 6, jasmine 18, rose 10,",
    "ylang-ylang 6, cedarwood 8, white musk 14, vanilla 3.",
    "",
    "Method: pour alcohol into a clean glass jar. Add cedarwood",
    "and musk, then jasmine, rose and ylang-ylang, then pear,",
    "melon and vanilla. Stir 30 seconds, add water, bottle in",
    "dark glass, label the date. Rest 14 days cool and dark,",
    "shaking daily, until the alcohol edge softens.",
    "",
    "Safety: test on paper 10 minutes, then patch-test inner",
    "wrist. Keep from flames — flammable. Avoid eyes, broken",
    "skin and children. Store dark and cool; use in 6 months.",
    "Too sweet? Add 2 drops cedarwood next batch.",
    "",
    "Juicy pear, a jasmine-rose heart, clean musky cedar finish.",
]


def build_entry() -> str:
    """Return the entry text with a single trailing newline."""
    text = "\n".join(ENTRY_LINES).strip() + "\n"
    return text


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_text = build_entry()
    if not 1 <= len(entry_text) <= 900:
        print(f"entry length out of range: {len(entry_text)}", file=sys.stderr)
        return 1

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text)

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != entry_text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 900:
        print(f"written length out of range: {len(written)}", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
