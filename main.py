#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe to entry.txt."""

import os
import stat

ENTRY = """Crushed-Chip Omelette
3 things: 1 1/2 cups crushed plain potato chips (40 g), 2 eggs, 1/3 cup shredded mozzarella.
Beat the eggs, stir in the chips, and rest 2 minutes: the chips soften like potatoes but keep crisp edges. Pour into a dry 8-inch nonstick pan over medium-low, scatter the mozzarella, cover, and cook 2 to 3 minutes, until the center just sets and the cheese stretches. Fold in half; rest 30 seconds so the center stays custardy, not runny.
No salt, no oil: the chips bring both, and mild mozzarella keeps the salt in check. Crush to thumbnail pieces, not crumbs, or they vanish."""

GATE = 600


def main() -> None:
    if len(ENTRY) > GATE or len(ENTRY.encode("utf-8")) > GATE:
        raise ValueError("entry exceeds the 600-character gate")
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
