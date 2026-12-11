#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — entry program.

Writes one sentence — an exact BTC/USD close for Dec 12 (UTC) at
$45,812, through the $46,400 weekly floor while spot ETFs are shut
Saturday — to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR or /output.

Stdlib only, deterministic, no network. The line is 106 characters,
inside the 1-160 character gate, written byte-exact with no trailing
newline, then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LINE = (
    "BTC/USD closes Dec 12 (UTC) at $45,812: the $46,400 weekly floor "
    "breaks while spot ETFs are shut Saturday."
)
LINE_SHA256 = "d16e08aa4620ea2bc1054b6382f5abd9af39a71accb3c8ee68f302f02c3bc41e"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LINE_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
