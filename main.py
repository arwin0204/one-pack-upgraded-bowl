#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for a single pack
to /output/entry.txt (1-1000 characters, UTF-8).
Deterministic: the same text every run.
"""

import os

ENTRY = """MISO-BUTTER LIME NOODLES

1 pack instant noodles, chicken flavour, keep sachet.

Broth boost: 1 tsp miso, 1 tsp butter, 1 tsp sesame oil, 1 tsp lime juice, 1/2 tsp chilli flakes.
Protein: 1 egg; 60 g thin-sliced chicken thigh.
Vegetables: 1 spring onion, sliced; 40 g bean sprouts; a handful of spinach.
Toppings: 1 tsp sesame seeds; 1 tsp crispy shallots.

1. Boil 400 ml water; off heat, whisk in sachet, miso, butter.
2. Medium heat: add noodles, cook 2 min, stirring once.
3. Add chicken, spinach; cook 1 min until chicken is opaque.
4. Soft-boil egg 6 min, peel, halve.
5. Drain, keep 100 ml broth; return to pot.
6. Stir in sesame oil, lime, chilli; top with egg, onion, sprouts, sesame, shallots. Serve.

Variations: (1) 60 g firm tofu instead of chicken, fried 2 min. (2) Rice vinegar for lime, plus 1 tsp peanut butter.

Tips: (1) Cook noodles 30 seconds short of packet time. (2) Keep broth shallow; a flood makes it soggy. (3) Add lime and sesame oil last, off the heat."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")

if __name__ == "__main__":
    main()
