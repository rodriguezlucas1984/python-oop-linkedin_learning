# Python Object Oriented Programming by Joe Marini course example
# Creating immutable data classes

from dataclasses import dataclass, FrozenInstanceError


@dataclass(frozen=True)  # "The "frozen" parameter makes the class immutable
class ImmutableClass:
    value1: str = "Value 1"
    value2: int = 0

    def somefunc(self, newval):
        self.value2 = newval


def main():
    obj = ImmutableClass()
    print(obj)

    # The values can be initialized also, but not subsequently changed
    obj2 = ImmutableClass("Another Value", 15)
    print(obj2)

    # attempting to change the value of an immutable class throws an exception
    try:
        obj.value1 = "Another value"
    except FrozenInstanceError as e:
        print(f"\nFrozenInstanceError : {e}\n")

    print(obj)

    # Frozen classes can't modify themselves either
    try:
        obj.somefunc(20)
    except FrozenInstanceError:
        print("\nNice try! You won't be able to change the values..\n")


if __name__ == "__main__":
    main()
