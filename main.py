"""Emit the Sicilian Sparkle recipe as the contest entry text.

The blend is assembled from fragments, layer by layer, mirroring how
the perfume itself is built: base notes first, then heart, then top.
"""

import os

# Opening: what the bottle is, and what a beginner needs on the bench.
OPENING = [
    "Sicilian Sparkle: a Coco Mademoiselle-inspired 15ml spray",
    "(original blend, not the formula).",
    "You need a dark glass spray bottle, a pipette,",
    "and 12.5ml perfumer's alcohol.",
]

# Base layer goes in first so the deep notes anchor the blend.
BASE = [
    "Add 43 drops base-first: patchouli 5,",
    "white musk fragrance oil 3, vanilla 3, vetiver 2.",
]

# Heart layer: the rose-led floral core with its lychee lift.
HEART = [
    "Heart: May rose 9, jasmine 5,",
    "lychee fragrance oil 4.",
]

# Top layer: the citrus sparkle that greets the nose first.
TOP = [
    "Top: Sicilian orange 6,",
    "FCF bergamot 6.",
]

# Resting: short and beginner-friendly, wearable within two days.
RESTING = [
    "Cap, shake 30 seconds, rest dark 48 hours, shaking daily;",
    "wearable on day two, rounder after a week.",
]

# The twist: two orange drops are saved for day two, added fresh.
TWIST = [
    "My twist: hold back 2 more orange drops (45 total)",
    "and add them on day two - the citrus sparkle lands fresh",
    "over the rose-lychee heart and patchouli-musk base",
    "instead of fading.",
]

# Finishing notes: one adjustment tip, then the safety line.
FINISH = [
    "Too sharp? One more vanilla drop.",
    "Patch-test 24h; flammable, avoid eyes, broken skin",
    "and sun on sprayed skin; keep from children.",
]

LAYERS = [OPENING, BASE, HEART, TOP, RESTING, TWIST, FINISH]


def build_entry() -> str:
    """Flatten the layers in order into one recipe paragraph."""
    return " ".join(fragment for layer in LAYERS for fragment in layer)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
