"""Midnight Pantry Rescue Recipe Card, revision 6 (final window):
one-pan Spanish tortilla, orthogonal cluster after the peanut-noodle
champion collapsed across rounds 2-5."""

import os

CARD = """1-PAN SPANISH TORTILLA (12 MIN, SERVES 1-2, NO FLIP PANIC)
Ingredients: 3 medium potatoes (400g), sliced 3mm; 1 onion,
thin half-moons; 4 eggs; 4 tbsp olive oil; 1 tsp salt;
1/2 tsp smoked paprika; crusty bread or hot sauce, to serve.
Ratio to remember: 100g potato : 1 egg : 1 tbsp oil.
1. Oil in a 20cm nonstick pan, medium heat. Potatoes + onion +
1/2 tsp salt, lid on, 8 minutes, stirring twice, until a slice
bends without snapping and edges turn translucent, not brown.
2. Whisk eggs, remaining salt and paprika in a bowl. Tip the
hot potatoes in, stir once, rest 2 minutes: the eggs start
setting around every slice, which is what holds it together.
3. Same pan, 1 tsp oil, medium-low. Pour everything back,
shake level, lid on, 3 minutes until the edge is set and the
centre still wobbles like set custard.
4. Plate over the pan, flip once with confidence, slide back
in, 1 more minute. Rest 2 minutes off heat. Slice in wedges:
golden outside, soft jammy middle, sweet onion throughout.
PRO TIP: Never brown the potatoes. Pale, oil-poached slices
stay silky and the tortilla cuts clean; browned ones turn
leathery and the wedges crumble. Too scared to flip? Finish
under a hot grill 90 seconds instead - same custard centre."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
