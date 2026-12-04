#!/usr/bin/env python3
"""One Pan, One Perfect Omelette: a complete recipe as plain text.

The program writes the recipe to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

ENTRY = """Golden Cheddar-Chive Omelette
Ingredients: 3 eggs, 1 tbsp water, 1/8 tsp salt, 2 tsp butter, 1/4 cup cheddar, 1 tbsp chives.
1. Beat eggs, water, salt 20 seconds with a fork, until no white streaks remain.
2. Heat an 8-inch nonstick pan on medium-low 1 minute; add butter, pour in eggs when it foams.
3. After 30-45 seconds, push set edges inward, tilting pan so unset egg fills gaps; stop when the surface is a soft layer.
4. Sprinkle cheddar and chives over half; cook 30-60 seconds more until set, then fold out. Judge by the egg, not the timer.
Variations: Mushroom & miso Swiss: cook 1/4 cup mushrooms 3-4 min in 1 tsp oil until dry, 1/2 tsp white miso stirred in off heat; swap cheddar/chives for 1/4 cup Swiss, omit salt. Pepper, feta & lemon: swap cheddar/chives for 2 tbsp roasted red pepper (dry), 2 tbsp feta, 1/4 tsp lemon zest.
Tips: Butter foaming = ready; if it browns, lower the heat. Grate cheese fine; keep fillings dry. Plate at once when set; never leave it in the pan."""

OUT_PATH = "/output/entry.txt"
TOP = 1000
BOTTOM = 1


def check_recipe(text):
    """Refuse a recipe the gate would reject: blank, or outside 1-1000 chars."""
    if text.strip() == "":
        raise SystemExit("omelette recipe is blank")
    count = len(text)
    if count > TOP or count < BOTTOM:
        raise SystemExit("omelette recipe is %d chars; the gate wants 1-1000" % count)


def main():
    check_recipe(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
