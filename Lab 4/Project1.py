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
        if not self.marks:
            return 0  # Avoids crash when a newly added student has no marks yet

        total = 0
        for mark in self.marks:
            total += self.marks[mark]

        try:
            average = total / len(self.marks)
        except ZeroDivisionError as error:
            print("Cannot divide by zero", error)
            average = 0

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
            print("No student found")
            return

        for student in self.students:
            format_student_data(self.students[student])

    # Search student with reg number
    def search_with_reg_number(self, reg_no):
        if reg_no in self.students:
            return format_student_data(self.students[reg_no])
        print("Not found")

    # Highest average
    def highest_average(self):
        if not self.students:
            print("No student found")
            return

        highest = -1
        student_with_highest = None

        for student in self.students:
            avg = self.students[student].average()
            if highest < avg:
                highest = avg
                student_with_highest = self.students[student]

        return format_student_data(student_with_highest)

    # Students above a specified mark
    def above_specific_mark(self, target_mark):
        if not self.students:
            print("No student found")
            return

        found = False
        for student in self.students:
            if self.students[student].average() > target_mark:
                format_student_data(self.students[student])
                found = True

        if not found:
            print(f"No student scored above {target_mark}")


# Helper functions
# Format student data
def format_student_data(student):
    print("-" * 50)
    print(f"Registration Number: {student.reg_no:>10}")
    print(f"Name: {student.name:>25}")
    print(f"Marks: {student.marks}")
    print(f"Average: {student.average():>22.2f}")
    print(f"Status: {student.status():>23}")


# Sample Data
student1 = Student("CS001", "Paul")
student2 = Student("CS002", "Brian")

student1.record_marks("Programming", 25)
student1.record_marks("Networking", 19)
student1.record_marks("DSA", 52)
student1.record_marks("OOAD", 45)
student1.record_marks("Servers", 31)

student2.record_marks("Programming", 75)
student2.record_marks("Networking", 89)
student2.record_marks("DSA", 62)
student2.record_marks("OOAD", 95)
student2.record_marks("Servers", 51)

system = System()
system.add_student(student1)
system.add_student(student2)


# Interactive Menu
def main():
    while True:
        print("\n--- Student Marks Management System ---")
        print("1. Add a student")
        print("2. Record marks for a student")
        print("3. Display all students")
        print("4. Search student by registration number")
        print("5. Display student with highest average")
        print("6. Display students above a specified mark")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        try:
            if choice == "1":
                reg_no = input("Enter Registration Number: ").strip()
                name = input("Enter Student Name: ").strip()
                system.add_student(Student(reg_no, name))
                print("Student added successfully.")

            elif choice == "2":
                reg_no = input("Enter Registration Number: ").strip()
                if reg_no not in system.students:
                    print("Student not found.")
                    continue
                count = int(input("How many courses to record? "))
                for _ in range(count):
                    course = input("Course name: ").strip()
                    mark = float(input("Mark: "))
                    system.students[reg_no].record_marks(course, mark)
                print("Marks recorded successfully.")

            elif choice == "3":
                system.display_all_students()

            elif choice == "4":
                reg_no = input("Enter Registration Number: ").strip()
                system.search_with_reg_number(reg_no)

            elif choice == "5":
                system.highest_average()

            elif choice == "6":
                target = float(input("Enter minimum average mark: "))
                system.above_specific_mark(target)

            elif choice == "7":
                print("Exiting...")
                break
            else:
                print("Invalid choice. Try again.")

        except ValueError as e:
            print(f"Error: {e}")
