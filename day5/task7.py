class Library:
    def __init__(self):
        self.__books = [] # private internal list

    def add_book(self, title):
        self.__books.append(title)
        print(f"Added: {title}")

    def remove_book(self, title):
        if title in self.__books:
            self.__books.remove(title)
            print(f"Removed: {title}")
        else:
            print("Book not found")

    def list_books(self):
        
        print("Books in library:", self.__books)

lib = Library()
lib.add_book("Python Basics")
lib.add_book("Data Science")
lib.list_books()
lib.remove_book("Python Basics")
lib.list_books()
# print(lib.__books) # This would error, list is private