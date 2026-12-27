"""Safe file I/O and exception-handling examples."""

from pathlib import Path
from tempfile import TemporaryDirectory


def write_lines(path: Path, lines: list[str]) -> None:
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def find_line(path: Path, query: str) -> int | None:
    """Return the first matching 1-based line number, or None."""
    with path.open(encoding="utf-8") as file:
        for index, line in enumerate(file, start=1):
            if query in line:
                return index
    return None


def parse_integer(text: str) -> int | None:
    try:
        return int(text)
    except ValueError:
        return None


def main() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "example.txt"
        write_lines(path, ["Learning Python", "Practicing file I/O"])
        print(read_lines(path))
        print("Python occurs on line:", find_line(path, "Python"))
    print("Invalid integer:", parse_integer("abc"))


if __name__ == "__main__":
    main()
