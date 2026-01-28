# Python Object Oriented Programming by Joe Marini course example
# Basic class definitions


# TODO: create a basic class
class Book:
    def __init__(self, title):
        self.__title = title

    def settitle(self, title):
        self.__title = title

    def gettitle(self, title):
        return self.__title

    def __str__(self):
        return f"This book is {self.__title}"


def main():
    # TODO: create instances of the class
    book1 = Book("The House of Sprits")
    book2 = Book("War of Peace")
    # private atribute
    book1.__title = "XXX"

    # TODO: print the class and property
    print(book1)
    print(book2)


if __name__ == "__main__":
    main()
