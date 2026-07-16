library = {
    "B101": {"title": "Python Basics", "author": "Guido", "copies": 3},
    "B102": {"title": "Data Science", "author": "Jake", "copies": 2},
    "B103": {"title": "ML Handbook", "author": "Aurelien", "copies": 1}
}

book_id = "B102" # book being issued
if book_id in library and library[book_id]["copies"] > 0:
    library[book_id]["copies"] -= 1
    print(f"Issued {library[book_id]['title']}. Copies left:", library[book_id]["copies"])
else:
    print("Book not available")