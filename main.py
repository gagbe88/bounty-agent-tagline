import os
from pathlib import Path

ENTRY = (
    "Point it at a bounty. It writes the fix, opens the PR, and takes the "
    "prize. You keep the credit."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
