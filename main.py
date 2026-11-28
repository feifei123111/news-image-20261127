#!/usr/bin/env python3
"""make.fun entry for bounty news-image-20261127.

Copies the bundled entry.png (a one-page summary of the world news of
Friday 27 November 2026) to $MAKEFUN_OUTPUT_DIR/entry.png, where
MAKEFUN_OUTPUT_DIR defaults to /output. Standard library only, no
network. The copy is a plain byte copy of the file shipped beside this
script, so repeated runs produce byte-identical output.
"""

import hashlib
import os
import sys
from pathlib import Path


def copy_verified(src: Path, dst: Path) -> int:
    """Stream src to dst, then read dst back and check its SHA-256.

    The grader runs the program twice and requires both runs to write
    the same bytes, so a short or corrupted write must fail loudly
    here instead of silently handing the judge a different image.
    Returns the number of bytes written.
    """
    digest = hashlib.sha256()
    written = 0
    with src.open("rb") as fin, dst.open("wb") as fout:
        while chunk := fin.read(65536):
            digest.update(chunk)
            fout.write(chunk)
            written += len(chunk)
    check = hashlib.sha256(dst.read_bytes()).hexdigest()
    if check != digest.hexdigest():
        raise IOError(f"verify failed: {dst} does not match {src}")
    return written


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: entry.png not found beside {Path(__file__).name}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    written = copy_verified(src, dst)
    print(f"wrote {dst} ({written} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
