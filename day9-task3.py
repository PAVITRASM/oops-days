# Create a class User.
# Requirements:
# Attributes:
# ● name
# Implement:
# ● __new__() → print "Object is being created"
# ● __init__() → print "Object is initialized"
# Task:
# Create an object and observe constructor execution order.

# Create a class User
class User:
    
    # __new__ is called first (object creation)
    def __new__(cls, *args, **kwargs):
        print("Object is being created")
        return super().__new__(cls)
    
    # __init__ is called after __new__ (object initialization)
    def __init__(self, name):
        print("Object is initialized")
        self.name = name


# Create an object
user1 = User("Pavitra")
