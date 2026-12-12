#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with Gary.

One scene (the lap during dog movies), one emotion (Gary's grief),
one twist (the dog has survived 214 cartoon funerals from that lap),
ending on the named human. 121 characters, under the 199 cap.
"""

import os
from pathlib import Path

ENTRY = (
    "5 stars. Gary holds me through dog movies like I'm already dead. "
    "I have survived 214 cartoon funerals from his lap, Gary."
)

MAX_ENTRY_LENGTH = 199


def main() -> None:
    """Validate the one-line entry and write it to the output path."""
    assert 1 <= len(ENTRY) <= MAX_ENTRY_LENGTH, len(ENTRY)
    assert "\n" not in ENTRY
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
