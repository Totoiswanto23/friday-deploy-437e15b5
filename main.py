"""Write the one-line Friday-deploy joke to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I deployed on Friday, so my weekend is now just 'rollback' "
    "written in three different fonts."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target.name} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
