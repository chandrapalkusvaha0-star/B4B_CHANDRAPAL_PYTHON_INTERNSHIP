product = ("Laptop", 65000, 10) # name, price, quantity
print("Original:", product)

# This will error: product[1] = 70000 # TypeError: 'tuple' object does not support item assignment

# Correct way: create a new tuple
product = (product[0], 70000, product[2]) # updated price
print("Updated:", product)