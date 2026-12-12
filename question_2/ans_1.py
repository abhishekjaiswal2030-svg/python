'''
1. Student Management System
Create a class named Student with the attributes name, roll_number, and marks.
Requirements:
• Initialize the attributes using a constructor.
• Create a method display_details() to print student information.
• Create a method calculate_grade() that returns a grade based on marks (A: 90–100, B: 75–89, C: 60–74, D:
40–59, F: below 40).
• Create at least three Student objects and display their details and grades.
'''
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def student_info(self):
        print("student information", self.name, self.roll_number, self.marks)

    def calculate_grade(self):
        if self.marks >= 90:
            print("A")
        elif self.marks >= 75:
            print("B")
        elif self.marks >= 60:
            print("C")
        else:
            print("D")
            
stud_1=Student("Abhishek",101,95)
stud_1.student_info()
stud_1.calculate_grade()
stud_2=Student("jaiswal",102,50)
stud_2.student_info()
stud_2.calculate_grade()
stud_3=Student("Adarsh",103,89)
stud_3.student_info()
stud_3.calculate_grade()