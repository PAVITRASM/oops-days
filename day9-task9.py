# Create a class Employee.
# Requirements:
# Attributes:
# ● name
# ● salary
# Implement:
# ● __gt__() → compare based on salary
# ● __lt__() → compare based on salary
# Task:
# Compare employees using:
# e1 > e2
# e1 < e2

# Create a class Employee
class Employee:
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Greater than (>)
    def __gt__(self, other):
        if isinstance(other, Employee):
            return self.salary > other.salary
        return NotImplemented

    # Less than (<)
    def __lt__(self, other):
        if isinstance(other, Employee):
            return self.salary < other.salary
        return NotImplemented


# Create objects
e1 = Employee("Pavitra", 50000)
e2 = Employee("Rahul", 60000)

# Compare employees
print(e1 > e2)  # False
print(e1 < e2)  # True
print(e2 > e1)  # True
