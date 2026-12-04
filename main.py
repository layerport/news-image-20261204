"""Entry for make.fun news-image-20261204.

Copies the pre-rendered front-page image (entry.png) into the
output directory the grader provides via MAKEFUN_OUTPUT_DIR.
Standard library only; no network, deterministic output.
"""

import os
import shutil
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    # Exit code 0 on success; any OSError propagates as a failure.
    sys.exit(main())
