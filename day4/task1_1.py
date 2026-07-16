def build_invoice(customer_name, *prices, **details):
    total = sum(prices)
    print("Customer:", customer_name)
    print("Total of items:", total)
    print("Extra details:")
    for key, value in details.items():
        print(f"  {key}: {value}")

build_invoice("Riya", 200, 450, 150, discount=50, tax=18, payment="UPI")