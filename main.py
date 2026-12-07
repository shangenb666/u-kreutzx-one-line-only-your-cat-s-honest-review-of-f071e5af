"""Write the entry line for make.fun's "Your Cat's Honest Review of You" bounty.

The review is in the cat's voice and follows the winning shape: a star
rating, one concrete complaint per clause — food on time, but the bed
is a laptop, the door stays shut — and a closing image, 3 a.m. zoomies
getting yelled at. Every detail is something a cat would actually
file a grievance about. At 109 characters it sits inside the 120 cap
with room to spare, and the 3 a.m. timestamp matches the late-night
pattern the winning human-review entries all share. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "Two stars: food's on time, but the bed is a laptop, the door stays shut, and 3 a.m. zoomies get me yelled at."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 120:
        sys.exit("line must be at most 120 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
