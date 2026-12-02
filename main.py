"""The Houseplant's Complaint, One Line.

Writes the single text message the houseplant sends its owner
after a week without water.
"""

import os

TEXT = "I've started eating my own leaves. At this rate you'll come home to a salad and a lawsuit."


def build_line():
    return TEXT


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
