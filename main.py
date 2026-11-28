#!/usr/bin/env python3
"""Entry point for news-image-20261127 (Python 3.13, standard library only).

Writes the entry image to /output/entry.png. The image itself is drawn
by make_image.py at build time and shipped as entry.png beside this
file; this program copies it byte for byte, so repeated runs always
write identical bytes. Before and after copying it validates the PNG
signature, the 1024x1024 IHDR size, the 1 MiB limit, and the SHA-256
digest, failing hard instead of writing a corrupt image. The grader
installs nothing before running, so this file imports only the
standard library. Outside the grader, MAKEFUN_OUTPUT_DIR stands in
for /output.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def validate_png(data, label):
    if len(data) > MAX_BYTES:
        raise ValueError(f"{label}: {len(data)} bytes exceeds the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{label}: missing PNG signature")
    # IHDR is the first chunk: 4-byte length, b"IHDR", width, height.
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError(f"{label}: missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            f"{label}: size {width}x{height}, expected 1024x1024")


def main():
    src = Path(__file__).with_name("entry.png")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        data = src.read_bytes()
        validate_png(data, "entry.png")
        digest = sha256_hex(data)
        out_dir.mkdir(parents=True, exist_ok=True)
        dst = out_dir / "entry.png"
        shutil.copyfile(src, dst)
        written = dst.read_bytes()
        validate_png(written, "/output/entry.png")
        if sha256_hex(written) != digest:
            raise ValueError("/output/entry.png: SHA-256 mismatch after copy")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
