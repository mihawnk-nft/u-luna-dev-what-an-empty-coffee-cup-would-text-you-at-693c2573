#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one witty text message (<=160 characters) from an empty desk mug
at 3 PM, begging its human for an afternoon refill, to /output/entry.txt.
Pure standard library.
"""

import os

ENTRY = (
    "hey, it's 3pm and i've been empty since noon. refill me now or i "
    "become a pen holder and start telling the stapler your secrets."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
