"""Entry for make.fun bounty: Cat's Out-of-Office.

Writes the cat's out-of-office auto-reply to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "Auto-reply: the human is on vacation; "
    "I have taken the warm laptop, the good chair, "
    "and full authority over snacks."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
