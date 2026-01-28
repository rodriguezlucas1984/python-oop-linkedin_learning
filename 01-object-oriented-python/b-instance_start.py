# Python Object Oriented Programming by Joe Marini course example
# Using instance methods and attributes


class Book:
    # the "init" function is called when the instance is
    # created and ready to be initialized
    def __init__(self, title, author, pages, price):
        self.title = title
        # TODO: add properties
        self.author = author
        self.pages = pages
        self.price = price
        self.__secret = "This is a secret attribute"

    # TODO: create instance methods
    def getprice(self):
        if hasattr(self, "_discount"):
            return self.price * (1 - self._discount)
        return self.price

    def setdiscount(self, amount):
        self._discount = amount


def main():
    # TODO: create some book instances
    b1 = Book("War and Peace", "Leo Tolstoy", 1225, 39.95)
    b2 = Book("The Catcher in the Rye", author="JD Salinger", pages=234, price=29.95)

    # TODO: print the price of book1
    print(f"The price of {b1.title} is {b1.getprice()}")

    # TODO: try setting the discount
    print(f"The price of {b2.title} is {b2.getprice()}")
    b2.setdiscount(0.25)
    print(f"The new price of {b2.title} is {b2.getprice()}")

    # TODO: properties with double underscores are hidden by the interpreter
    print(b2._Book__secret)

if __name__ == "__main__":
    main()
