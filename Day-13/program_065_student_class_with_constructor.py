"""Program 065: Student Class with Constructor
Beginner-friendly Python practice program.
"""

class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roll_no)

student1 = Student("Amit", 101)
student1.display()
