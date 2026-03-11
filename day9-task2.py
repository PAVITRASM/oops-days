# Create a class Mobile.
# Requirements:
# Attributes:
# ● brand
# ● model
# ● price
# Implement:
# ● __eq__() → compare two mobiles based on brand and model
# Task:
# Create 3 objects and compare them using:
# ● ==

# Create a class Mobile
class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    # Compare two mobiles based on brand and model
    def __eq__(self, other):
        if isinstance(other, Mobile):
            return self.brand == other.brand and self.model == other.model
        return False


# Create 3 objects
mobile1 = Mobile("Samsung", "Galaxy S23", 75000)
mobile2 = Mobile("Samsung", "Galaxy S23", 72000)
mobile3 = Mobile("Apple", "iPhone 14", 80000)

# Compare using ==
print(mobile1 == mobile2)  # True (same brand and model)
print(mobile1 == mobile3)  # False (different brand and model)
print(mobile2 == mobile3)  # False
