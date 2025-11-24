from typing import List, Optional
from order import Order
from customer import Customer


class Coffee:
    _all: List["Coffee"] = []

    def __init__(self, name: str):
        self.name = name
        Coffee._all.append(self)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters")
        self._name = value

    def orders(self) -> List["Order"]:
        return [o for o in Order._all if o.coffee is self]

    def customers(self) -> List["Customer"]:
        unique = []
        for order in self.orders():
            if order.customer not in unique:
                unique.append(order.customer)
        return unique

    def num_orders(self) -> int:
        return len(self.orders())

    def average_price(self) -> Optional[float]:
        orders = self.orders()
        if not orders:
            return None
        total = sum(o.price for o in orders)
        return total / len(orders)

    @classmethod
    def all(cls) -> List["Coffee"]:
        return cls._all.copy()

    @classmethod
    def reset(cls):
        cls._all.clear()
