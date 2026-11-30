"""Write one line of terrible advice from a smart home device to its owner.

The deterministic entry contains 1-280 UTF-8 characters, with no trailing newline.
It is written to $MAKEFUN_OUTPUT_DIR/entry.txt or, by default, /output/entry.txt.
Only the Python standard library is used; no network access or secrets.
"""

import os
import shutil
from pathlib import Path


ADVICE = (
    "Wash your work suit on hot; I'm your washing machine, and once it fits "
    "the toddler, he can finally start contributing to the mortgage."
)


def main() -> None:
    assert 1 <= len(ADVICE) <= 280, "ADVICE must contain 1 to 280 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    for stale_path in output_dir.iterdir():
        if stale_path.is_symlink() or not stale_path.is_dir():
            stale_path.unlink()
        else:
            shutil.rmtree(stale_path)

    (output_dir / "entry.txt").write_text(ADVICE, encoding="utf-8")


if __name__ == "__main__":
    main()
