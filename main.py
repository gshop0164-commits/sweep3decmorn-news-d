#!/usr/bin/env python3
"""Entry program for news-image-20261203 (variant D: climate & economy).

Copies the pre-rendered news image (entry.png, drawn by draw.py) to the
grader's output directory as entry.png. Standard library only, no network,
deterministic: both runs write identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard the deterministic-output contract: the grader runs main.py
    # twice and expects identical bytes, so fail loudly if the copy is
    # ever truncated instead of silently writing a short file.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit(f"copy incomplete: {dst} is not {os.path.getsize(src)} bytes")
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
