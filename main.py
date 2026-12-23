#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table — beginner DIY perfume recipe entry."""

import os
import stat

RECIPE = """Santal 33 at the Kitchen Table — a beginner DIY perfume (100g batch)

You need a clean glass bottle, a scale, and patience.

Weigh out:
- Perfumer's alcohol: 80g
- Sandalwood oil: 6g
- Cedarwood oil: 4g
- Cardamom oil: 1.5g
- Violet leaf absolute: 1g
- Iris butter: 1.5g
- Leather accord: 2g
- Ambroxan: 1g
- Musk: 3g

Gently warm the alcohol in a water bath (never over a flame) and dissolve
the ambroxan and iris butter in it, swirling until clear. Let it cool
completely, then add the remaining oils one at a time, swirling after
each. Cap tightly and label the bottle with the mixing date.

Macerate 3-4 weeks in a dark cupboard, shaking gently every few days.
Filter through a coffee filter into a clean spray bottle, then let it
cure one more week before wearing.

Safety: patch test on your inner wrist and wait 24 hours before use.
Keep away from eyes, flames, children, and broken skin. Not the original,
just a cozy kitchen-table tribute — spray, smile, and make it your own.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()

