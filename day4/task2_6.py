def make_validator(min_value):
    def validator(num):
        return num >= min_value
    return validator

validate_10 = make_validator(10)
validate_50 = make_validator(50)

print(validate_10(5))  # False
print(validate_10(15)) # True
print(validate_50(40)) # False
print(validate_50(60)) # True