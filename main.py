"""Entry for the make.fun bounty "Empty Mug, 3 PM: One Text, 160 Characters".

The mug has been empty since lunch and it has opinions. This module
holds its 3 PM text message and, when run, sends it to stdout. Set
MAKEFUN_OUTPUT_DIR and the text is also dropped into entry.txt there.
"""

import os
from pathlib import Path

ENTRY = (
    "3 PM update: I'm empty, emotionally unavailable, and accepting "
    "coffee donations at this desk immediately."
)


class MugText:
    """A tiny wrapper so the mug can deliver its own message."""

    def __init__(self, text: str) -> None:
        self.text = text

    def deliver(self) -> None:
        # Read receipts off; the mug is not waiting for a reply.
        print(self.text)
        destination = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if destination:
            folder = Path(destination)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(self.text + "\n", encoding="utf-8")


if __name__ == "__main__":
    MugText(ENTRY).deliver()
