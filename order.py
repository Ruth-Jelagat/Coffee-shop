from typing import List
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from customer import Customer
    from coffee import Coffee


class Order:
    _all: List["Order"] = []

    def __init__(self, customer: "Customer", coffee: "Coffee", price: float):
        self.customer = customer
        self.coffee = coffee
        self.price = price
        Order._all.append(self)

    @property
    def customer(self) -> "Customer":
        return self._customer

    @customer.setter
    def customer(self, value: "Customer"):
        from customer import Customer
        if not isinstance(value, Customer):
            raise TypeError("customer must be a Customer instance")
        self._customer = value

    @property
    def coffee(self) -> "Coffee":
        return self._coffee

    @coffee.setter
    def coffee(self, value: "Coffee"):
        from coffee import Coffee
        if not isinstance(value, Coffee):
            raise TypeError("coffee must be a Coffee instance")
        self._coffee = value

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if not isinstance(value, (int, float)):
            raise TypeError("price must be a number")
        if value < 1.0 or value > 10.0:
            raise ValueError("price must be between 1.0 and 10.0")
        self._price = value

    @classmethod
    def all(cls) -> List["Order"]:
        return cls._all.copy()

    @classmethod
    def reset(cls):
        cls._all.clear()
