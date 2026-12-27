"""Classes, validation, properties, inheritance and operator overloading."""

from dataclasses import dataclass
from math import isfinite


class Student:
    """An illustrative student record; no real student data is required."""

    def __init__(self, name: str, marks: list[float]):
        if not name.strip():
            raise ValueError("Name cannot be empty")
        self.name = name.strip()
        self.marks = marks

    @property
    def marks(self) -> tuple[float, ...]:
        return self._marks

    @marks.setter
    def marks(self, values: list[float]) -> None:
        marks = tuple(values)
        if not marks or any(not isfinite(mark) or not 0 <= mark <= 100 for mark in marks):
            raise ValueError("Provide one or more marks between 0 and 100")
        self._marks = marks

    @property
    def average(self) -> float:
        return sum(self.marks) / len(self.marks)


class Shape:
    def area(self) -> float:
        raise NotImplementedError


@dataclass(frozen=True)
class Rectangle(Shape):
    width: float
    height: float

    def __post_init__(self):
        if not all(isfinite(value) and value >= 0 for value in (self.width, self.height)):
            raise ValueError("Dimensions must be finite and non-negative")

    def area(self) -> float:
        return self.width * self.height


@dataclass(frozen=True)
class ComplexNumber:
    real: float
    imaginary: float

    def __add__(self, other):
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __sub__(self, other):
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)


def main() -> None:
    student = Student("Example student", [80, 90, 85])
    print("Average:", student.average)
    print("Rectangle area:", Rectangle(3, 5).area())
    print("Complex sum:", ComplexNumber(1, 3) + ComplexNumber(4, 6))


if __name__ == "__main__":
    main()
