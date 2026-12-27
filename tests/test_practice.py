import math
from pathlib import Path
import random
import tempfile
import unittest

from practice import basics, number_tools as numbers, strings, collection_tools as collections
from practice import algorithms, oop, files


class BasicsTests(unittest.TestCase):
    def test_arithmetic(self):
        for op, expected in [("+", 9), ("-", 3), ("*", 18), ("/", 2), ("%", 0), ("**", 216)]:
            with self.subTest(op=op):
                self.assertEqual(basics.calculate(6, 3, op), expected)

    def test_arithmetic_errors(self):
        for op in ["/", "%"]:
            with self.subTest(op=op), self.assertRaises(ZeroDivisionError):
                basics.calculate(1, 0, op)
        with self.assertRaises(ValueError):
            basics.calculate(1, 2, "?")

    def test_even(self):
        self.assertTrue(basics.is_even(0))
        self.assertTrue(basics.is_even(-4))
        self.assertFalse(basics.is_even(-3))

    def test_leap_year(self):
        for year, result in [(1900, False), (2000, True), (2024, True), (2025, False)]:
            with self.subTest(year=year):
                self.assertEqual(basics.is_leap_year(year), result)

    def test_grade_boundaries(self):
        for marks, expected in [(0, "Below C"), (69, "Below C"), (70, "C"), (80, "B"), (90, "A"), (100, "A")]:
            self.assertEqual(basics.grade(marks), expected)
        for marks in [-1, 101, float("nan")]:
            with self.assertRaises(ValueError):
                basics.grade(marks)

    def test_loops(self):
        self.assertEqual(basics.sum_to(0), 0)
        self.assertEqual(basics.sum_to(10), 55)
        self.assertEqual(basics.multiplication_table(-2, 3), [-2, -4, -6])
        self.assertEqual(basics.multiplication_table(7, 0), [])
        with self.assertRaises(ValueError):
            basics.sum_to(-1)
        with self.assertRaises(ValueError):
            basics.multiplication_table(3, -1)

    def test_factorial(self):
        for n in range(15):
            self.assertEqual(basics.factorial(n), math.factorial(n))
        with self.assertRaises(ValueError):
            basics.factorial(-1)


class NumberTests(unittest.TestCase):
    def test_digits_and_reverse(self):
        self.assertEqual(numbers.digit_count(0), 1)
        self.assertEqual(numbers.digit_count(-123), 3)
        self.assertEqual(numbers.reverse_number(-120), -21)
        self.assertEqual(numbers.reverse_number(0), 0)

    def test_number_palindrome(self):
        for n, expected in [(0, True), (121, True), (12, False), (-121, False)]:
            self.assertEqual(numbers.is_number_palindrome(n), expected)

    def test_prime(self):
        for n, expected in [(-1, False), (0, False), (1, False), (2, True), (9, False), (97, True), (121, False)]:
            self.assertEqual(numbers.is_prime(n), expected)

    def test_prime_reference(self):
        for n in range(2, 151):
            brute_force = all(n % divisor for divisor in range(2, n))
            self.assertEqual(numbers.is_prime(n), brute_force)

    def test_prime_list(self):
        self.assertEqual(numbers.primes_up_to(10), [2, 3, 5, 7])
        self.assertEqual(numbers.primes_up_to(1), [])

    def test_fibonacci(self):
        self.assertEqual(numbers.fibonacci(0), [])
        self.assertEqual(numbers.fibonacci(1), [0])
        self.assertEqual(numbers.fibonacci(8), [0, 1, 1, 2, 3, 5, 8, 13])
        with self.assertRaises(ValueError):
            numbers.fibonacci(-1)

    def test_armstrong(self):
        for n, expected in [(0, True), (5, True), (153, True), (9474, True), (154, False), (-153, False)]:
            self.assertEqual(numbers.is_armstrong(n), expected)

    def test_perfect(self):
        for n, expected in [(0, False), (1, False), (6, True), (28, True), (496, True), (36, False)]:
            self.assertEqual(numbers.is_perfect(n), expected)

    def test_harshad(self):
        for n, expected in [(0, False), (-18, False), (18, True), (19, False), (10, True)]:
            self.assertEqual(numbers.is_harshad(n), expected)

    def test_strong(self):
        for n, expected in [(0, False), (1, True), (2, True), (145, True), (40585, True), (123, False)]:
            self.assertEqual(numbers.is_strong(n), expected)


class StringTests(unittest.TestCase):
    def test_count_letters(self):
        self.assertEqual(strings.count_letters("AEIOU, bC! 123"), (5, 2))
        self.assertEqual(strings.count_letters(""), (0, 0))

    def test_palindrome(self):
        self.assertTrue(strings.is_palindrome("A man, a plan, a canal: Panama!"))
        self.assertFalse(strings.is_palindrome("Python"))

    def test_word_frequency(self):
        self.assertEqual(strings.word_frequency("Python, python! CODE."), {"python": 2, "code": 1})
        self.assertEqual(strings.word_frequency(""), {})

    def test_analyze(self):
        result = strings.analyze_text("abc abc")
        self.assertEqual(result["word_count"], 2)
        self.assertEqual(result["reversed"], "cba cba")
        self.assertEqual((result["vowels"], result["consonants"]), (2, 4))


class CollectionsTests(unittest.TestCase):
    def test_second_largest(self):
        self.assertEqual(collections.second_largest([5, 5, 3, 2]), 3)
        self.assertEqual(collections.second_largest([-4, -1, -3]), -3)
        for invalid in [[], [1], [2, 2]]:
            with self.assertRaises(ValueError):
                collections.second_largest(invalid)

    def test_frequencies(self):
        self.assertEqual(collections.frequencies([2, 1, 2]), {2: 2, 1: 1})
        self.assertEqual(collections.frequencies([]), {})

    def test_deduplicate_and_comprehension(self):
        self.assertEqual(collections.deduplicate([3, 2, 3, 1]), [3, 2, 1])
        self.assertEqual(collections.even_squares([-2, 1, 4]), [4, 16])

    def test_sets(self):
        result = collections.compare_sets({1, 2}, {2, 3})
        self.assertEqual(result["union"], {1, 2, 3})
        self.assertEqual(result["intersection"], {2})
        self.assertEqual(result["first_only"], {1})
        self.assertEqual(result["second_only"], {3})
        self.assertEqual(result["symmetric_difference"], {1, 3})


class AlgorithmTests(unittest.TestCase):
    def test_linear_search(self):
        self.assertEqual(algorithms.linear_search([2, 4, 4], 4), 1)
        self.assertEqual(algorithms.linear_search([], 1), -1)

    def test_binary_search(self):
        values = [0, 2, 4, 4, 8, 10]
        for target in [-1, 0, 4, 10, 11]:
            index = algorithms.binary_search(values, target)
            if target in values:
                self.assertEqual(values[index], target)
            else:
                self.assertEqual(index, -1)
        self.assertEqual(algorithms.binary_search([], 1), -1)

    def test_bubble_sort_reference(self):
        generator = random.Random(42)
        for size in range(20):
            original = [generator.randrange(-10, 11) for _ in range(size)]
            snapshot = original[:]
            self.assertEqual(algorithms.bubble_sort(original), sorted(original))
            self.assertEqual(original, snapshot)

    def test_recursive_factorial(self):
        for n in range(10):
            self.assertEqual(algorithms.recursive_factorial(n), math.factorial(n))
        with self.assertRaises(ValueError):
            algorithms.recursive_factorial(-1)

    def test_triangle(self):
        self.assertEqual(algorithms.triangle(3), ["*", "**", "***"])
        self.assertEqual(algorithms.triangle(0), [])
        with self.assertRaises(ValueError):
            algorithms.triangle(-1)


class OOPTests(unittest.TestCase):
    def test_student_average_and_update(self):
        student = oop.Student("Example", [80, 90, 100])
        self.assertEqual(student.average, 90)
        student.marks = [70, 90]
        self.assertEqual(student.average, 80)

    def test_student_validation(self):
        for marks in [[], [-1], [101], [float("nan")]]:
            with self.assertRaises(ValueError):
                oop.Student("Example", marks)
        with self.assertRaises(ValueError):
            oop.Student(" ", [50])

    def test_rectangle(self):
        self.assertIsInstance(oop.Rectangle(2, 3), oop.Shape)
        self.assertEqual(oop.Rectangle(2, 3).area(), 6)
        with self.assertRaises(ValueError):
            oop.Rectangle(-1, 3)

    def test_complex_operators(self):
        first = oop.ComplexNumber(1, 3)
        second = oop.ComplexNumber(4, 6)
        self.assertEqual(first + second, oop.ComplexNumber(5, 9))
        self.assertEqual(first - second, oop.ComplexNumber(-3, -3))
        with self.assertRaises(TypeError):
            first + 3


class FileTests(unittest.TestCase):
    def test_file_roundtrip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "demo.txt"
            lines = ["first", "Python", "third"]
            files.write_lines(path, lines)
            self.assertEqual(files.read_lines(path), lines)
            self.assertEqual(files.find_line(path, "Python"), 2)
            self.assertIsNone(files.find_line(path, "missing"))

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                files.read_lines(Path(directory) / "nonexistent.txt")

    def test_parse_integer(self):
        self.assertEqual(files.parse_integer("-5"), -5)
        self.assertIsNone(files.parse_integer("no"))


if __name__ == "__main__":
    unittest.main()
