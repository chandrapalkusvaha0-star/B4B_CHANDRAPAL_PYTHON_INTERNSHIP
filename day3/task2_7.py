def to_frozenset(lst):
    return frozenset(lst)

data = [1, 2, 3, 2, 4, 1]
fs = to_frozenset(data)
print("Frozenset:", fs)