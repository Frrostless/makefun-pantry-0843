"""Midnight Pantry Rescue Recipe Card, revision 6 (final window):
one-pan Spanish tortilla, orthogonal cluster after the peanut-noodle
champion collapsed across rounds 2-5."""

import os

CARD = """1-PAN SPANISH TORTILLA (12 MIN, SERVES 1-2, NO FLIP PANIC)
Ingredients: 3 potatoes (400g), sliced 3mm; 1 onion, thin
half-moons; 4 eggs; 4 tbsp olive oil; 1 tsp salt; 1/2 tsp
smoked paprika; bread or hot sauce, to serve.
Ratio: 100g potato : 1 egg : 1 tbsp oil.
1. Oil in a 20cm nonstick pan, medium heat. Potato, onion,
1/2 tsp salt, lid on, 8 min, stir twice, until a slice bends
without snapping and edges look translucent, not brown.
2. Whisk eggs, rest of salt, paprika. Tip hot potatoes in,
stir once, rest 2 min: eggs start setting round every slice,
which is what holds the wedges together.
3. Same pan, 1 tsp oil, medium-low. Pour all back, shake
level, lid on, 3 min until edges set and centre wobbles
like set custard.
4. Plate over pan, flip once, slide back, 1 min more. Rest
2 min. Golden outside, soft jammy middle, sweet onion.
PRO TIP: Never brown the potatoes. Pale oil-poached slices
stay silky and cut clean; browned ones turn leathery and
crumble. Flip-shy? Finish under a hot grill 90 seconds."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(f"[{len(CARD)} characters]")

if __name__ == "__main__":
    main()
