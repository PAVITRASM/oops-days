# Create a class Book.
# Requirements:
# Attributes:
# ● title
# ● author
# ● price
# Implement:
# ● __str__() → return a user-friendly message
# ● __repr__() → return a developer-friendly representation
# Task:
# Create 2 objects and print them using:
# ● print(obj)
# ● obj directly inside list

# Create a class Book
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    # User-friendly representation
    def __str__(self):
        return f"'{self.title}' by {self.author} costs ₹{self.price}"

    # Developer-friendly representation
    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}', price={self.price})"


# Create 2 objects
book1 = Book("Python Basics", "John Smith", 499)
book2 = Book("OOP in Python", "Alice Brown", 599)

# Print using print(obj) → calls __str__()
print(book1)
print(book2)

# Print objects inside list → calls __repr__()
book_list = [book1, book2]
print(book_list)
