# Python Object Oriented Programming by Joe Marini course example
# Understanding class inheritance


class Publication:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __str__(self):
        aux = f"\n------ {self.__class__.__name__} --------"
        attributes = self.__dict__
        for atr in attributes:
            aux += f"\n {atr} = {attributes[atr]}"
        return aux


class Periodical(Publication):
    def __init__(self, title, publisher, price, period):
        super().__init__(title, price)
        self.period = period
        self.publisher = publisher


class Book(Publication):
    def __init__(self, title, author, pages, price):
        super().__init__(title, price)
        self.author = author
        self.pages = pages


class Magazine(Periodical):
    def __init__(self, title, publisher, price, period):
        super().__init__(title, publisher, price, period)


class Newspaper(Periodical):
    def __init__(self, title, publisher, price, period):
        super().__init__(title, publisher, price, period)


def main():
    b1 = Book("Brave New World", "Aldous Huxley", 311, 29.0)
    n1 = Newspaper("NY Times", "New York Times Company", 6.0, "Daily")
    m1 = Magazine("Scientific American", "Springer Nature", 5.99, "Monthly")

    print(b1)
    print(n1)
    print(m1)


if __name__ == "__main__":
    main()
