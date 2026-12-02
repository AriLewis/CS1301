'''
Program: inventory_system.py
Author: Aryona Lewis
Description: model a store inventory with product and inventory classes.
'''

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - ${self.price:.2f} - Qty: {self.quantity}"


# a list of product objects and updates stock.
class Inventory:
    def __init__(self):
        # Start with no products
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    # look through the list and return the product with this name.
    def find_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None

    def sell_product(self, name, amount):
        product = self.find_product(name)
        if product is None:
            print(f"'{name}' was not found in the inventory.")
        elif amount > product.quantity:
            # Do not change the quantity if there is not enough stock
            print(f"Not enough {name} in stock.")
        else:
            product.quantity -= amount
            print(f"Sold {amount} of {name}.")

    def restock_product(self, name, amount):
        product = self.find_product(name)
        if product is None:
            print(f"'{name}' was not found in the inventory.")
        else:
            product.quantity += amount
            print(f"Restocked {amount} of {name}.")

    # price * quantity for every product, then add those together
    def total_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.quantity
        return total

    def display_products(self):
        for product in self.products:
            print(product)


# create the three products: name, price, quantity
notebook = Product("Notebook", 3.50, 20)
pen = Product("Pen", 1.25, 50)
backpack = Product("Backpack", 29.99, 5)

store = Inventory()
store.add_product(notebook)
store.add_product(pen)
store.add_product(backpack)

# show the starting inventory and its total value
print("Inventory:")
store.display_products()
print()
print(f"Total inventory value: ${store.total_value():.2f}")

store.sell_product("Pen", 10)
store.sell_product("Backpack", 8)
store.restock_product("Backpack", 10)
store.sell_product("Stapler", 1)

# show the inventory again after those changes
print()
print("Inventory:")
store.display_products()
print()
print(f"Total inventory value: ${store.total_value():.2f}")
