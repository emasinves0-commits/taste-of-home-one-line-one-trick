"""Taste of Home: One Line, One Trick — writes one home recipe line."""

import os

LINE = (
    "Grandma's Sunday pot roast only tastes like home because she swore "
    "softly in Polish while jamming eight cloves of garlic directly into "
    "the meat before the sear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
