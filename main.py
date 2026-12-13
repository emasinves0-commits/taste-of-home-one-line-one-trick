"""Taste of Home: One Line, One Trick — writes one home recipe line."""

import os

LINE = (
    "Mum's chicken soup tastes like home because she fries the onion skins "
    "in butter until they crackle, then fishes them out before anyone can "
    "accuse her of having a recipe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
