#!/usr/bin/env python3
"""Write one short text for make.fun bounty u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8."""

import os
import sys
from pathlib import Path

TEXT = (
    "Hello world said hi to the wrong user on Tuesday. I fixed it with a "
    "400-line config file, which still says hi to the wrong user, just more precisely."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "text length must be between 1 and 280 characters"
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
