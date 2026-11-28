#!/usr/bin/env python3
"""Entrypoint for the 28 November 2026 world-news image.

Standard library only. Copies the pre-rendered entry.png shipped in
this repository into the output directory and verifies the copy:
identical SHA-256, at most 1 MiB, valid PNG signature, an IHDR chunk
describing a 1024x1024 image, a valid CRC on every chunk, and a
trailing IEND chunk.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    sys.stderr.write("error: %s\n" % message)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        with open(SOURCE, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return fail("cannot read entry.png: %s" % exc)

    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit"
                    % len(data))
    if not data.startswith(PNG_MAGIC):
        return fail("entry.png does not start with the PNG signature")

    # Walk the PNG chunks: the first must be IHDR (1024x1024), every
    # chunk must be whole and carry a valid CRC, and the last must be
    # IEND.
    pos = len(PNG_MAGIC)
    first = True
    last_type = None
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 12 + length
        if end > len(data):
            return fail("truncated PNG chunk %r" % ctype)
        stored_crc, = struct.unpack(">I", data[end - 4:end])
        actual_crc = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            return fail("bad CRC on PNG chunk %r" % ctype)
        if first and ctype != b"IHDR":
            return fail("first PNG chunk is %r, not IHDR" % ctype)
        if first:
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
            if (width, height) != (1024, 1024):
                return fail("image is %dx%d, not 1024x1024"
                            % (width, height))
        first = False
        last_type = ctype
        pos = end
    if pos != len(data):
        return fail("trailing bytes after the last PNG chunk")
    if last_type != b"IEND":
        return fail("last PNG chunk is %r, not IEND" % last_type)

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    try:
        with open(target, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write %s: %s" % (target, exc))

    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != \
            hashlib.sha256(data).hexdigest():
        return fail("written copy does not match entry.png")

    print("wrote %s (%d bytes, sha256 %s)"
          % (target, len(written), hashlib.sha256(written).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
