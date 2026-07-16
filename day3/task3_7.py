inventory = {"Laptop": 10, "Mouse": 25, "Keyboard": 15}

def add_stock(product, qty):
    inventory[product] = inventory.get(product, 0) + qty
    print(f"Added {qty} {product}. Total:", inventory[product])

def sell_item(product, qty):
    if product not in inventory:
        print(f"Error: {product} not in inventory")
        return
    if inventory[product] < qty:
        print(f"Error: Not enough stock for {product}")
        return
    inventory[product] -= qty
    print(f"Sold {qty} {product}. Remaining:", inventory[product])

# Test
add_stock("Headphone", 20)
sell_item("Mouse", 5)
sell_item("Charger", 2) # product does not exist
sell_item("Laptop", 20) # not enough stock
print("Current inventory:", inventory)