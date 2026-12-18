"""Cheese From the Bag: one line about the fridge at midnight."""

import os

ENTRY = (
    "Mina says she only opens the fridge at midnight for water, which is why "
    "at 12:12 she was eating shredded cheese from the bag like a raccoon "
    "with a mortgage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
