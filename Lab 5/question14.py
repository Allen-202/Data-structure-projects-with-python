'''
Consider: 
students = [ 
    ["CS001", "John"], 
    ["CS002", "Mary"], 
    ["CS003", "Peter"], 
    ["CS004", "Ann"] 
] 
Write a function that searches for a student using registration number. Then explain how the 
program could be improved using a dictionary. 
'''

def search_student_by_reg_number(students, reg_number):
    for student in students:
        if student[0] == reg_number:
            return student[1]  # Return the name of the student
    return None  # Return None if the student is not found

# Improved version using a dictionary
def search_student_by_reg_number_dict(students_dict, reg_number):
    return students_dict.get(reg_number)  # Return the name of the student or None if not found