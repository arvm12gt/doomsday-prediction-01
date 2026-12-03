"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single deterministic one-line doomsday prediction to
/output/entry.txt. The line anchors doomsday on asteroid Apophis's real,
checkable close-approach date (April 13, 2029) and races the end of the
world against Elon Musk's Mars rocket, ending on the result that the
losing rocket still gets a parking ticket.
"""

import os

ENTRY = (
    "The world ends on April 13, 2029, when asteroid Apophis finally keeps "
    "its appointment \u2014 beating Elon Musk's Mars rocket by eleven minutes, "
    "and the rocket still gets a parking ticket."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Create the output directory if missing; never remove, rename, or
    # chmod the directory itself. Clear only its entries (regular files).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
