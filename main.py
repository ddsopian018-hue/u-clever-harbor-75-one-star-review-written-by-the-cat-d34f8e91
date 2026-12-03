"""One-Star Review, Written by the Cat.

A house cat tests its owner's keyboard: all 104 keys, twice, and not one
dispenses a treat. The program writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

REVIEW = (
    "I pressed all 104 keys twice this morning and not one dispensed a "
    "single treat. He calls this work. I call it a scam. One star."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
