"""One Word for the Boss -- make.fun bounty entry.

Writes exactly one word describing the boss to /output/entry.txt.
Standard library only; deterministic output.
"""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("Dementor")


if __name__ == "__main__":
    main()
