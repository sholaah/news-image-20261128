#!/usr/bin/env python3
"""Entrypoint for the 28 November 2026 news-image entry.

The cover is pre-rendered by build_image.py into entry.png, which ships
in this repository. This program only copies that file to the output
directory make.fun expects, so both grader runs produce identical bytes.
Standard library only; no network, no drawing at run time.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print("copied entry.png ->", target, size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
