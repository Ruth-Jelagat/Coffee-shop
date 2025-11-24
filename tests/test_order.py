import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from customer import Customer
from coffee import Coffee
from order import Order


def setup_function():
    Customer.reset()
    Coffee.reset()
    Order.reset()


def test_order_creation_valid():
    cust = Customer("Dan")
    latte = Coffee("Latte")
    order = Order(cust, latte, 5.0)

    assert order.customer == cust
    assert order.coffee == latte
    assert order.price == 5.0


def test_price_invalid_type():
    cust = Customer("Eve")
    latte = Coffee("Latte")

    with pytest.raises(TypeError):
        Order(cust, latte, "wrong")


def test_price_invalid_value():
    cust = Customer("Eve")
    latte = Coffee("Latte")

    with pytest.raises(ValueError):
        Order(cust, latte, 0.5)  # too cheap


def test_order_is_stored():
    cust = Customer("Sam")
    latte = Coffee("Latte")

    o1 = Order(cust, latte, 5.0)
    o2 = Order(cust, latte, 6.0)

    assert len(Order.all()) == 2
    assert o1 in Order.all()
    assert o2 in Order.all()

