#!/usr/bin/env python3
"""Ship the Tiny Robot Coffee Buddy picture.

The entry is one pre-rendered square image. This program copies the
repository's entry.png into the grader's output directory under the same
name, entry.png, and then checks the copy byte-for-byte against the source
with SHA-256, so the two graded runs produce identical bytes.

The output directory comes from MAKEFUN_OUTPUT_DIR when set and falls back
to /output, the path the grader mounts. No third-party packages are used:
only the Python standard library.

Local check:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT_FILE = OUT_DIR / "entry.png"


def digest(path):
    """SHA-256 of a file, read in chunks."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not SRC.is_file():
        raise SystemExit(f"missing source image: {SRC}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT_FILE)
    source_digest = digest(SRC)
    if digest(OUT_FILE) != source_digest:
        raise SystemExit("entry.png copy does not match the source")
    print(f"wrote {OUT_FILE} ({OUT_FILE.stat().st_size} bytes, sha256 {source_digest})")


if __name__ == "__main__":
    main()
