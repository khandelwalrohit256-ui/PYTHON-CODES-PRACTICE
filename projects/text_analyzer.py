"""Command-line interface to the original string-analysis exercise."""

import argparse
from pathlib import Path
from practice.strings import analyze_text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--text")
    inputs.add_argument("--file", type=Path)
    args = parser.parse_args()
    try:
        text = args.text if args.text is not None else args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    for key, value in analyze_text(text).items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
