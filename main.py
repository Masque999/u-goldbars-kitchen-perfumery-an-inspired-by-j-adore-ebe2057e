import os

ENTRY = """Golden Orchard - an original kitchen perfume inspired by J'adore's public notes (not the original formula). For one 10 ml roller bottle, use drops of fragrance oils or diluted absolutes:

Base: musk 6, vanilla 4, cedar 3, blackberry 2.
Heart: jasmine 5, lily-of-the-valley 4, tuberose 3, freesia 3, rose 3, orchid 2, plum 2, violet 2.
Top: pear 6, melon 4, magnolia 4, peach 4, mandarin 4, bergamot 3.

Add the base drops to the bottle and swirl, then add the heart drops, and finish with the top drops last. Top up with perfumer's alcohol or fractionated coconut oil, cap, and shake gently. Rest in a dark cupboard for 7-14 days, shaking daily; the scent rounds out after two weeks. Patch test on your inner wrist and wait 24 hours before use; stop if irritation occurs and keep away from eyes and broken skin.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 900, len(text)
    print(f"entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
