"""Number problems organized into small, independently testable functions."""

from math import factorial, isqrt


def digit_count(n: int) -> int:
    return len(str(abs(n)))


def reverse_number(n: int) -> int:
    reversed_digits = int(str(abs(n))[::-1])
    return -reversed_digits if n < 0 else reversed_digits


def is_number_palindrome(n: int) -> bool:
    return n >= 0 and n == reverse_number(n)


def is_prime(n: int) -> bool:
    """Test divisors only up to the integer square root."""
    if n < 2:
        return False
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    return [number for number in range(2, limit + 1) if is_prime(number)]


def fibonacci(count: int) -> list[int]:
    if count < 0:
        raise ValueError("Count cannot be negative")
    values = []
    first, second = 0, 1
    for _ in range(count):
        values.append(first)
        first, second = second, first + second
    return values


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = [int(digit) for digit in str(n)]
    return sum(digit ** len(digits) for digit in digits) == n


def is_perfect(n: int) -> bool:
    if n <= 1:
        return False
    total = 1
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            total += divisor
            partner = n // divisor
            if partner != divisor:
                total += partner
    return total == n


def is_harshad(n: int) -> bool:
    return n > 0 and n % sum(int(digit) for digit in str(n)) == 0


def is_strong(n: int) -> bool:
    """A number equal to the sum of factorials of its decimal digits."""
    return n >= 0 and sum(factorial(int(digit)) for digit in str(n)) == n


def main() -> None:
    print("Primes up to 30:", primes_up_to(30))
    print("First 8 Fibonacci numbers:", fibonacci(8))
    print("153 is Armstrong:", is_armstrong(153))
    print("28 is perfect:", is_perfect(28))


if __name__ == "__main__":
    main()
