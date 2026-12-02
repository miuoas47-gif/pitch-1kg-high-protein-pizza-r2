#!/usr/bin/env python3
"""The Kilo That Lifts Back -- a 1 kg high-protein pizza, pitched by a program.

Running this file with no arguments prints the pitch to stdout and writes
the same text to pitch.txt next to this file. Everything is deterministic:
the numbers in the pitch are computed from the ingredient table below, so
the protein maths in the text can never drift from the recipe.
"""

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

SLICES = 8


def totals():
    """Add the table up: weight, energy and protein for the whole pizza."""
    weight = sum(item[1] for item in INGREDIENTS)
    kcal = sum(item[2] for item in INGREDIENTS)
    protein = sum(item[3] for item in INGREDIENTS)
    if weight != 1000:
        raise ValueError(f"recipe must weigh exactly 1 kg, got {weight} g")
    return weight, kcal, protein


def layer_lines():
    """One line per layer, for the 'what goes in it' part of the pitch."""
    return "\n".join(
        f"  - {name}: {grams} g, {protein} g protein"
        for name, grams, _kcal, protein in INGREDIENTS
    )


def pitch_text():
    """Build the pitch from the table, so every number in it is computed."""
    weight, kcal, protein = totals()
    per_100g = protein / weight * 100
    per_slice = protein / SLICES
    kcal_per_slice = kcal // SLICES
    return f"""THE KILO THAT LIFTS BACK
A 1 kg high-protein pizza

One kilo. One sitting. No leftovers, no guilt, no maths homework after dinner.

Most pizzas make you choose: eat the whole thing and blow your protein day,
or eat one polite slice and watch everyone else finish the box. This pizza
ends that trade-off. The whole kilo IS the serving -- and it carries
{protein} g of protein. You do not portion it. You do not save half for
tomorrow. You sit down after leg day, you eat a kilogram of pizza, and your
protein target is done before the plate is.

WHAT GOES IN IT

{layer_lines()}

HOW A WHOLE KILO STILL LANDS {protein} g OF PROTEIN

Because every layer pulls its weight. The crust is not a carb mattress: oat
flour, Greek yogurt, egg white and whey bake into a base that already carries
{INGREDIENTS[0][3]} g of protein before a topping touches it. The sauce is not
sugar water: tomatoes blended with cottage cheese add another
{INGREDIENTS[1][3]} g. Then low-fat mozzarella ({INGREDIENTS[2][3]} g), grilled
chicken breast ({INGREDIENTS[3][3]} g) and turkey pepperoni
({INGREDIENTS[4][3]} g) stack lean protein on top, with mushrooms, spinach
and peppers keeping it a real pizza instead of a supplement in disguise.

The maths for the full kilo: {weight} g, about {kcal} kcal, {protein} g of
protein -- {per_100g:.1f} g of protein per 100 g, about {per_slice:.0f} g per
slice ({kcal_per_slice} kcal a slice). A standard takeaway kilo weighs the
same and lands barely three-quarters of the protein with far more fat. Here the
kilo works for you. The weight is the point, not the problem.

WHY IT IS WORTH BAKING

Because the best diet food is the food you actually want to eat. This bakes
in about 25 minutes from ingredients any supermarket sells, costs less than a
delivery, and turns the meal you crave into the meal your training needs:
dinner and recovery in the same box. No willpower required, no second dinner
an hour later, no protein shake chased with regret. Bake it, eat the whole
thing, and let the kilo lift back.
"""


def main():
    text = pitch_text()
    print(text, end="")
    Path(__file__).resolve().parent.joinpath("pitch.txt").write_text(
        text, encoding="utf-8"
    )


if __name__ == "__main__":
    main()
