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


def test_coffee_name_valid():
    c = Coffee("Mocha")
    assert c.name == "Mocha"


def test_coffee_name_invalid():
    with pytest.raises(ValueError):
        Coffee("Yo")  # too short


def test_coffee_orders_and_customers():
    cust1 = Customer("Ali")
    cust2 = Customer("Bea")
    latte = Coffee("Latte")

    cust1.create_order(latte, 5.0)
    cust2.create_order(latte, 6.0)

    assert len(latte.orders()) == 2
    assert cust1 in latte.customers()
    assert cust2 in latte.customers()


def test_average_price():
    cust = Customer("Carl")
    latte = Coffee("Latte")

    cust.create_order(latte, 5.0)
    cust.create_order(latte, 7.0)

    assert latte.average_price() == 6.0

