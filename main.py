"""Entry for the 2 A.M. three-ingredient snack recipe.

Writes a short recipe to /output/entry.txt. Only banana, bread
and butter are used, because at 2 A.M. nobody is shopping, and
browning the butter is what turns three plain ingredients into
something that tastes like it took real effort.
"""

import os

TEXT = """2 AM Brown Butter Banana Toast
You need: 1 ripe banana, 1 thick slice sourdough, 1 tbsp salted butter.
1. Melt butter over medium heat until foaming and nutty, about 2 min.
2. Fry the bread in that butter, 1 min per side, until crisp and golden.
3. Mash the banana, spread it thick, warm the toast 30 seconds more.
Crisp edges, salty butter, caramel banana: banana bread, minus the wait."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
