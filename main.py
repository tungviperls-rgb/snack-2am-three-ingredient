#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe to entry.txt."""

import os
import stat

ENTRY = """Lacy Cheese Egg Wrap
3 things: 1 flour tortilla, 1 egg, 1/3 cup shredded cheddar.
Scatter the cheddar in a tortilla-size circle in a dry nonstick pan over medium-high heat. Crack the egg into the center. When the cheese edges turn deep gold and lacy and the white is set, about 90 seconds, lay the tortilla on top, press gently, flip, and crisp 30 seconds. Fold in half, cheese-lace outside, and rest 20 seconds so the lace sets shatter-crisp.
Crisp salty cheese, jammy yolk, chewy wrap. One pan, no oil needed: the cheese brings its own fat."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    text = ENTRY + "\n"
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text, end="")


if __name__ == "__main__":
    main()
