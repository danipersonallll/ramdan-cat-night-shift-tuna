#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Writes the bundled 1024x1024 picture to entry.png in the output
directory. One frame, one employee: an orange tabby in a teal vest
behind the checkout counter at three in the morning, paw on the
barcode scanner, scanning a single can of tuna for nobody. The
clock on the counter says three. The coffee mug has a paw print
on it and steam still rising. His name tag is blank, because the
night shift does not do introductions. Outside the window the
street is dark and wet; inside, the snack shelves glow like a
small, patient city that only he is awake enough to guard.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("picture.jpg")
    size = source.stat().st_size
    assert 0 < size <= 1048576, size
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
