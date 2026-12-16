"""Midnight Indomie Egg-and-Cheese Pan Cake entry.

Writes one three-ingredient 2 AM snack recipe to /output/entry.txt.
"""

import os

ENTRY = (
    "Midnight Indomie Egg-and-Cheese Pan Cake (3 ingredients, 7 minutes). "
    "Ingredients: 1 pack instant fried noodles with its seasoning, 1 egg, "
    "1 slice processed cheese. 1. Boil noodles 90 seconds, drain completely. "
    "2. Beat egg in the empty pot, stir in seasoning and hot noodles. "
    "3. Dry nonstick pan on medium, press flat, cheese on top. "
    "4. Cook 3 minutes until the bottom is crisp and lacy, fold like an "
    "omelette, eat from the pan at 2 a.m. standing up."
)


def validated_entry(text=ENTRY):
    """Return the recipe only if it fits the 1-600 character gate."""
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 600:
        raise ValueError(
            f"entry must be 1-600 characters, got {len(cleaned)}"
        )
    return cleaned


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validated_entry())


if __name__ == "__main__":
    main()
