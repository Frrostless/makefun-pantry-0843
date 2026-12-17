"""Midnight Pantry Rescue Recipe Card, revision 1: buttered egg noodles."""

import os

CARD = """BUTTERED EGG NOODLES WITH BLACK PEPPER (10 MIN, SERVES 1)
Ingredients: 100g dry egg noodles; 25g butter; 1 egg; 20g grated
parmesan (or any hard cheese); 1 tsp cracked black pepper; salt;
a pinch of chili flakes if you have them.
1. Boil noodles in well-salted water 1 minute less than the packet
says. Save 1 mug (250ml) of the cooking water, then drain.
2. Melt butter in the same pan on low heat. Add pepper and chili;
swirl 30 seconds until it smells warm and toasty.
3. Add noodles plus 4 tbsp cooking water. Toss 1 minute until
glossy and coated, not swimming.
4. Off the heat, crack in the egg and toss fast for 30 seconds;
the residual heat makes a silky sauce. Stir in parmesan.
5. Taste, add salt, eat straight from the pan.
PRO TIP: The mug of starchy water is the sauce — add it a spoon at
a time so the noodles shine instead of clumping into a lump."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
