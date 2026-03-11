# Create a class Calculator.
# Requirements:
# Attributes:
# ● no attributes required
# Implement:
# ● __call__(a, b) → return sum of a and b
# Task:
# Create object and call it like a function:
# obj = Calculator()
# print(obj(10, 20))

# Create a class Calculator
class Calculator:

    # Make object callable like a function
    def __call__(self, a, b):
        return a + b


# Create object
obj = Calculator()

# Call object like a function
print(obj(10, 20))
