# Python Object Oriented Programming by Joe Marini course example
# Using Abstract Base Classes to enforce class constraints

from abc import ABC, abstractmethod
from math import pi


class GraphicShape(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def calcArea(self):
        pass


class Circle(GraphicShape):
    def __init__(self, radius):
        self.radius = radius

    def calcArea(self):
        return round(pi * (self.radius**2), 3)


class Square(GraphicShape):
    def __init__(self, side):
        self.side = side

    def calcArea(self):
        return self.side**2


def main():
    # g = GraphicShape()
    c = Circle(10)
    print(f"CircleArea: {c.calcArea()}")
    s = Square(12)
    print(f"SquareArea: {s.calcArea()}")


if __name__ == "__main__":
    main()
