"""Variables, operators, conditions, loops and functions."""


def calculate(left: float, right: float, operator: str) -> float:
    """Evaluate one of the supported arithmetic operations."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        return left / right
    if operator == "%":
        return left % right
    if operator == "**":
        return left ** right
    raise ValueError("Unsupported arithmetic operator")


def is_even(number: int) -> bool:
    return number % 2 == 0


def is_leap_year(year: int) -> bool:
    """Gregorian calendar rule: century years must be divisible by 400."""
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def grade(marks: float) -> str:
    """Illustrative grade boundaries, not an institutional grading policy."""
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100")
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    return "Below C"


def multiplication_table(number: int, limit: int = 10) -> list[int]:
    if limit < 0:
        raise ValueError("Limit cannot be negative")
    return [number * i for i in range(1, limit + 1)]


def sum_to(n: int) -> int:
    if n < 0:
        raise ValueError("n cannot be negative")
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial requires a non-negative integer")
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def main() -> None:
    print("7 + 5 =", calculate(7, 5, "+"))
    print("2000 was a leap year:", is_leap_year(2000))
    print("Table of 7:", multiplication_table(7))
    print("Sum of 1 to 10:", sum_to(10))
    print("5! =", factorial(5))


if __name__ == "__main__":
    main()
