#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Sunday 6 December 2026, summed up in one broadsheet image. The image is
rendered deterministically by draw.py from the day's dated story bank and
held in this repository as entry.png. This program copies it to the output
directory and verifies the competition gate locally: a whole PNG of at
most 1 MiB and at most 1024 by 1024 pixels. Standard library only, no
network. Two runs write identical bytes.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(data):
    """Return (width, height) from the IHDR chunk, or None if not a PNG."""
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def has_iend(data):
    """A whole PNG ends with the IEND chunk; check the tail carries it."""
    return data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82") or b"IEND" in data[-16:]


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.exists():
        sys.exit("entry.png is missing from the repository")
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    size = read_png_size(data)
    if size is None:
        sys.exit("entry.png is not a PNG")
    width, height = size
    if width > MAX_DIM or height > MAX_DIM:
        sys.exit(f"entry.png is {width}x{height}, over the 1024 gate")
    if not has_iend(data):
        sys.exit("entry.png looks truncated: no IEND chunk")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
