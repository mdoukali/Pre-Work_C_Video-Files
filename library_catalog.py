# Build a Library Catalog

class Book:
    """Represents a book with a title, author, year, and whether it was checked out or not (boolean, starts False)"""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

        # Validate year
        if year <= 0:        
            raise ValueError("The year must be greater than zero.")

    def check_out(self):
        """Mark as checked out."""
        if self.checked_out == True:
            raise ValueError("The book is already checked out.")

        self.checked_out = True

    def return_book(self):
        """Mark as returned."""
        self.checked_out = False

    def __repr__(self):
        if self.checked_out == True:
            return f"Title: {self.title}, Author: {self.author}, Year: {self.year} [OUT]"
        else:
            return f"Title: {self.title}, Author: {self.author}, Year: {self.year} [available]"

class EBook(Book):
    """EBook inherits from book but also contributes certain attributes and overrides check_out."""

    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.title = title
        self.author = author
        self.year = year
        self.file_size_mb = float(file_size_mb)
        self._checked_out_count = 0

    @property
    def checked_out(self):
        return self._checked_out_count > 0

    @checked_out.setter
    def checked_out(self, value):
        pass

    def check_out(self):
        """Instead of marking checked out, just raise count up."""
        self._checked_out_count += 1

    def return_book(self):
        """Decreases checked_out_count by 1 every time its returned."""
        self._checked_out_count -= 1

        if self._checked_out_count < 0:
            raise ValueError("Book count cannot be less than 0.")

    def __repr__(self):
        return f"Title: {self.title}, Author: {self.author}, Year: {self.year} File Size = {self.file_size_mb} [{self._checked_out_count} active checkout(s)]"

class Catalog:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_by_title(self, title):
        return [book for book in self.books if title.casefold() in book.title.casefold()]

    def search_by_author(self, author):
        return [book for book in self.books if author.casefold() in book.author.casefold()]

    def get_available(self):
        return [book for book in self.books if not book.checked_out]

    def summary(self):
        print("*" * 40)
        print("          Catalog Summary")
        print("*" * 40)
        print(f"\n{len(self.books)} total books")
        print(f"{len(self.get_available())} books available")
        EBooks = [ebook for ebook in self.books if isinstance(ebook, EBook)]
        print(f"{(len(self.books) - len(self.get_available()))} book(s) is checked out")
        print(f"{len(EBooks)} Ebook(s) in stock")

catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

# Search
results = catalog.search_by_title("python")
print(results)  # Should find "Python Crash Course"

# Check out
catalog.books[0].check_out()
available = catalog.get_available()
print(f"Available: {len(available)} books")

catalog.summary()
