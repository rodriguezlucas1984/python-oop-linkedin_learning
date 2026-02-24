# Python Object Oriented Programming by Joe Marini course example
# Programming challenge: implement a dataclass

"""
Define a class structure to represent stocks and bonds using dataclasses.

You're given an existing class structure that represents information about stocks and bonds.

Your task: Change the implementation to use Python dataclasses instead of ordinary classes.

    * The Asset class should be a base class defined as a dataclass that holds a
    single price property, defined as a float

    * The Stock and Bond classes should derive from the Asset base class, and
    should also both be dataclasses

    * Note: For this challenge, it is not necessary to make Asset an abstract base class

    * The Stock class should have two properties
        - ticker (string), and company (string)

    * The Bond class should define three properties
        - description (string), duration (integer), and interest (float)

    * In addition to the above, your code must implement the five comparison
    "magic methods" allowing objects to be compared to each other
        - Objects will be compared on the price property

"""

from dataclasses import dataclass


@dataclass
class Asset:
    price: float

    def __gt__(self, value):
        return self.price > value.price

    def __lt__(self, value):
        return self.price < value.price

    def __ge__(self, value):
        return self.price >= value.price

    def __le__(self, value):
        return self.price <= value.price


@dataclass
class Stock(Asset):
    ticker: str
    company: str


@dataclass
class Bond(Asset):
    description: str
    duration: int
    interest: float


# ~~~~~~~~~ TEST CODE ~~~~~~~~~
def sorting_test():
    print("-----sorting_test------".upper())
    stocks = [
        Stock("MSFT", 342.0, "Microsoft Corp"),
        Stock("GOOG", 135.0, "Google Inc"),
        Stock("META", 275.0, "Meta Platforms Inc"),
        Stock("AMZN", 120.0, "Amazon Inc"),
    ]

    bonds = [
        Bond(95.31, "30 Year US Treasury", 30, 4.38),
        Bond(96.70, "10 Year US Treasury", 10, 4.28),
        Bond(98.65, "5 Year US Treasury", 5, 4.43),
        Bond(99.57, "2 Year US Treasury", 2, 4.98),
    ]

    try:
        ast = Asset(100.0)
    except:
        print("Can't instantiate Asset!")

    stocks.sort()
    bonds.sort()

    for stock in stocks:
        print("\t", stock)
    print("\t-----------")
    for bond in bonds:
        print("\t", bond)

    print("-----------\n")


def comparison_test():
    print("-----comparison_test------".upper())
    ticker = "ABCD"
    price = 200.00
    description = "ABCD Corporation"

    bondname = "30 Year US Treasury"
    bondprice = 100.00
    duration = 30
    interest = 4.38

    stock = Stock(price, ticker, description)
    bond = Bond(bondprice, bondname, duration, interest)

    print(f"\tstock: {stock}")
    print(f"\tbond: {bond}")

    print(f"\tIs equal (stock == bond): {stock == bond}")
    print(f"\tIs less than (stock > bond):{stock > bond}")
    print(f"\tIs greater than (stock < bond): {stock < bond}")
    print(f"\tIs less than or equal (stock >= bond): {stock >= bond}")
    print(f"\tIs greater than or equal (stock <= bond): { stock <= bond}")

    print("-----------\n")


def main():
    comparison_test()
    sorting_test()


if __name__ == "__main__":
    main()
