Coffee Shop Domain Project
Overview

Welcome to the Coffee Shop Project!

This is a small Python application that models a coffee shop using object-oriented programming (OOP).
The main idea is to represent Customers, Coffees, and Orders, and how they interact.

Here’s what it does:

A Customer can place multiple Orders.

A Coffee can be ordered by many Customers.

An Order always belongs to one Customer and one Coffee.

Through these relationships, we can find things like:

What coffees a customer loves

How many times a coffee was ordered

Which customer spent the most on a particular coffee

This project also includes validation, aggregate calculations, and unit tests to make sure everything works as expected.

Project Structure

Here’s how the project is organized:

Coffee-shop/
├── customer.py        # Customer class
├── coffee.py          # Coffee class
├── order.py           # Order class
├── debug.py           # Interactive testing script
├── tests/             # Unit tests for each class
│   ├── __init__.py
│   ├── test_customer.py
│   ├── test_coffee.py
│   └── test_order.py
├── Pipfile            # pipenv setup
├── Pipfile.lock       # pinned dependencies
└── README.md

Getting Started

Clone the project:

git clone <your-repo-link>
cd Coffee-shop


Set up your environment:

pipenv install
pipenv shell


Install development dependencies:

pipenv install --dev pytest

Trying it Out

You can play with the classes directly by running the debug.py script:

python debug.py


It will create sample customers, coffees, and orders to show how everything works.

Running Tests

We use pytest to make sure all functionality works as expected:

pipenv run pytest -q


You should see output like this:

13 passed in 0.07s


This confirms that:

Customers, coffees, and orders behave correctly

Relationships between objects are working

Aggregate methods like average_price and most_aficionado are accurate

Features at a Glance

Customer

Create orders

See all orders and unique coffees

Find the biggest spender for a specific coffee

Coffee

See all orders and unique customers

Count orders and calculate average price

Order

Validates that Customer, Coffee, and Price are correct

Ensures all data is consistent

Notes

Customer names: 1–15 characters

Coffee names: minimum 3 characters

Order prices: between 1.0 and 10.0

The project follows Python best practices and PEP 8 style guidelines.
All tests are included to make sure everything runs smoothly.