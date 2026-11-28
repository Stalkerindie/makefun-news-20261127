#!/usr/bin/env python3
"""Entry point for news-image-20261127 (Python 3.13, standard library only).

Writes the entry image to /output/entry.png. The image itself is drawn
by make_image.py at build time and shipped as entry.png beside this
file; this program copies it byte for byte, so repeated runs always
write identical bytes. The grader installs nothing before running, so
this file imports only the standard library. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).with_name("entry.png")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
