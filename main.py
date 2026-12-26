"""Write the octopus ramen illustration to the grader output path."""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
OUTPUT = Path("/output/entry.png")


def check_source() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("entry.jpg is not a JPEG image")
    if len(data) > 1024 * 1024:
        raise ValueError("entry.jpg exceeds the 1 MiB limit")


def main() -> None:
    check_source()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
