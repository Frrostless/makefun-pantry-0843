"""Midnight Pantry Rescue Recipe Card, revision 2: tuna melt."""

import os

CARD = """CRISP TUNA MELT, MUSTARD-MAYO RATIO (12 MIN, SERVES 1)
Ingredients: 1 tin tuna (145g), drained; 2 thick bread slices;
40g grated cheddar; 2 tbsp mayo; 1 tsp Dijon mustard; 1 tsp lemon
juice or vinegar; 1 tbsp finely chopped onion or pickle; black
pepper; butter or oil for the pan.
Ratio to remember: mayo : mustard : lemon = 6 : 1 : 1.
1. Mash tuna with mayo, mustard, lemon, onion and plenty of
pepper. It should hold together but still look chunky, not paste.
2. Pile all the tuna on one slice, top with cheddar, cap with the
second slice. Press down firmly with your palm.
3. Butter the outside faces. Cook in a dry pan on medium-low,
3 minutes per side, pressing once with a spatula.
4. Done when both sides are deep golden and cheese pulls in
strings at the cut. Rest 1 minute, slice diagonally.
PRO TIP: Cheese goes on top of the tuna, never under it — melted
cheese glues the filling to the bread so nothing slides out."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
