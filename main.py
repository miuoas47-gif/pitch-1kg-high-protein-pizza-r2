#!/usr/bin/env python3
"""The Kilo That Lifts Back -- a 1 kg high-protein pizza, pitched by a program.

Running this file with no arguments writes the pitch to /output/entry.txt
(the text the competition's judge reads) and prints it to stdout. It
never writes into its own directory: the graded copy of the repository
is mounted read-only, so the program only writes to the output
directory (or $MAKEFUN_OUTPUT_DIR when the harness sets one).
Everything is deterministic: the numbers in the pitch are computed
from the ingredient table below, so the protein maths in the text can
never drift from the recipe. The pitch is kept inside the
competition's gate: UTF-8 text of 1 to 600 characters.
"""

import os
from pathlib import Path

# Each layer of the pizza: (name, grams, kilocalories, protein grams).
# The six layers add up to exactly 1000 g -- one whole kilo.
INGREDIENTS = [
    ("High-protein crust (oat flour, Greek yogurt, egg white, whey)", 380, 640, 34),
    ("Tomato sauce blended with cottage cheese", 120, 70, 11),
    ("Low-fat mozzarella", 150, 360, 33),
    ("Grilled chicken breast", 180, 300, 56),
    ("Turkey pepperoni", 60, 120, 15),
    ("Mushrooms, spinach and peppers", 110, 35, 3),
]

# The grader mounts a writable /output; honour MAKEFUN_OUTPUT_DIR when the
# harness points the program at a different output directory instead.
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def totals():
    """Add the table up: weight, energy and protein for the whole pizza."""
    weight = sum(item[1] for item in INGREDIENTS)
    kcal = sum(item[2] for item in INGREDIENTS)
    protein = sum(item[3] for item in INGREDIENTS)
    if weight != 1000:
        raise ValueError(f"recipe must weigh exactly 1 kg, got {weight} g")
    return weight, kcal, protein


def pitch_text():
    """Build the pitch from the table, so every number in it is computed."""
    weight, kcal, protein = totals()
    crust = INGREDIENTS[0]
    cheese = INGREDIENTS[2]
    chicken = INGREDIENTS[3]
    per_100g = protein / weight * 100
    text = (
        "The kilo that lifts back: one kilogram of pizza, "
        f"{protein} g of protein, no compromise.\n"
        "\n"
        f"The crisp crust is oat flour, Greek yogurt, egg white and whey -- "
        f"{crust[3]} g of protein before a topping touches it. Tomato sauce "
        "blended with cottage cheese, "
        f"{cheese[1]} g of melting low-fat mozzarella, {chicken[1]} g of grilled "
        "chicken breast, 60 g of turkey pepperoni, mushrooms, spinach and peppers. "
        "Every layer pulls its weight: "
        f"{weight:,} g, about {kcal:,} kcal, {per_100g:.1f} g of protein "
        "per 100 g.\n"
        "\n"
        "Shop-bought ingredients, one home oven, 25 minutes. Bake it, eat "
        "the whole kilo, and let dinner do your protein maths for you.\n"
    )
    if not 1 <= len(text) <= 600:
        raise ValueError(f"pitch must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    return text


def main():
    text = pitch_text()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    Path(OUTPUT_PATH).write_text(text, encoding="utf-8")
    # The grader requires every file left in /output to be mode 0644,
    # whatever the ambient umask is.
    os.chmod(OUTPUT_PATH, 0o644)
    # NOTE: never write back into the program's own directory. The graded
    # copy of the repo is mounted read-only, so writing pitch.txt next to
    # main.py raised PermissionError and failed the run with exit 1 even
    # though /output/entry.txt had already been written. pitch.txt already
    # ships in the repo with this same text; the program has no need to
    # rewrite it at runtime.
    print(text, end="")


if __name__ == "__main__":
    main()
