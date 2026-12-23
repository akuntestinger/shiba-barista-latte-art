#!/usr/bin/env python3
"""Write the Shiba Barista latte-art image to the output directory.

The JPEG bytes are stored as base85 text in image_data.txt next to this
script, so the repository stays text-only. Running this file decodes
that data and writes entry.png (JPEG-encoded, 1024x1024) into
$MAKEFUN_OUTPUT_DIR, or /output when the variable is not set.
"""

import base64
import os
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def load_image_bytes() -> bytes:
    """Decode the base85 payload stored beside this script."""
    data_path = Path(__file__).resolve().parent / "image_data.txt"
    encoded = "".join(data_path.read_text(encoding="ascii").split())
    return base64.b85decode(encoded.encode("ascii"))


def validate(data: bytes) -> None:
    """Fail loudly unless the payload is a JPEG within the size cap."""
    if not data.startswith(JPEG_MAGIC):
        raise ValueError("decoded payload is not a JPEG image")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")


def main() -> int:
    data = load_image_bytes()
    validate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(data)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
