"""CLI version of the number-property mini-project in the original exercises."""

import argparse
from practice import number_tools as numbers


def classify(number: int) -> dict[str, bool]:
    return {
        "prime": numbers.is_prime(number),
        "armstrong": numbers.is_armstrong(number),
        "perfect": numbers.is_perfect(number),
        "harshad": numbers.is_harshad(number),
        "strong": numbers.is_strong(number),
        "palindrome": numbers.is_number_palindrome(number),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int)
    args = parser.parse_args()
    for name, value in classify(args.number).items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()
