'''
Write a function called search_student() that receives a list of student names and a name 
to search for. The function should return: 
 The index if the student exists. 
 -1 if the student does not exist. 
Example: students = ["John", "Mary", "Peter", "Ann", "David"] 
'''

def search_students(students, name):
    for student in range(len(students)):
        if students[student] == name:
            return student
        
    return -1
    
    
students = ["John", "Mary", "Peter", "Ann", "David"]
print(students)
name = input('select a name to search: ')
print(search_students(students, name))