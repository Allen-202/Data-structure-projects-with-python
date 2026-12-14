'''A university stores student registration numbers in a list. 
Write a program that: 
1. Adds a new registration number. 
2. Prevents duplicate registration numbers. 
3. Displays all registered students. 
4. Searches for a student. 
5. Deletes a student from the list.
6. Displays the total number of registered students.
'''
class StudentRegistry:
    def __init__(self):
        self.registration_numbers = []

    def add_registration_number(self, reg_number):
        if reg_number not in self.registration_numbers:
            self.registration_numbers.append(reg_number)
        else:
            print(f"Registration number {reg_number} already exists.")

    def display_all_students(self):
        print("Registered Students:")
        for student in self.registration_numbers:
            print(student)
        

    def search_student(self, reg_number):
        if reg_number in self.registration_numbers:
            print(f"Student with registration number {reg_number} is registered.")
        else:
            print(f"Student with registration number {reg_number} is not found.")

    def delete_student(self, reg_number):
        if reg_number in self.registration_numbers:
            self.registration_numbers.remove(reg_number)
            print(f"Student with registration number {reg_number} has been deleted.")
        else:
            print(f"Student with registration number {reg_number} is not found.")

    def total_registered_students(self):
        return len(self.registration_numbers)
    

school = StudentRegistry()
for student in ["bs73", 'bx67', 'gs67', 'Sqe123']:
    school.add_registration_number(student)


school.display_all_students()
school.search_student("Sqe123")