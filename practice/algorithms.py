"""Introductory search, sorting and recursion exercises."""


def linear_search(values: list[int], target: int) -> int:
    """Return first matching index, or -1."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values: list[int], target: int) -> int:
    """Return a matching index or -1; input must be sorted ascending."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bubble_sort(values: list[int]) -> list[int]:
    """Return a sorted copy, leaving the original unchanged."""
    result = values.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def recursive_factorial(n: int) -> int:
    """Demonstrate recursion for small non-negative integers."""
    if n < 0:
        raise ValueError("n cannot be negative")
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)


def triangle(rows: int) -> list[str]:
    if rows < 0:
        raise ValueError("Rows cannot be negative")
    return ["*" * row for row in range(1, rows + 1)]


def main() -> None:
    values = [7, 3, 9, 1, 3]
    ordered = bubble_sort(values)
    print("Sorted:", ordered)
    print("Index of 9:", binary_search(ordered, 9))
    print("Recursive 5!:", recursive_factorial(5))
    print("\n".join(triangle(4)))


if __name__ == "__main__":
    main()
