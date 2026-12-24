#!/usr/bin/env python3
"""Write one vivid five-minute high-protein snack bowl recipe."""

import os

ENTRY = (
    "4-min spicy tuna & jammy egg bowl: mash tuna with mayo, hot sauce, "
    "mustard & lemon; fold in 2 microwave eggs; top crunchy cucumber, "
    "sesame — creamy, tangy, fiery, ~38g protein."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
