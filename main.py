"""Write the 5 A.M. alarm-clock line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "You fell asleep halfway through an email you were going to fix in the morning, and it's morning, and I've read it."


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
