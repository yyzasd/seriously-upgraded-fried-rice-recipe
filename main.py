#!/usr/bin/env python3
"""Entry for make.fun: The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt (primary)
and to output/entry.txt beside this file (local verification).
Standard library only: no network, no clock, no randomness.

The recipe (v3, fresh angle): gochujang-honey chicken fried rice
for two in 15 minutes -- chicken thigh marinated in a sweet-spicy
gochujang and honey sauce, kimchi fried until its edges caramelise,
day-old rice crisped in a smoking wok, finished with a fried egg,
sesame and lime. A Korean-inspired upgrade that never leans on the
usual soy-and-egg formula, with two variations and three tips for
grains that stay separate, smoky and never soggy.
"""

import os

TITLE = "Gochujang-Honey Chicken Fried Rice -- serves 2, 15 min."

SAUCE = (
    "Sauce: 1 tbsp gochujang, 1 tbsp honey, 1 tsp rice vinegar, "
    "1 tsp soy, 1 tsp sesame oil, 1 tbsp kimchi juice."
)

NEED = (
    "You need: 2 cups cold day-old rice, 200 g chicken thigh, diced, "
    "1/2 cup chopped kimchi, 2 eggs, 2 spring onions, 2 garlic cloves, "
    "1 tbsp oil, sesame, 1 lime."
)

STEPS = (
    "1. Toss chicken in half the sauce; sear in a smoking wok "
    "3 minutes until charred, set aside.\n"
    "2. Fry garlic 20 seconds in oil, then kimchi 1 minute until "
    "caramelised.\n"
    "3. Add rice; press flat, leave 1 minute to crisp, then toss.\n"
    "4. Pour the rest of the sauce around the wok's edge; toss "
    "1 minute until glossy red.\n"
    "5. Fold chicken back in with spring onions; top with a fried "
    "egg, sesame and lime."
)

EXTRAS = (
    "Variations: firm tofu and extra honey instead of chicken; "
    "or prawns with lime zest and coriander.\n"
    "Tips: cold rice from the fridge, never fresh; let rice sit "
    "still to crisp, don't stir constantly; sauce goes around the "
    "hot edge, never straight on the rice."
)

RECIPE = "\n\n".join([TITLE, SAUCE + "\n" + NEED, STEPS, EXTRAS])


def destinations():
    """Where the entry goes: the grader's /output first, then local."""
    here = os.path.dirname(os.path.abspath(__file__))
    return ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]


def write_entry(text):
    for path in destinations():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            # A missing /output must not crash the run.
            continue


def main():
    # Fail loudly rather than silently writing an entry the sealed
    # scorer would score 0 for being outside the 1-1000 character gate.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(
            "recipe must be 1-1000 characters, got %d" % len(RECIPE)
        )
    write_entry(RECIPE)


if __name__ == "__main__":
    main()
