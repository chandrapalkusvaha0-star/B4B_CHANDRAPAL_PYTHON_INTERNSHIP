from functools import reduce

nums = [12, 45, 67, 23, 89, 34]
largest = reduce(lambda a, b: a if a > b else b, nums)
print("Largest:", largest)