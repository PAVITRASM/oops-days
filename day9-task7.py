# Create a class Session.
# Requirements:
# Implement:
# ● __del__() → print "Session Ended"
# Task:
# Create an object and delete it manually using:
# del obj

# Create a class Session
class Session:

    # Destructor method
    def __del__(self):
        print("Session Ended")


# Create object
obj = Session()

# Delete object manually
del obj
