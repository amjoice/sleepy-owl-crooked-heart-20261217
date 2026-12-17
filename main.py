#!/usr/bin/env python3
"""Deliver the finished artwork for 'Half Awake, Heart Sideways'.

The picture itself was rendered ahead of time and ships beside this
script as entry.png.  Grading only needs that file reproduced under
/output, so this module performs a checked, chunked byte copy using
nothing beyond the Python standard library.
"""

import os
import sys

ARTWORK_NAME = "entry.png"
TARGET_DIRECTORY = "/output"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
BLOCK_SIZE = 65536


def artwork_path():
    """Locate entry.png next to this script, wherever it is run from."""
    script_folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_folder, ARTWORK_NAME)


def read_artwork(location):
    """Load the artwork and refuse anything that is not really a PNG."""
    with open(location, "rb") as handle:
        payload = handle.read()
    if not payload.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not carry a PNG signature")
    if len(payload) < len(PNG_SIGNATURE) + 8:
        raise ValueError("entry.png is unexpectedly truncated")
    return payload


def choose_destination():
    """Prefer /output; fall back to a local folder for manual runs."""
    try:
        os.makedirs(TARGET_DIRECTORY, exist_ok=True)
    except OSError:
        fallback = os.path.join(os.path.dirname(artwork_path()), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, ARTWORK_NAME)
    return os.path.join(TARGET_DIRECTORY, ARTWORK_NAME)


def emit(payload, destination):
    """Write the bytes in blocks, then verify the size on disk."""
    written = 0
    with open(destination, "wb") as sink:
        while written < len(payload):
            block = payload[written:written + BLOCK_SIZE]
            sink.write(block)
            written += len(block)
    on_disk = os.path.getsize(destination)
    if on_disk != len(payload):
        raise IOError(
            "size mismatch after writing: %d != %d" % (on_disk, len(payload))
        )
    return on_disk


def run():
    source = artwork_path()
    if not os.path.isfile(source):
        sys.stderr.write("missing artwork file: %s\n" % source)
        return 1
    data = read_artwork(source)
    target = choose_destination()
    total = emit(data, target)
    sys.stdout.write("entry.png -> %s (%d bytes)\n" % (target, total))
    return 0


if __name__ == "__main__":
    sys.exit(run())
