#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry for make.fun.

Copies the bundled cat photo to the grader's output directory as
/output/entry.png ($MAKEFUN_OUTPUT_DIR overrides the directory).

Standard library only (os + shutil): no PIL, no network, no clock,
no secrets. The photo itself is the entry; this program only delivers
it, unchanged, to where the gate scorer reads it.
"""
import os
import shutil

MAX_BYTES = 1_048_576  # gate cap: 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, OUTPUT_NAME)

    with open(source, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)

    # Verify the copy before reporting success: a truncated or partial
    # write must fail loudly here, never reach the gate scorer as a
    # corrupt file.
    with open(dest, "rb") as f:
        dest_magic = f.read(8)
    if dest_magic != PNG_MAGIC:
        raise SystemExit("output entry.png failed verification: bad PNG magic")
    dest_size = os.path.getsize(dest)
    if dest_size != size:
        raise SystemExit(
            f"output entry.png failed verification: {dest_size} bytes, "
            f"expected {size}"
        )
    print(f"wrote {dest} ({size} bytes, verified)")


if __name__ == "__main__":
    main()
