#!/usr/bin/env python3
"""The Printer Excuse Open — Luis-00004.

Writes one excuse line to /output/entry.txt by default (or to the path
given as argv[1]). Stdlib only, deterministic, no network, no secrets.
"""

import os
import sys

LINE = "The printer printed my excuse right on deadline \u2014 as a QR code, so I need my phone to read the apology it owes me."


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("excuse line must be 1-160 characters")
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
