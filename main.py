#!/usr/bin/env python3
"""Entry for make.fun bounty: One Image: The Cat Who Definitely Didn't Touch the Sofa.

Copies the pre-generated image (cat.jpg) to /output/entry.png and validates
it against the gate: a whole JPEG, at most 1,048,576 bytes, at most 1024x1024.
Python standard library only.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg")


def output_path():
    """Output location; overridable with the ENTRY_OUTPUT_DIR env var for local testing."""
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def read_jpeg_dimensions(path):
    """Parse width/height from a JPEG file using only the standard library.

    Walks the JPEG markers until the Start Of Frame marker (0xC0-0xCF,
    excluding 0xC4/0xC8/0xCC) that carries height and width.
    Raises ValueError if the file is not a readable JPEG.
    """
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker (FFD8)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("not a JPEG: bad marker prefix at offset %d" % pos)
        marker = data[pos + 1]
        if marker == 0xD9:  # EOI: no SOF found
            break
        if marker == 0xDA:  # SOS: image data follows, no SOF after this
            break
        if marker in (0x01,) or 0xD0 <= marker <= 0xD7:  # standalone markers
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("not a JPEG: truncated segment at offset %d" % pos)
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            raise ValueError("not a JPEG: bad segment length at offset %d" % pos)
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            if length < 7:
                raise ValueError("not a JPEG: short SOF segment")
            height = struct.unpack(">H", data[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", data[pos + 7:pos + 9])[0]
            return width, height
        pos += 2 + length
    raise ValueError("not a JPEG: no SOF marker found")


def validate(path):
    """Validate the output file against the gate. Raises SystemExit on failure."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        sys.exit("FAIL: %s is %d bytes, over the 1,048,576-byte limit" % (path, size))
    with open(path, "rb") as f:
        data = f.read()
    if not data.endswith(b"\xff\xd9"):
        sys.exit("FAIL: %s is not a whole JPEG: missing EOI marker (FFD9)" % path)
    if data != open(SOURCE, "rb").read():
        sys.exit("FAIL: %s differs from source %s: copy is not byte-identical" % (path, SOURCE))
    width, height = read_jpeg_dimensions(path)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        sys.exit(
            "FAIL: %s is %dx%d, over the 1024x1024 limit" % (path, width, height)
        )
    print("OK: %s is a valid JPEG, %dx%d, %d bytes" % (path, width, height, size))


def main():
    src = SOURCE
    if not os.path.isfile(src):
        sys.exit("FAIL: source image not found: %s" % src)
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest)
    validate(dest)


if __name__ == "__main__":
    main()
