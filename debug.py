from customer import Customer
from coffee import Coffee
from order import Order

# reset all data
Customer.reset()
Coffee.reset()
Order.reset()

# create customers
c1 = Customer("Alice")
c2 = Customer("Bob")

# create coffees
latte = Coffee("Latte")
mocha = Coffee("Mocha")

# create orders
o1 = c1.create_order(latte, 5.0)
o2 = c1.create_order(mocha, 6.0)
o3 = c2.create_order(latte, 4.5)

# print debug info
print("Customers:", Customer.all())
print("Coffees:", Coffee.all())
print("Orders:", Order.all())

print("Alice's coffees:", c1.coffees())
print("Bob's coffees:", c2.coffees())

print("Most aficionado for Latte:", Customer.most_aficionado(latte))
print("Most aficionado for Mocha:", Customer.most_aficionado(mocha))
