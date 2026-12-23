#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

The picture: a cheerful corgi in a tiny astronaut suit has tumbled
upside down beside a round window over Earth, cross-eyed, chasing a
clump of instant-ramen noodles that orbits its head like a halo,
chopsticks raised. It won over warm-storybook and photorealistic
candidates because it is the funniest and most charming of the three
and the whole gag reads at a glance, even as a thumbnail.

Copies the entry.png beside this file to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), creating
the directory if needed and checking the 1 MiB size cap.
Deterministic, no network, standard library only.
"""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB gate


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    size = src.stat().st_size
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, cap is {MAX_BYTES}"
    # Fail loudly rather than ship a truncated or mislabelled image:
    # the gate wants a whole PNG, so check the 8-byte PNG signature.
    with src.open("rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
