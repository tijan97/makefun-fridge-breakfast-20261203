"""Fridge Raid Breakfast entry: write the recipe to /output/entry.txt.

Stdlib only. The gate requires /output/entry.txt to be UTF-8 text of
1 to 1000 characters, not only white space.
"""

import os

ENTRY = """Golden Sunrise Scramble - the 10-minute, one-pan breakfast that turns fridge leftovers into proper fuel.

Ingredients (1 serving):
- 2 large eggs
- 40 g rolled oats
- 100 g frozen mixed veg (peas, sweetcorn, peppers)
- 1 slice of bread
- 100 g Greek yogurt
- 1 tsp oil or butter
- Salt, pepper and a pinch of paprika

Steps:
1. Heat the oil in a pan over medium heat and fry the frozen veg for 2 minutes until hot and sizzling.
2. Stir in the oats and 120 ml water, then simmer for 2 minutes until thick and creamy.
3. Push everything to one side, crack in the eggs and scramble for 1-2 minutes until just set.
4. Fold the eggs through the oats and season well with salt, pepper and paprika.
5. Toast the bread (toaster or a dry pan) while everything cooks, so it all lands hot at once.
6. Serve hot with a cool dollop of yogurt on top - it cuts the smoky paprika perfectly - and the toast on the side.

Protein: about 30 g per serving. Ready in 10 minutes, one pan, no washing-up mountain."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, "entry length %d" % len(text.strip())
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text.strip())))


if __name__ == "__main__":
    main()
