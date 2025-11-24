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


def test_customer_name_valid():
    c = Customer("Alice")
    assert c.name == "Alice"


def test_customer_name_invalid_type():
    with pytest.raises(TypeError):
        Customer(123)


def test_customer_name_invalid_length():
    with pytest.raises(ValueError):
        Customer("")


def test_customer_orders_and_coffees():
    c = Customer("Bob")
    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    c.create_order(latte, 5.0)
    c.create_order(mocha, 6.0)

    assert len(c.orders()) == 2
    assert latte in c.coffees()
    assert mocha in c.coffees()


def test_placeholder():
    assert True


