# Python Object Oriented Programming by Joe Marini course example
# Using Abstract Base Classes to implement interfaces

from abc import ABC, abstractmethod
from json import dumps


class GraphicShape(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def calcArea(self):
        pass


class JSONify(ABC):
    @abstractmethod
    def toJSON(self):
        pass


class Circle(GraphicShape, JSONify):
    def __init__(self, radius):
        self.radius = radius

    def calcArea(self):
        return 3.14 * (self.radius**2)

    def toJSON(self):
        aux = {}
        aux["class_name"] = self.__class__.__name__
        aux["attributes"] = [{"name": "radius", "value": self.radius, "type": "float"}]
        aux["methods"] = [
            {
                "name": "calcAreas",
                "params": [],
                "return_type": "float",
                "return_value": self.calcArea(),
            }
        ]
        return dumps(aux, indent=4)


def main():
    c = Circle(10.0)
    print(c.toJSON())


if __name__ == "__main__":
    main()
