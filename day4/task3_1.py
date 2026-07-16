def safe_division(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Both inputs must be numbers"
    else:
        return result

print(safe_division(10, 2)) # 5.0
print(safe_division(10, 0)) # Error: Cannot divide by zero
print(safe_division(10, "2")) # Error: Both inputs must be numbers