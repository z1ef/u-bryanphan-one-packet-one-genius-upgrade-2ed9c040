"""Entry program for the instant-noodle upgrade bounty.

Writes one sentence to entry.txt in the output directory.
The upgrade: a jammy egg whose molten yolk becomes the sauce.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Halve a six-and-a-half-minute jammy egg over the steaming bowl "
    "so its warm, molten gold yolk spills out and coats every strand "
    "in a silky sauce richer than any seasoning packet."
)


ENCODING = "utf-8"


def output_path():
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def render_line():
    """Return the entry sentence exactly as the judge will read it."""
    return ENTRY_LINE.strip()


def write_entry():
    """Emit the entry sentence as UTF-8 text with a trailing newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_line() + "\n", encoding=ENCODING)


if __name__ == "__main__":
    write_entry()
