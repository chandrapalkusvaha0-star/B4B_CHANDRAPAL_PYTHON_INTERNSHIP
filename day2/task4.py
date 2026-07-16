# Price of one notebook
price = 45

# 1. Total cost for 7 notebooks
notebooks_1 = 7
total_cost = price * notebooks_1
print("1. Total cost for 7 notebooks:", total_cost, "rupees")

# 2. How many notebooks can be bought with 500 rupees (floor division)
budget = 500
max_notebooks = budget // price
print("2. Number of notebooks with 500 rupees:", max_notebooks)

# 3. Money left over (modulus)
money_left = budget % price
print("3. Money left over:", money_left, "rupees")
