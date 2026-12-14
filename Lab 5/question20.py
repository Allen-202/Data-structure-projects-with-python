'''
Design a student registration system using a Python list. Each student should have: 
 Registration number 
 Name 
 Course 
The system should allow: 
1. Registering a student. 
2. Displaying all students. 
3. Searching for a student. 
4. Deleting a student. 
'''

class Student:
    def __init__(self, reg_number, name, course):
        self.reg_number = reg_number
        self.name = name
        self.course = course
        
class StudentRegistry:
    def __init__(self):
        self.students = []

    def register_student(self, reg_number, name, course):
        student = Student(reg_number, name, course)
        self.students.append(student)

    def display_all_students(self):
        print("Registered Students:")
        for student in self.students:
            print(f"Reg Number: {student.reg_number}, Name: {student.name}, Course: {student.course}")

    def search_student(self, reg_number):
        for student in self.students:
            if student.reg_number == reg_number:
                print(f"Student found: Reg Number: {student.reg_number}, Name: {student.name}, Course: {student.course}")
                return
        print(f"Student with registration number {reg_number} not found.")

    def delete_student(self, reg_number):
        for i, student in enumerate(self.students):
            if student.reg_number == reg_number:
                del self.students[i]
                print(f"Student with registration number {reg_number} has been deleted.")
                return
        print(f"Student with registration number {reg_number} not found.")
        

school = StudentRegistry()
school.register_student("CS001", "John", "Computer Science")
school.register_student("CS002", "Mary", "Mathematics")
school.display_all_students()
school.search_student("CS001")
school.delete_student("CS001")