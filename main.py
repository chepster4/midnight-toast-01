"""Midnight Hot-Honey Toast - make.fun entry.

Writes one toast recipe (1 slice of bread + exactly 4 pantry
ingredients) to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run. Standard library only.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Toast: one thick slice of sourdough, buttered "
    "like you mean it. Ingredients: 1 slice sourdough; 1 tbsp salted "
    "butter; 1 tsp honey; a pinch of chilli flakes. Four things, no "
    "gadgets. Butter it edge to edge. Fry butter-side down in a dry "
    "pan, medium heat, 2 minutes, until the crust crackles and the "
    "crumb turns deep gold. Flip, drizzle sticky honey in slow ribbons so it pools "
    "in the craters, scatter chilli, wait 30 seconds while the heat "
    "blooms it. Bite in: salty butter, floral honey, warm chilli hum. "
    "Sweet, salty, spicy, gone in four bites. Five minutes, one pan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
