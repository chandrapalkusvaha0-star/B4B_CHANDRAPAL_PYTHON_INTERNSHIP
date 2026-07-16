products = {
    "Pen": 20,
    "Mouse": 450,
    "Keyboard": 1200,
    "Notebook": 80,
    "Monitor": 9500
}

above_100 = {name: price for name, price in products.items() if price > 100}
print("Products > 100:", above_100)