# Create a class DatabaseConnection.
# Requirements:
# Implement:
# ● __enter__() → print "Database Connected"
# ● __exit__() → print "Database Closed"
# Task:
# Use the class with with statement.
# Example:
# with DatabaseConnection():
# print("Performing Query...")
# Expected Output:
# Database Connected
# Performing Query...
# Database Closed

# Create a class DatabaseConnection
class DatabaseConnection:

    # Called when entering the with block
    def __enter__(self):
        print("Database Connected")
        return self

    # Called when exiting the with block
    def __exit__(self, exc_type, exc_value, traceback):
        print("Database Closed")


# Use with statement
with DatabaseConnection():
    print("Performing Query...")
