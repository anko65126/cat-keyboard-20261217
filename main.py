"""Deny Everything: The Cat on the Keyboard.

The picture is pre-rendered by draw.py (Pillow) and shipped as entry.png;
this program only copies it to /output/entry.png using the standard
library, so it runs in a bare Python image without Pillow.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
