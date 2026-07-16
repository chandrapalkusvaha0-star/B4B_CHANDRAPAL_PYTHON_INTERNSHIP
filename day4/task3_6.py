def process_order(order):
    try:
        item = order["item"]
        price = order["price"]
    except KeyError as e:
        print(f"Error: Missing key {e} in order")
    else:
        print(f"Order details: Item = {item}, Price = {price}")
    finally:
        print("Processing complete")

process_order({"item": "Laptop", "price": 65000}) # works
process_order({"item": "Mouse"}) # missing price