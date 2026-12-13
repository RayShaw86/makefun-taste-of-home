"""Taste of Home: one line, one trick entry."""
import os

ENTRY = "Mom's tomato egg noodles: fry the eggs first in smoking-hot oil until the edges lace and crisp, then let the tomatoes collapse into them — that burnt-gold edge is the whole childhood."


def main():
    # Final entry: dish plus the one trick that makes it home.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
