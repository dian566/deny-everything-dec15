#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Deny Everything: The Golden
Retriever Sofa Cushion Contest".

The picture lives in this repository as dog.png, drawn by draw.py:
a golden retriever planted proudly in the crater of a sofa cushion
that has well and truly exploded, white fluff drifting everywhere,
one tuft worn on its head like a powdered wig, eyes slid sideways
in perfect innocence, a crooked picture frame behind it, and the
caption delivering the denial out loud: "It was like that when I
got here." The burst seam, the drift of fluff, the seat the dog has
chosen and the look on its face carry the whole joke.

This program copies that file to /output/entry.png, so the bytes
the judge sees are the bytes in this repository. Deterministic:
no randomness, no clock, no network, no input.
"""

import os
import shutil
import struct
import zlib

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.png")
OUT_FILE = "/output/entry.png"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_DIM = 1024         # gate: at most 1024 by 1024 pixels


def check_png(path):
    """Confirm the source is a whole PNG inside the gate limits.

    Returns (width, height, size_bytes), or raises ValueError with
    the reason the gate would refuse it: over the byte cap, not a
    PNG, over the dimension cap, or a truncated/corrupt chunk
    (every chunk's CRC is verified, so a damaged file is caught
    here instead of failing the whole-image check after submit).
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("image is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(
            "image is %dx%d, over the 1024x1024 cap" % (width, height))
    pos = 8
    saw_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(
                "truncated %s chunk" % ctype.decode("ascii", "replace"))
        stored = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual = zlib.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError(
                "corrupt %s chunk" % ctype.decode("ascii", "replace"))
        if ctype == b"IEND":
            saw_iend = True
            break
        pos = end
    if not saw_iend:
        raise ValueError("missing IEND chunk: image is not whole")
    return width, height, len(data)


def main() -> int:
    width, height, size = check_png(SOURCE)
    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    shutil.copyfile(SOURCE, OUT_FILE)
    print("checked dog.png: %dx%d, %d bytes, inside the gate"
          % (width, height, size))
    print("wrote %s (%d bytes)" % (OUT_FILE, os.path.getsize(OUT_FILE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
