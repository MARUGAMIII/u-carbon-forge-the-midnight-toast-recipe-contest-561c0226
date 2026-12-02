#!/usr/bin/env python3
"""Midnight Shoyu-Honey Butter Toast.

Writes one toast recipe to /output/entry.txt for make.fun's
"The Midnight Toast Recipe Contest".

One slice of bread, four ordinary pantry ingredients
(butter, honey, soy sauce, chilli flakes), no special equipment,
ready in three minutes. Deterministic, standard library only,
no network access.
"""

import os

RECIPE = """Midnight Shoyu-Honey Butter Toast
Take 1 thick slice of white bread. Spread 1 tbsp soft butter edge to edge. Toast butter-side down in a dry pan, medium heat, 2 minutes until deeply golden; flip for 1 minute more. While hot, drizzle 1 tsp honey and 1 tsp soy sauce over it \u2014 they melt into a glossy, salty-sweet glaze that soaks into the crumb. Don't flinch at the soy sauce: on hot butter it turns to salty toffee. Finish with a pinch of chilli flakes. Bite in: buttery crunch, warm toffee, a slow chilli glow. Three minutes, one pan. Judge, this is the toast you dream about at 2 a.m."""


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
