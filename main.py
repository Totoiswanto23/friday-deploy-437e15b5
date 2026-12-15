"""Emit the Friday-deploy one-liner as entry.txt."""

import os

LINE = (
    "I deployed on Friday, so my weekend is now just "
    "'rollback' written in three different fonts."
)


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
