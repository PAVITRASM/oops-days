# Hybrid inheritance
# Base Class
class Person:
    def __init__(self, name):
        self.name = name

    def display_person(self):
        print("Name:", self.name)


# Derived Class 1 (Single Inheritance)
class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    def display_student(self):
        self.display_person()
        print("Student ID:", self.student_id)


# Derived Class 2 (Single Inheritance)
class SportsPlayer(Person):
    def __init__(self, name, sport_name):
        super().__init__(name)
        self.sport_name = sport_name

    def display_sports_player(self):
        self.display_person()
        print("Sport Name:", self.sport_name)


# Derived Class 3 (Multiple Inheritance → Hybrid Inheritance)
class CollegeStudent(Student, SportsPlayer):
    def __init__(self, name, student_id, sport_name, college_name):
        Student.__init__(self, name, student_id)
        SportsPlayer.__init__(self, name, sport_name)
        self.college_name = college_name

    def display_college_student(self):
        print("College Student Details")
        self.display_person()
        print("Student ID:", self.student_id)
        print("Sport Name:", self.sport_name)
        print("College Name:", self.college_name)


# Creating object and displaying details
college_student = CollegeStudent(
    name="Pavitra",
    student_id="CSE123",
    sport_name="Badminton",
    college_name="MITT"
)

college_student.display_college_student()
