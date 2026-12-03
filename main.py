#!/usr/bin/env python3
"""Write the late-for-work excuse entry to the output directory.

Reads entry.txt shipped next to this script, checks its sha256 against
the value recorded below, then copies it byte for byte to
/output/entry.txt. Python 3.13 standard library only; no network,
no files outside this repository.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_SHA256 = "cfea8ed5a156c6825ea901d33cbcf80b59015dd980b2477a87cf30ce4ba1dba8"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != ENTRY_SHA256:
        print(f"entry.txt sha256 mismatch: got {digest}", file=sys.stderr)
        return 1
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 120 or not text.strip():
        print(f"entry.txt fails the 1-120 char gate: {len(text)} chars",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
