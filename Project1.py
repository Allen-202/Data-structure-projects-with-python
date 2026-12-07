# Project 1: 
class Student:
    def __init__(self, reg_no, name):
        self.reg_no = reg_no
        self.name = name
        self.marks = {}

    # Record marks
    def record_marks(self, course, mark):
        if course in self.marks:
            raise ValueError("Duplicate course entry.")
        self.marks[course] = mark
        return

    # Calculate Average of the marks
    def average(self):
        if self.marks is None:
            raise RuntimeError("Student has no marks entered yet")
        total = 0
        average = 0
        for mark in self.marks:
            total += self.marks[mark]

        try:
            average = total / len(self.marks)
        except ZeroDivisionError as error:
            print("Cannot divide by zero", error)

        return average

    # Pass or Fail
    def status(self):
        average = self.average()
        pass_mark = 50
        return "PASSED" if average >= pass_mark else "FAILED"


# System class
class System:
    def __init__(self):
        self.students = {}

    # Add Student
    def add_student(self, student):

        if student.reg_no in self.students:
            raise ValueError("Student already exists.")

        self.students[student.reg_no] = student

    # Display
    def display_all_students(self):
        if not self.students:
            return "No student found"

        for student in self.students:
            format_student_data(self.students[student])

    # Search student with reg number
    def search_with_reg_number(self, reg_no):
        for student in self.students:
            if reg_no == student:
                return format_student_data(self.students[student])
        return print("Not found")

    # Highest average
    def highest_average(self):
        highest = 0
        for student in self.students:
            if highest < self.students[student].average():
                highest = self.students[student].average()
                global student_with_highest 
                student_with_highest =self.students[student]
                
        return format_student_data(student_with_highest)
        

    def above_specific_mark():
        pass


# Helper functions
#  Format student data
def format_student_data(student):
    print("-"* 50)
    print(f"Registration Number: {student.reg_no:>10}")
    print(f"Name: {student.name:>25}")
    print(f"Marks: {student.marks}")



student1 = Student("CS001", "Paul")
student2 = Student("CS002", "Brian")

student1.record_marks("Programming", 25)
student1.record_marks("Networking", 19)
student1.record_marks("DSA",52)
student1.record_marks("OOAD", 45)
student1.record_marks("Servers", 31)

student2.record_marks("Programming", 75)
student2.record_marks("Networking", 89)
student2.record_marks("DSA",62)
student2.record_marks("OOAD", 95)
student2.record_marks("Servers", 51)

system = System()
system.add_student(student1)
system.add_student(student2)

system.highest_average()
