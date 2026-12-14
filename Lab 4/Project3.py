class Book:
    def __init__(self, title, author, category, availability=True):
        self.data = {
            "title": title,
            "author": author,
            "category": category,
            "availability": availability
        }

    def is_available(self):
        return self.data["availability"]


class System:
    def __init__(self):
        self.books = {}

    # Add a book
    def add_a_book(self, ISBN, title, author, category="General", availability=True):
        new_book = Book(title, author, category, availability)
        self.books[ISBN] = new_book

    # Search a book by its ISBN
    def search_by_isbn(self, ISBN):
        if ISBN in self.books:
            return self.books[ISBN]
        return -1

    # Search by title
    def search_by_title(self, title):
        for book in self.books:
            if self.books[book].data["title"] == title:
                return self.books[book]
        return -1

    # Borrow a book
    def borrow(self, isbn):
        if isbn not in self.books:
            return "Book not found."
        if self.books[isbn].data["availability"] == False:
            return "You cannot borrow this book, it s not available. Some one else had borrowed it before you"
        borrowed_book = self.books[isbn].data
        borrowed_book["availability"] = False
        return

    # Return a book
    def return_a_book(self, isbn):
        if isbn not in self.books:
            return "Book not found."
        borrowed_book = self.books[isbn].data
        borrowed_book["availability"] = True
        return

    # Display Available books
    def display_available_books(self):
        for book in self.books:
            if self.books[book].data["availability"] == True:
                print(f"Details for {book}")
                print(self.books[book].data)

    # Display Borrowed books
    def display_borrowed_books(self):
        for book in self.books:
            if self.books[book].data["availability"] == False:
                print(f"Details for {book}")
                print(self.books[book].data)

    # Remove book
    def remove_book(self, isbn):
        if isbn in self.books:
            del self.books[isbn]
            return True
        return -1


lib_system = System()
lib_system.add_a_book("465646", "Book 1", "Author 1", "Fiction", availability=True)
lib_system.add_a_book("46753", "Book 2", "Author 2", "History", availability=True)
lib_system.add_a_book("465646", "Book 3", "Author 3", "Science", availability=True)

lib_system.borrow("465646")
lib_system.display_available_books()