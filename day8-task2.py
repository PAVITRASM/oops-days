# STUDENT COLLEGE SYSTEM

# You want to create a student system where college name is same for all students.
# What to do
# Create class Student with:
# Class Variable
# ● college_name = "ABC College" (common for all students)
# Constructor
# ● takes name and roll_no
# Classmethod
# ● change_college(new_name) to update the college name for all students.
# Staticmethod
# ● is_pass(marks) returns pass or fail (example: pass if marks >= 35)
# Instance method
# ● display() prints student details
# How it works
# ● Create 2 students
# ● Print both details
# ● Change college using classmethod
# ● Print again → both students should show new college name
# ● Use staticmethod to check pass/fail
# Main point
# ● Class variable = shared memory
# ● Classmethod = updates shared data
# ● Staticmethod = helper function (not depending on object)


class Student:
    # Class Variable (shared by all objects)
    college_name = "ABC College"

    # Constructor
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    # Class Method
    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    # Static Method
    @staticmethod
    def is_pass(marks):
        if marks >= 35:
            return "Pass"
        else:
            return "Fail"

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("College:", Student.college_name)
        print("-------------------------")


# Creating student objects
s1 = Student("Ravi", 101)
s2 = Student("Anita", 102)

# Display student details
s1.display()
s2.display()

# Change college name using classmethod
Student.change_college("XYZ University")

# Display again (college name changes for both)
s1.display()
s2.display()

# Using static method
print("Ravi Result:", Student.is_pass(78))
print("Anita Result:", Student.is_pass(30))
