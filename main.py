#!/usr/bin/env python3
"""Two a.m. snack: crisp kimchi rice, three pantry things only.

This little program does one job and does it plainly: it holds the
finished recipe text, checks that the text still fits the contest
length gate, and drops it into the output folder as entry.txt.
No network, no randomness, nothing clever hiding in the corners.
"""

import os
import stat
import sys
from pathlib import Path

# The recipe itself, word for word. Cold rice plus kimchi plus a
# spoon of sesame oil; the pan does the rest of the talking.
MIDNIGHT_PLATE = (
    "Crispy Kimchi Rice\n"
    "3 things: 200 g cold leftover rice, 80 g kimchi plus 2 tbsp of its juice, 1 tsp sesame oil.\n"
    "Chop the kimchi small; break up rice clumps with damp fingers. Heat oil in a nonstick pan on medium, fry kimchi 2 minutes until edges darken and smell sweet, then stir in rice and juice. Press into a flat 1 cm cake and leave it alone 3 minutes: the bottom turns golden and crisp, the top stays chewy. Scrape up in big shards, crust side up.\n"
    "Cold rice is the trick: fresh rice steams into mush, and kimchi juice seasons it, so no soy sauce is needed. Older kimchi fries sweetest."
)

# Contest ceiling for this round, counted two ways on purpose.
CEILING = 600


def measure_both_ways(recipe_text):
    """Return (character count, byte count) for a piece of text.

    Characters are what a reader sees; bytes are what the file
    actually weighs once encoded as UTF-8. The gate cares about
    both, so we never trust just one of them.
    """
    seen_by_eye = len(recipe_text)
    weighed_on_disk = len(recipe_text.encode("utf-8"))
    return seen_by_eye, weighed_on_disk


def insist_it_fits(recipe_text):
    """Refuse to ship anything that busts the ceiling.

    Raises SystemExit with a plain explanation instead of writing
    a too-long entry and letting the judges throw it away.
    """
    chars, octets = measure_both_ways(recipe_text)
    if chars > CEILING or octets > CEILING:
        raise SystemExit(
            "recipe too long: %d chars / %d bytes (limit %d)"
            % (chars, octets, CEILING)
        )
    return chars, octets


def pick_destination():
    """Where should entry.txt land?

    The runner may hand us a folder through MAKEFUN_OUTPUT_DIR.
    When it stays silent we fall back to /output, which is where
    the grading box expects to find things.
    """
    handed_to_us = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if handed_to_us:
        return Path(handed_to_us)
    return Path("/output")


def serve_the_recipe():
    """Check the text, write it out, and echo it to stdout."""
    chars, octets = insist_it_fits(MIDNIGHT_PLATE)

    folder = pick_destination()
    folder.mkdir(parents=True, exist_ok=True)
    plate_path = folder / "entry.txt"

    # Write bytes ourselves so no platform newline translation
    # can sneak in and change the length behind our back.
    payload = MIDNIGHT_PLATE.encode("utf-8")
    plate_path.write_bytes(payload)

    # Ordinary readable permissions, nothing exotic.
    os.chmod(plate_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    # Read it straight back: if the bytes on disk differ from the
    # recipe we checked, something went wrong and we say so loudly
    # rather than handing over a quietly corrupted entry.
    if plate_path.read_bytes() != payload:
        raise SystemExit("entry.txt on disk does not match the checked recipe")

    # A short receipt on stderr; the recipe itself owns stdout.
    print("wrote %s (%d chars / %d bytes)" % (plate_path, chars, octets),
          file=sys.stderr)
    sys.stdout.write(MIDNIGHT_PLATE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(serve_the_recipe())
