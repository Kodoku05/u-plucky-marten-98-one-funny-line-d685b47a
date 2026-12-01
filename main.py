"""Write the entry text to the requested output directory."""

import os
from pathlib import Path


# The choking sets up the emergency; the chef's misplaced priority delivers the payoff.
LINE = "The food critic choked on a breadstick. The chef asked the paramedics to use the service entrance."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
