#!/usr/bin/env python3
"""make.fun entry for bounty news-image-20261127.

Copies the bundled entry.png (a one-page summary of the world news of
Friday 27 November 2026) to $MAKEFUN_OUTPUT_DIR/entry.png, where
MAKEFUN_OUTPUT_DIR defaults to /output. Standard library only, no
network. The copy is a plain byte copy of the file shipped beside this
script, so repeated runs produce byte-identical output.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: entry.png not found beside {Path(__file__).name}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
