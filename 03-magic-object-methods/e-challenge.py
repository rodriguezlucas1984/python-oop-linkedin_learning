# Python Object Oriented Programming by Joe Marini course example
# Programming challenge: add methods for comparison and equality

# Use Python "magic methods" to enable comparing two objects.
# You're given a class definition that represents a stock symbol. It has a price, ticker, and company description.

# Your task: Implement the necessary Python "magic methods" to enable comparing two objects of the same type.
# Your class code must implement the methods for ==, <, >, <=, and >= (that is, the equality, less than, greater than, less than or equal, and greater than or equal methods).

# Your code will compare each Stock object based upon the price property.

# Constraints
# Your comparison code can assume that the objects being compared are the same type.


def validate(value):
    if not isinstance(value, Stock):
        TypeError(f"Value must by a Stock class")


class Stock:
    def __init__(self, ticker, price, company):
        self.ticker = ticker
        self.price = price
        self.company = company

    # Put your comparison logic here.
    # These are the so-called “rich comparison” methods.
    # The correspondence  between operator symbols and method names is as follows: x<y calls x. __lt__(y), x<=y calls x.__le__(y),
    # x==y calls x.__eq__(y), x!=y calls x.__ne__(y), x>y calls x.__gt__(y), and x>=y calls x.__ge__(y).

    def __eq__(self, value) -> bool:
        validate(value)
        return (
            self.ticker == value.ticker
            and self.price == value.price
            and self.company == value.company
        )

    def __gt__(self, value) -> bool:
        validate(value)
        return self.price > value.price

    def __lt__(self, value) -> bool:
        validate(value)
        return self.price < value.price

    def __ge__(self, value) -> bool:
        validate(value)
        return self.price >= value.price

    def __le__(self, value) -> bool:
        validate(value)
        return self.price <= value.price

    def __str__(self):
        return f"{self.ticker}: {self.company} -- ${self.price}"


def comparison_test():
    print('-----comparison_testt------'.upper())
    ticker1 = "XYZ"
    ticker2 = "ABCD"
    price1 = 100.0
    price2 = 105.1
    company1 = "XYZ Corporation"
    company2 = "ABCD Company"

    stock1 = Stock(ticker1, price1, company1)
    stock2 = Stock(ticker2, price2, company2)

    print(f"stock1: {stock1}")
    print(f"stock2: {stock2}")

    print(f"Is equal (stock1 == stock2): {stock1 == stock2}")
    print(f"Is less than (stock1 > stock2):{stock1 > stock2}")
    print(f"Is greater than (stock1 < stock2): {stock1 < stock2}")
    print(f"Is less than or equal (stock1 >= stock2): {stock1 >= stock2}")
    print(f"Is greater than or equal (stock1 <= stock2): { stock1 <= stock2}")

    print("-----------\n")


def sorting_test():
    print('-----sorting_test------'.upper())
    stocks = [
        Stock("MSFT", 342.0, "Microsoft Corp"),
        Stock("GOOG", 135.0, "Google Inc"),
        Stock("META", 275.0, "Meta Platforms Inc"),
        Stock("AMZN", 120.0, "Amazon Inc"),
    ]

    stocks.sort()

    for stock in stocks:
        print(stock)
    print("-----------")


def main():
    comparison_test()
    sorting_test()


if __name__ == "__main__":
    main()
