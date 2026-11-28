# -*- coding: utf-8 -*-
"""Entry point: copy the pre-rendered front page to the output directory.

Standard library only. The image lives in this repository as entry.png.b64
(base64 text) and is decoded here. No network, no clock, no randomness,
and no other file is read or written, so two runs write identical bytes.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def locate_b64():
    here = os.path.join(HERE, "entry.png.b64")
    if os.path.exists(here):
        return here
    cwd = os.path.join(os.getcwd(), "entry.png.b64")
    if os.path.exists(cwd):
        return cwd
    raise SystemExit("entry.png.b64 not found")


def out_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main():
    target = out_dir()
    os.makedirs(target, exist_ok=True)
    with open(locate_b64(), "rb") as fh:
        raw = base64.b64decode(fh.read())
    path = os.path.join(target, "entry.png")
    with open(path, "wb") as fh:
        fh.write(raw)
    print("wrote %s (%d bytes)" % (path, len(raw)))


if __name__ == "__main__":
    main()
