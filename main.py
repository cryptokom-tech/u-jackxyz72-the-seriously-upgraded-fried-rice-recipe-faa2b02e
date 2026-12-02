"""Seriously Upgraded Fried Rice entry for make.fun.

Writes one complete fried rice recipe to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Charred-Scallion Kecap Fried Rice (serves 2)\n"
    "Start: 400g cold cooked rice. Sauce: 2 tbsp kecap manis, 1 tbsp "
    "soy, 2 tsp fish sauce, 1 tsp lime juice, 1/2 tsp white pepper. "
    "Protein: 150g chicken thigh, 1cm cubes. Veg: 80g peas, 60g carrot "
    "(5mm dice), 80g shredded cabbage. Egg: 2 eggs, pinch of salt. "
    "Aromatics: 3 shallots sliced, 3 garlic cloves minced, 2 red "
    "chillies sliced, 4 spring onions (3cm).\n"
    "1) Medium heat: fry shallots in 2 tbsp oil 3-4 min till crisp gold; "
    "lift out, keep oil. 2) High heat: char spring onions 1 min; chicken "
    "in, sear 3 min. 3) Carrot, cabbage 2 min; push aside, scramble eggs "
    "30 sec. 4) Rice in, spread flat 1 min untouched for smoky crust; "
    "toss 2 min. 5) Sauce round hot wok edge, toss 1 min; peas 30 sec. "
    "Top with shallots, lime.\n"
    "Variations: prawns 120g for chicken (1 min); tofu + 1 tsp smoked "
    "paprika, no fish sauce.\n"
    "Tips: 1) Cold dry rice; tray fresh rice 20 min. 2) Single layer, "
    "no stirring first minute. 3) Sauce last, round the edge: grains "
    "fry, never steam."
)


def validate(entry: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1-1000 characters."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1-1000")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")
    return entry


def main() -> int:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
