"""Write the excuse text the program is entered with."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry boss, just woke up two hours late. "
    "Dream-me was early, so I stayed in bed to watch me succeed."
)


def output_dir():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main():
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
