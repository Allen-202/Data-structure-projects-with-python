'''
Write a Python program that stores the following student marks in a list: 
67, 45, 82, 71, 56, 90, 38 
The program should: 
1. Display all marks. 
2. Calculate the average mark. 
3. Display the highest mark. 
4. Display the lowest mark. 
'''

marks = [67, 45, 82, 71, 56, 90, 38]

for mark in marks:
    print(mark, end="  ")
print()

average = sum(marks)/len(marks)
print('Avarege:', round(average, 2))

print('Min mark:',min(marks))

print('Max mark:', max(marks))