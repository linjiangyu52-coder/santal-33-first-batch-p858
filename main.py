"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt.

Angle: a first-timer's kitchen-table checklist. Build the base first,
then layer the woody notes, then the softer floral and spice notes.
"""

import os

TITLE = "My First Batch: A Santal 33 Checklist"

# Grams for one 100.0 g batch, in the order a beginner adds them.
INGREDIENTS = [
    ("perfumer's alcohol", 79.0),
    ("distilled water", 1.0),
    ("sandalwood oil", 6.5),
    ("cedar oil", 4.0),
    ("ambrox solution", 2.5),
    ("papyrus accord", 2.0),
    ("iris accord", 2.0),
    ("violet accord", 1.5),
    ("leather accord", 1.0),
    ("cardamom oil", 0.5),
]

NOTES = [
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
]


def build_text():
    lines = [
        TITLE,
        "",
        "Inspired by Santal 33's public notes, not the original formula.",
        "You need a 0.1 g scale, a glass bottle and a spray bottle.",
        "One 100.0 g batch:",
    ]
    lines += [f"- {name}: {grams:.1f} g" for name, grams in INGREDIENTS]
    lines += [
        "",
        "1. At the kitchen table, pour alcohol and water into the bottle.",
        "2. Stir in sandalwood, cedar and ambrox; swirl until clear.",
        "3. Add papyrus, iris, violet, leather and cardamom, one by one.",
        "4. Cap, shake gently for one minute, label it with the date.",
        "5. Macerate 14 days in a dark cupboard, shaking once a day.",
        "6. Rest 3 more days, then decant into the spray bottle.",
        "",
        "Safety: patch test first - dab a little on your inner elbow, "
        "wait 24 hours, and do not use it if skin reddens, itches or "
        "burns. Keep away from eyes, flames and children.",
    ]
    return "\n".join(lines) + "\n"


def validate(text):
    total = round(sum(g for _, g in INGREDIENTS), 1)
    assert total == 100.0, f"grams total {total}, not 100.0"
    assert len(text) <= 1000, f"text is {len(text)} chars, over 1000"
    lowered = text.lower()
    missing = [n for n in NOTES if n not in lowered]
    assert not missing, f"missing notes: {missing}"
    return total


def main():
    text = build_text()
    total = validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"chars={len(text)} total_g={total:.1f}")
    print(text)


if __name__ == "__main__":
    main()
