"""The laziest possible program: write one line and stop, nothing more."""

from pathlib import Path


def _single(line: str) -> None:
    assert line, "line is empty"
    assert "\n" not in line and "\r" not in line, "line has a newline"


def main() -> None:
    line = "I hired a personal trainer, then outsourced the workouts to my future self."
    _single(line)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
