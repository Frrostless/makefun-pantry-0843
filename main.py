"""Midnight Pantry Rescue Recipe Card, revision 5 (champion):
chili-crisp peanut noodles."""

import os

CARD = """CHILI-CRISP PEANUT NOODLES (10 MIN, SERVES 1)
Ingredients: 100g dry noodles (any kind); 2 tbsp peanut butter;
1 tbsp soy sauce; 1 tbsp black/rice vinegar; 1 tbsp chili crisp;
1 tsp sugar; 1 garlic clove, grated; 1/2 cucumber, matchsticks.
Sauce ratio peanut : soy : vinegar : chili = 2 : 1 : 1 : 1.
1. Whisk peanut butter, soy, vinegar, sugar, garlic in your
eating bowl. Too thick is correct — do not thin it yet.
2. Boil noodles 1 minute less than the packet says. Whisk 6 tbsp
hot cooking water into the bowl a spoon at a time: the sauce
turns glossy and pours like double cream.
3. Drain, drop noodles in, toss 30 seconds until every strand
shines. Chili crisp over the top; don't stir it in.
4. Cucumber on top: cold crunch against hot, rich noodles.
PRO TIP: Bloom the chili crisp in 1 tbsp hot noodle water first —
heat wakes the Sichuan pepper so it tingles instead of just
burning, and it spreads evenly instead of pooling in one bite."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
