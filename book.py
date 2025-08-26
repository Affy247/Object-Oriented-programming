class Book:
    # Constructor to initialize book with unique values
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # Method to display details
    def book_info(self):
        print(f"'{self.title}' by {self.author}, {self.pages} pages long.")

    # Method to read the book
    def read(self):
        print(f"You start reading '{self.title}'. Enjoy!")


class EBook(Book):  # Inheriting from Book
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size

    # Override method (polymorphism)
    def read(self):
        print(f"Opening the ebook '{self.title}' on your device. File size: {self.file_size}MB")

# Create objects
book1 = Book("Things Fall Apart", "Chinua Achebe", 209)
ebook1 = EBook("Python Basics", "John Doe", 150, 5)

# Call methods
book1.book_info()
book1.read()

ebook1.book_info()
ebook1.read()
