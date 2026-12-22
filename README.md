# Kitchen Perfumery: An Inspired-by J'adore Recipe

An original, beginner-friendly DIY perfume recipe inspired by J'adore's
public notes only — not any proprietary formula. `main.py` (stdlib only,
deterministic, no network) writes the short recipe, with drop/gram amounts
for one 10 ml bottle, base-to-heart-to-top mixing order, maceration time
and a patch-test note, to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(fallback `/output`).

Run: `MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py`
