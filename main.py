#!/usr/bin/env python3
"""Write the one-line pancake recipe entry."""
import os

TEXT = (
    "Whisk 1 cup flour + 1 tsp baking powder + \u00bd tsp soda into "
    "\u00be cup buttermilk and 1 egg, rest 10 min, ladle onto a medium "
    "buttered pan, flip when bubbles pop, and leave lumps for tall cakes."
)


def main() -> None:
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 200, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
