"""Midnight Pantry Rescue Recipe Card, revision 4: crispy rice egg bowl."""

import os

CARD = """CRISPY RICE EGG BOWL, SOY-SESAME (12 MIN, SERVES 1)
Ingredients: 250g cold cooked rice (leftover is best); 2 eggs;
1 tbsp neutral oil; 2 spring onions or 1/2 onion, sliced; 1 cup
frozen peas; sesame seeds if you have them.
Sauce ratio soy : sesame oil : sugar : vinegar = 2 : 1 : 1 : 1
(2 tbsp soy, 1 tbsp each of the rest). Stir until sugar dissolves.
1. Heat oil in a wide pan on high until shimmering. Press rice
into one flat layer. Do not stir for 3 full minutes.
2. Flip in big slabs. The bottom should be golden and crisp
enough to crackle. Add peas and onion, toss 1 minute.
3. Push rice aside, crack eggs into the gap, scramble 30 seconds
until just set and glossy, then fold through.
4. Off heat, pour sauce around the pan edge so it sizzles, toss
10 seconds. Sesame over the top. Eat with a spoon.
PRO TIP: Cold, dry rice crisps; warm fresh rice steams. Spread
leftover rice on a plate in the fridge and tomorrow's bowl is
half made."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
