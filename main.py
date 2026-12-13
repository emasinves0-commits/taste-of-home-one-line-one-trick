"""Taste of Home: One Line, One Trick — writes one home recipe line."""

import os

LINE = (
    "Dad's crispy pork belly tastes like home because he spoons "
    "smoking-hot fat over the skin at the table until it crackles like "
    "applause, and we sit forks-up, waiting for the pork's permission."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
