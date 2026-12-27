"""Lists, tuples, dictionaries, sets, comprehensions and frequencies."""

from collections import Counter


def second_largest(values: list[int]) -> int:
    """Find the second-largest distinct value; reject insufficient input."""
    distinct = set(values)
    if len(distinct) < 2:
        raise ValueError("At least two distinct values are required")
    return sorted(distinct)[-2]


def frequencies(values: list[int]) -> dict[int, int]:
    return dict(Counter(values))


def deduplicate(values: list[int]) -> list[int]:
    """Remove duplicates, retaining first occurrence order."""
    return list(dict.fromkeys(values))


def even_squares(values: list[int]) -> list[int]:
    return [value * value for value in values if value % 2 == 0]


def compare_sets(first: set, second: set) -> dict[str, set]:
    return {
        "union": first | second,
        "intersection": first & second,
        "first_only": first - second,
        "second_only": second - first,
        "symmetric_difference": first ^ second,
    }


def main() -> None:
    nums = [2, 8, 3, 8, 4, 1]
    print("Second largest:", second_largest(nums))
    print("Frequencies:", frequencies(nums))
    print("Unique:", deduplicate(nums))
    print("Even squares:", even_squares(nums))
    print("Set intersection:", compare_sets({1, 2}, {2, 3})["intersection"])


if __name__ == "__main__":
    main()
