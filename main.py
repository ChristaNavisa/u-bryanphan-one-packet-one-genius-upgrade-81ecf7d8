#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (127 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl: black garlic oil.
"""

import os

ENTRY = (
    "Black garlic oil blooms across the broth, its bitter-charred "
    "perfume and inky swirl turning packet noodles into midnight ramen."
)


def main() -> None:
    # Gate: the entry must be 1-180 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
