"""Sicilian Sparkle: a Coco Mademoiselle-inspired DIY perfume recipe."""

import os

RECIPE = (
    'Sicilian Sparkle: a Coco Mademoiselle-inspired 15ml spray (original '
    'blend, not the formula). You need a dark glass spray bottle, a pipette, '
    "and 12.5ml perfumer's alcohol. Add 43 drops base-first: patchouli 5, "
    'white musk fragrance oil 3, vanilla 3, vetiver 2. Heart: May rose 9, '
    'jasmine 5, lychee fragrance oil 4. Top: Sicilian orange 6, FCF bergamot '
    '6. Cap, shake 30 seconds, rest dark 48 hours, shaking daily; wearable on '
    'day two, rounder after a week. My twist: hold back 2 more orange drops '
    '(45 total) and add them on day two - the citrus sparkle lands fresh over '
    'the rose-lychee heart and patchouli-musk base instead of fading. Too '
    'sharp? One more vanilla drop. Patch-test 24h; flammable, avoid eyes, '
    'broken skin and sun on sprayed skin; keep from children.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE.strip() + "\n")


if __name__ == "__main__":
    main()
