"""Midnight Pantry Rescue Recipe Card, revision 3: black bean quesadillas."""

import os

CARD = """SMOKY BLACK BEAN QUESADILLAS (15 MIN, MAKES 2)
Ingredients: 1 tin black beans (400g), drained; 2 large tortillas;
80g grated cheese; 1 tsp smoked paprika; 1/2 tsp cumin; 1 garlic
clove; 1 tbsp oil; juice of 1/2 lime; salt; hot sauce.
Ratio: beans : cheese = 3 : 1 by weight, so it crisps, not leaks.
1. Heat oil on medium. Add paprika, cumin, garlic; stir 20
seconds until brick-red and fragrant — blooming, not burning.
2. Add beans + 3 tbsp water. Mash half with a fork, leave half
whole. Simmer 3 minutes until thick like refried beans. Salt,
then lime juice off the heat.
3. Spread beans over half of each tortilla, cheese on top, fold.
Dry pan, medium heat, 2 minutes per side, pressing flat.
4. Done when the shell is blistered and crisp enough to tap, and
cheese stretches at the fold. Cut into wedges, hot sauce over.
PRO TIP: Mash only half the beans — the paste glues the quesadilla
shut; whole beans keep it from eating like baby food."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
