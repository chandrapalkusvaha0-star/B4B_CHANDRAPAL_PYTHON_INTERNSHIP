def apply_discount(price, percent=10):
    discount_amount = price * percent / 100
    return price - discount_amount

print(apply_discount(1000)) # uses default 10%
print(apply_discount(1000, percent=20)) # keyword argument