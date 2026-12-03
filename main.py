#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a complete single-serving omelette recipe to /output/entry.txt:
exact amounts, step-by-step cooking with times and heat, two variations,
and three tips for a fluffy, golden omelette that never turns rubbery.
The gate requires 1-1000 UTF-8 characters; the text is kept under it.
"""

import os

RECIPE = """THE PERFECT ONE-PAN OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp cold butter, 1 tbsp milk, 1/4 tsp salt, a pinch of pepper, 30g grated Gruyere, 2 tbsp ham, 1 tbsp chives.

1. Whisk eggs, milk, salt and pepper 20 seconds until just blended.
2. Melt butter in a 20cm non-stick pan over medium heat for 1 minute, until foaming.
3. Pour in eggs. Stir gently with a spatula for 20 seconds, then leave 30 seconds to set.
4. Scatter cheese and ham over one half. Cook 40 seconds more, until the top is just glossy.
5. Fold in half, slide onto a warm plate, scatter chives, rest 30 seconds, serve.

VARIATIONS
- Mushroom & thyme: swap ham for 3 mushrooms, sauteed 2 minutes first.
- Smoked salmon & dill: swap cheese for 30g cream cheese; add salmon after folding.

TIPS
1. Stop while glossy: leftover heat finishes the eggs, keeping them fluffy, never rubbery.
2. Medium heat only: high heat browns the eggs before the centre sets.
3. A warm plate keeps the omelette golden and stops it sticking.
"""


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
