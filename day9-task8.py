# Create a class Library.
# Requirements:
# Store list of book names.
# Implement:
# ● __contains__(item) → return True if book exists
# Task:
# Check using:
# "Python" in library

# Create a class Library
class Library:
    
    def __init__(self, books):
        self.books = books  # Store list of book names

    # Enable "in" operator
    def __contains__(self, item):
        return item in self.books


# Create object
library = Library(["Python", "Java", "C++"])

# Check using "in"
print("Python" in library)   # True
print("HTML" in library)     # False
