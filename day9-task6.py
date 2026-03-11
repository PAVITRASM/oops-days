# Create a class ShoppingCart.
# Requirements:
# Store items in list internally.
# Implement:
# ● __getitem__(index) → return item at index
# ● __setitem__(index, value) → update item at index
# Task:
# Create object with items and update using:
# cart[0]
# cart[1] = "New Item"

# Create a class ShoppingCart
class ShoppingCart:
    
    def __init__(self, items):
        self.items = items  # Store items internally as a list

    # Get item using index → cart[index]
    def __getitem__(self, index):
        return self.items[index]

    # Set item using index → cart[index] = value
    def __setitem__(self, index, value):
        self.items[index] = value


# Create object with items
cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

# Access item
print(cart[0])  # Calls __getitem__()

# Update item
cart[1] = "New Item"  # Calls __setitem__()

# Print updated list
print(cart.items)
