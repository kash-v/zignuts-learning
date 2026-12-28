class Library:

    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)
        print("Book added successfully!")

    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
            print("Book removed successfully!")
        else:
            print("Book not found")

    def search_book(self, title):
        if title in self.books:
            print("Book found:", title)
        else:
            print("Book not found")

    def display_books(self):
        if not self.books:
            print("Library is empty")
        else:
            print("Available books:")
            for book in self.books:
                print(book)


library = Library()

library.add_book("Python Programming")
library.add_book("Clean Code")
library.add_book("Data Structures")

library.display_books()

library.search_book("Clean Code")

library.remove_book("Python Programming")

library.display_books()