'''
Given: students = ["John", "Mary", "Peter", "Ann", "David"] 
Write statements to: 
1. Display the first student. 
2. Display the last student. 
3. Display the third student. 
4. Display students from position 2 to 4. 
5. Display the list in reverse order. 
'''

students = ["John", "Mary", "Peter", "Ann", "David"]

print('first student:', students[0])
print('last student:', students[-1])
print('third student:', students[3])
print()

print('second to fouth student')
for student in students[2:5]:
    print(student)
print()

print('students in reverse order')
for student in students[::-1]:
    print(student)