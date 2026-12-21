#!/usr/bin/env python3
"""Good Girl, Inspired — a kitchen perfumery recipe.

Writes the recipe text to /output/entry.txt (falling back to entry.txt
next to this file) and prints it.
"""

import os

RECIPE = """Good Girl, Inspired — my own kitchen take, not the brand's formula. Makes 30.0 g eau de parfum (~15%).
Tools: kitchen scale (0.1 g), glass bottle, coffee filter, spray bottle.
Weigh into the glass bottle: perfumer's alcohol 25.5 g (carrier only), then oils — almond 0.6 g, coffee 0.7 g, tuberose 0.8 g, jasmine sambac 0.7 g, tonka bean 0.6 g, cacao 0.4 g, vanilla 0.7 g. Oils total 4.5 g; batch totals exactly 30.0 g, all in weighable 0.1 g steps.
Almond and coffee open nutty and roasted; tuberose and jasmine sambac form a bright white-flower heart; tonka bean, cacao and vanilla give a warm, sweet base.
Cap, swirl 1 minute until clear. Macerate 14 days cool and dark, swirling daily. Chill 2 hours, filter into the spray bottle, cure 7 more days before wearing.
Safety: cosmetic-grade oils, each within its supplier's skin limit. Patch-test inner elbow 24 hours; stop if redness or itching appears. Keep from flames and eyes."""


def main() -> None:
    text = RECIPE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
