"""Empty Mug, 3 PM — a one-text make.fun entry.

The whole program is a mug with one complaint. It delivers that
complaint to the file the competition gate reads.
"""

import os
from pathlib import Path

# The mug has been empty long enough to start reading the desk.
TEXT = (
    "Please refill me: it's 3pm, I'm empty and stuck here reading "
    "your sticky notes for entertainment. One of them just says "
    "'buy coffee.'"
)

LIMIT = 160
DESTINATION = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    if not TEXT.strip() or len(TEXT) > LIMIT:
        raise ValueError(f"text must be 1-{LIMIT} characters, got {len(TEXT)}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(TEXT, encoding="utf-8")
    print(f"{TEXT} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
