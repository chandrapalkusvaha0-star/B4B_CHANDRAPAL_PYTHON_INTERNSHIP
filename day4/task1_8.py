def require_positive(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if arg <= 0:
                print("Error: All arguments must be positive numbers")
                return
        return func(*args, **kwargs)
    return wrapper

@require_positive
def divide(a, b):
    return a / b

print(divide(10, 2)) # works
print(divide(10, -2)) # blocked by decorator