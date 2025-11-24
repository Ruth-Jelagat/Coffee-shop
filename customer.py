from typing import List, Optional
from order import Order


class Customer:
    _all: List["Customer"] = []

    def __init__(self, name: str):
        self.name = name
        Customer._all.append(self)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string")
        value = value.strip()
        if len(value) < 1 or len(value) > 15:
            raise ValueError("Customer name must be between 1 and 15 characters")
        self._name = value

    def orders(self) -> List["Order"]:
        return [o for o in Order._all if o.customer is self]

    def coffees(self) -> List["Coffee"]:
        unique = []
        for order in self.orders():
            if order.coffee not in unique:
                unique.append(order.coffee)
        return unique

    def create_order(self, coffee: "Coffee", price: float) -> "Order":
        from order import Order
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee: "Coffee") -> Optional["Customer"]:
        totals = {}
        for order in Order._all:
            if order.coffee is coffee:
                totals[order.customer] = totals.get(order.customer, 0) + order.price
        if not totals:
            return None
        return max(totals.items(), key=lambda pair: pair[1])[0]

    @classmethod
    def all(cls) -> List["Customer"]:
        return cls._all.copy()

    @classmethod
    def reset(cls):
        cls._all.clear()

