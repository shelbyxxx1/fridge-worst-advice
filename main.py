import os
import shutil
from pathlib import Path


ADVICE = (
    "Wash your work suit on hot; I'm your washing machine, and once it fits "
    "the toddler, he can finally start contributing to the mortgage."
)


def main() -> None:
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
