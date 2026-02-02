# Python Object Oriented Programming by Joe Marini course example
# Understanding multiple inheritance


class A:
    def __init__(self):
        super().__init__()
        self.prop1 = "prop1"
        self.name = "Class A"


class B:
    def __init__(self):
        super().__init__()
        self.prop2 = "prop2"
        self.name = "Clase B"


class C(A, B):
    def __init__(self):
        super().__init__()

    def showprops(self):
        aux = "Resolution order: " + str(C.mro()) + "\n"
        for key, value in sorted(self.__dict__.items()):
            aux += f"{key} : {value}\n"
        return aux


def main():
    c = C()
    print(c.showprops())


if __name__ == "__main__":
    main()
