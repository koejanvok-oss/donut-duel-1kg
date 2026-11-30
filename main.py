"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The recipe uses a 20-minute autolyse (flour + milk
only) so the strong gluten of high-protein flour relaxes before kneading,
then a full knead, two proofs, and a 175C fry. Amounts are scaled for
exactly 1 kg of flour: 450 ml milk + 2 eggs give about 55% hydration,
11 g instant yeast (1.1%) and 12 g salt (1.2%) keep the rise and flavour
in workable proportion.

Entry point: python3 main.py
Output: /output/entry.txt (UTF-8 text, 1-1000 characters, not blank)
"""

import os
import sys

RECIPE = """1 KG HIGH-PROTEIN DONUTS - soft, golden, pillowy (makes ~24)
Flour 1 kg high-protein; instant yeast 11 g; sugar 80 g; salt 12 g; eggs 2; warm milk 450 ml; soft butter 80 g.
1. Mix flour and milk only; rest 20 min. This autolyse softens strong gluten so the dough kneads easily.
2. Add yeast, sugar, salt, eggs; knead 10-12 min until smooth. Knead in butter 5 min. Cover; proof 60-90 min at 28C until doubled.
3. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min until puffy and light.
4. Fry at 175C, 60-90 sec per side, golden brown. Drain on a rack.
TOPPINGS: (1) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon, toss warm donuts in it. (2) Vanilla glaze: 150 g icing sugar + 3 tbsp milk + vanilla.
TIPS: Oil at 175C keeps donuts crisp, not greasy. A full second proof gives the big rise - poke it, it should spring back slowly. Fry just until golden; over-frying dries them out, so glaze warm and store airtight to stay soft."""

OUTPUT_PATH = "/output/entry.txt"


REQUIRED_MARKERS = (
    "Flour", "yeast", "sugar", "salt", "eggs", "milk", "butter",
    "knead", "proof", "Fry", "TOPPINGS", "TIPS",
)


def main() -> int:
    text = RECIPE.strip()
    if not text:
        print("error: recipe is blank", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 1000):
        print(f"error: recipe is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        print(f"error: recipe is missing: {', '.join(missing)}", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
